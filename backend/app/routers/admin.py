"""API quản trị - mọi endpoint đều yêu cầu vai trò admin (kiểm tra ở backend)."""
import csv
import io
import json
import shutil
from pathlib import Path

from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, Query, UploadFile
from fastapi.responses import StreamingResponse
from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..config import settings
from ..database import get_db
from ..deps import require_admin
from ..security import revoke_user
from ..models import (DatasetRating, DatasetVersion, Genre, ImportJob, ModelVersion,
                      Movie, MovieLink, Rating, RecommendationEvent, Role, TrainingRun, User,
                      WatchlistItem, utcnow, movie_genres)
from ..schemas import (GenreOut, ImportJobOut, ModelVersionOut, MovieDetail, MovieIn, MovieOut,
                       RatingOut, TrainIn, TrainingRunOut, UserAdminUpdate, UserOut)
from ..services.admin_stats import MIN_RATINGS, recommendation_stats, top_by_genre
from ..services.experiments import sync_results
from ..services.importer import default_dataset_dir, store_upload, run_import_job
from ..services.training import activate_model, is_training_running, run_training

router = APIRouter(prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_admin)])


# ---------------------------------------------------------------- Thống kê
@router.get("/stats")
def stats(db: Session = Depends(get_db)):
    count = lambda m: db.scalar(select(func.count()).select_from(m))  # noqa: E731
    dist = {}
    for model in (DatasetRating, Rating):
        for s, c in db.execute(select(model.score, func.count()).group_by(model.score)):
            dist[float(s)] = dist.get(float(s), 0) + c
    genre_rows = db.execute(
        select(Genre.name, func.count(movie_genres.c.movie_id), func.sum(Movie.rating_count))
        .join(movie_genres, movie_genres.c.genre_id == Genre.id)
        .join(Movie, Movie.id == movie_genres.c.movie_id)
        .group_by(Genre.name).order_by(func.sum(Movie.rating_count).desc())).all()
    top = db.scalars(select(Movie).where(Movie.is_active.is_(True), Movie.rating_count >= MIN_RATINGS)
                     .order_by((Movie.rating_sum / Movie.rating_count).desc(),
                               Movie.rating_count.desc(), Movie.id).limit(10)).all()
    telemetry = recommendation_stats(db)
    active = db.scalar(select(ModelVersion).where(ModelVersion.status == "active"))
    web_rating_users = db.scalar(select(func.count(func.distinct(Rating.user_id))))
    return {
        "counts": {"users": count(User), "movies": count(Movie), "genres": count(Genre),
                   "web_ratings": count(Rating), "dataset_ratings": count(DatasetRating),
                   "watchlist_items": count(WatchlistItem), "recommendation_requests": telemetry["fallback_summary"]["count"],
                   "users_with_ratings": web_rating_users},
        "rating_distribution": [{"score": s / 2, "count": dist.get(s / 2, 0)} for s in range(1, 11)],
        "genres": [{"genre": g, "movies": int(n), "ratings": int(r or 0)} for g, n, r in genre_rows],
        "top_movies": [MovieOut.model_validate(m) for m in top],
        "top_movies_by_genre": top_by_genre(db),
        "min_ratings": MIN_RATINGS,
        **telemetry,
        "active_model": ModelVersionOut.model_validate(active) if active else None,
    }


@router.get("/report/movies.csv")
def report_movies(db: Session = Depends(get_db)):
    """Báo cáo xuất CSV: danh mục phim kèm số đánh giá và điểm trung bình."""
    buf = io.StringIO()
    buf.write("\ufeff")  # BOM để Excel đọc đúng tiếng Việt
    w = csv.writer(buf)
    w.writerow(["id", "movielens_id", "title", "year", "genres", "rating_count", "rating_avg", "is_active"])
    for m in db.scalars(select(Movie).order_by(Movie.rating_count.desc())):
        w.writerow([m.id, m.movielens_id, m.title, m.year, "|".join(g.name for g in m.genres),
                    m.rating_count, m.rating_avg, m.is_active])
    buf.seek(0)
    return StreamingResponse(iter([buf.getvalue()]), media_type="text/csv",
                             headers={"Content-Disposition": "attachment; filename=movies_report.csv"})


# ---------------------------------------------------------------- Người dùng (chính - chi tiết)
@router.get("/users")
def list_users(q: str | None = None, page: int = Query(1, ge=1), size: int = Query(20, le=100),
               db: Session = Depends(get_db)):
    stmt = select(User)
    if q:
        stmt = stmt.where(or_(User.email.ilike(f"%{q}%"), User.username.ilike(f"%{q}%"),
                              User.full_name.ilike(f"%{q}%")))
    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    users = db.scalars(stmt.order_by(User.id).offset((page - 1) * size).limit(size)).all()
    counts = dict(db.execute(select(Rating.user_id, func.count()).where(
        Rating.user_id.in_([u.id for u in users])).group_by(Rating.user_id)).all())
    items = [{**UserOut.model_validate(u).model_dump(), "n_ratings": counts.get(u.id, 0)} for u in users]
    return {"items": items, "total": total, "page": page, "size": size}


@router.get("/users/{user_id}")
def user_detail(user_id: int, watchlist_page: int = Query(1, ge=1),
                watchlist_size: int = Query(10, ge=1, le=50), db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(404, "Không tìm thấy người dùng")
    ratings = db.scalars(select(Rating).where(Rating.user_id == user_id).order_by(Rating.updated_at.desc())).all()
    wl = db.scalar(select(func.count()).select_from(WatchlistItem).where(WatchlistItem.user_id == user_id))
    # Chỉ trả thông tin phim, không đưa ghi chú riêng vào màn hình quản trị.
    rows = db.execute(
        select(WatchlistItem.movie_id, Movie.title, Movie.year, WatchlistItem.added_at)
        .join(Movie, Movie.id == WatchlistItem.movie_id)
        .where(WatchlistItem.user_id == user_id)
        .order_by(WatchlistItem.added_at.desc(), WatchlistItem.movie_id)
        .offset((watchlist_page - 1) * watchlist_size).limit(watchlist_size)
    ).mappings().all()
    return {"user": UserOut.model_validate(u), "watchlist_count": wl,
            "watchlist": {"items": [dict(row) for row in rows], "page": watchlist_page,
                          "size": watchlist_size, "total": wl},
            "ratings": [RatingOut.model_validate(r) for r in ratings]}


@router.put("/users/{user_id}", response_model=UserOut)
def update_user(user_id: int, data: UserAdminUpdate, admin: User = Depends(require_admin),
                db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(404, "Không tìm thấy người dùng")
    if u.id == admin.id and (data.role == "user" or data.is_active is False):
        raise HTTPException(400, "Không thể tự hạ quyền hoặc khóa chính mình")
    if data.role:
        u.role_id = db.scalar(select(Role.id).where(Role.name == data.role))
    if data.is_active is not None:
        u.is_active = data.is_active
    db.commit()
    db.refresh(u)
    if data.role or data.is_active is False:
        revoke_user(u.id)
    return u


# ---------------------------------------------------------------- Phim & thể loại
@router.get("/movies")
def admin_movies(q: str | None = None, page: int = Query(1, ge=1), size: int = Query(20, le=100),
                 db: Session = Depends(get_db)):
    stmt = select(Movie)
    if q:
        stmt = stmt.where(Movie.title.ilike(f"%{q}%"))
    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    rows = db.scalars(stmt.order_by(Movie.id.desc()).offset((page - 1) * size).limit(size)).all()
    return {"items": [MovieDetail.model_validate(m) for m in rows], "total": total, "page": page, "size": size}


def _apply_movie(db, m: Movie, data: MovieIn):
    m.title, m.year, m.overview = data.title.strip(), data.year, data.overview
    m.poster_url, m.is_active = data.poster_url or None, data.is_active
    m.genres = list(db.scalars(select(Genre).where(Genre.id.in_(data.genre_ids)))) if data.genre_ids else []
    if data.imdb_id or data.tmdb_id:
        if m.link is None:
            m.link = MovieLink()
        m.link.imdb_id, m.link.tmdb_id = data.imdb_id, data.tmdb_id


@router.post("/movies", response_model=MovieDetail, status_code=201)
def create_movie(data: MovieIn, db: Session = Depends(get_db)):
    m = Movie(title=data.title)
    _apply_movie(db, m, data)
    db.add(m)
    db.commit()
    db.refresh(m)
    return m


@router.put("/movies/{movie_id}", response_model=MovieDetail)
def update_movie(movie_id: int, data: MovieIn, db: Session = Depends(get_db)):
    m = db.get(Movie, movie_id)
    if not m:
        raise HTTPException(404, "Không tìm thấy phim")
    _apply_movie(db, m, data)
    db.commit()
    db.refresh(m)
    return m


@router.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    """Phim đã có đánh giá chỉ bị ẩn (giữ toàn vẹn dữ liệu huấn luyện); phim chưa có đánh giá bị xóa."""
    m = db.get(Movie, movie_id)
    if not m:
        raise HTTPException(404, "Không tìm thấy phim")
    if m.rating_count > 0:
        m.is_active = False
    else:
        db.delete(m)
    db.commit()


def _save_genre(db: Session, data: dict, genre: Genre) -> Genre:
    raw = data.get("name")
    name = raw.strip() if isinstance(raw, str) else ""
    if not 1 <= len(name) <= 50:
        raise HTTPException(422, "Tên thể loại phải có từ 1 đến 50 ký tự")
    # PostgreSQL: tuần tự hóa các lần sửa danh mục, kể cả hai tên khác kiểu chữ.
    if db.get_bind().dialect.name == "postgresql":
        db.execute(select(func.pg_advisory_xact_lock(func.hashtext("movierec:genres"))))
    others = db.scalars(select(Genre.name).where(Genre.id != genre.id))
    if any(other.strip().casefold() == name.casefold() for other in others):
        raise HTTPException(409, "Thể loại đã tồn tại")
    genre.name = name
    db.add(genre)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(409, "Thể loại đã tồn tại") from exc
    return genre


@router.post("/genres", response_model=GenreOut, status_code=201)
def create_genre(data: dict, db: Session = Depends(get_db)):
    return _save_genre(db, data, Genre())


@router.put("/genres/{genre_id}", response_model=GenreOut)
def rename_genre(genre_id: int, data: dict, db: Session = Depends(get_db)):
    g = db.get(Genre, genre_id)
    if not g:
        raise HTTPException(404, "Không tìm thấy thể loại")
    return _save_genre(db, data, g)


@router.delete("/genres/{genre_id}", status_code=204)
def delete_genre(genre_id: int, db: Session = Depends(get_db)):
    g = db.get(Genre, genre_id)
    if not g:
        raise HTTPException(404, "Không tìm thấy thể loại")
    db.delete(g)
    db.commit()


# ---------------------------------------------------------------- Nhập dữ liệu
@router.post("/import", response_model=ImportJobOut, status_code=202)
async def start_import(bg: BackgroundTasks, file: UploadFile | None = File(None),
                       admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    """Nhập MovieLens: tải lên file ZIP, hoặc bỏ trống để dùng data/raw/ml-latest-small."""
    if db.scalar(select(ImportJob).where(ImportJob.status.in_(["pending", "running"]))):
        raise HTTPException(409, "Đang có công việc nhập dữ liệu chạy")
    if file is not None:
        if not (file.filename or "").lower().endswith(".zip"):
            raise HTTPException(422, "Chỉ nhận file .zip của MovieLens")
        try:
            src = store_upload(file.file, settings.data_dir / "uploads")
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
    else:
        src = default_dataset_dir()
        if not src.exists():
            raise HTTPException(422, "Chưa có MovieLens. Hãy tải ZIP lên.")
    job = ImportJob(source="MovieLens ZIP" if file else "ml-latest-small", created_by=admin.id)
    try:
        db.add(job)
        db.commit()
    except Exception:
        if file:
            shutil.rmtree(src, ignore_errors=True)
        raise
    bg.add_task(run_import_job, job.id, str(src), temporary=file is not None)
    return job


@router.get("/import-jobs", response_model=list[ImportJobOut])
def import_jobs(db: Session = Depends(get_db)):
    return db.scalars(select(ImportJob).order_by(ImportJob.id.desc()).limit(50)).all()


@router.get("/datasets")
def datasets(db: Session = Depends(get_db)):
    return [{"id": d.id, "name": d.name, "sha256": d.file_sha256, "n_movies": d.n_movies,
             "n_ratings": d.n_ratings, "n_users": d.n_users, "imported_at": d.imported_at}
            for d in db.scalars(select(DatasetVersion).order_by(DatasetVersion.id.desc()))]


# ---------------------------------------------------------------- Huấn luyện & phát hành
@router.post("/train", response_model=TrainingRunOut, status_code=202)
def start_training(data: TrainIn, bg: BackgroundTasks, admin: User = Depends(require_admin),
                   db: Session = Depends(get_db)):
    if is_training_running() or db.scalar(select(TrainingRun).where(TrainingRun.status.in_(["pending", "running"]))):
        raise HTTPException(409, "Đang có job huấn luyện chạy - mô hình hiện tại vẫn được dùng")
    params = data.model_dump(exclude={"auto_activate"})
    run = TrainingRun(params=params, auto_activate=data.auto_activate, created_by=admin.id)
    db.add(run)
    db.commit()
    bg.add_task(run_training, run.id)
    return run


@router.get("/training-runs", response_model=list[TrainingRunOut])
def training_runs(db: Session = Depends(get_db)):
    return db.scalars(select(TrainingRun).order_by(TrainingRun.id.desc()).limit(50)).all()


@router.get("/models", response_model=list[ModelVersionOut])
def model_versions(db: Session = Depends(get_db)):
    return db.scalars(select(ModelVersion).order_by(ModelVersion.id.desc())).all()


@router.post("/models/{model_id}/activate", response_model=ModelVersionOut)
def activate(model_id: int, db: Session = Depends(get_db)):
    """Phát hành một phiên bản (cũng dùng để quay lại bản trước)."""
    mv = db.get(ModelVersion, model_id)
    if not mv:
        raise HTTPException(404, "Không tìm thấy phiên bản mô hình")
    if not Path(mv.path).exists():
        raise HTTPException(409, "File mô hình không còn trên đĩa")
    activate_model(db, mv)
    return mv


# ---------------------------------------------------------------- Kết quả thực nghiệm
@router.get("/experiments")
def experiments(db: Session = Depends(get_db)):
    """Đọc kết quả từ artifacts/experiments (do ml/train_evaluate.py tạo) và đồng bộ vào evaluation_results."""
    runs = []
    root = settings.experiments_dir
    if root.exists():
        for d in sorted(root.iterdir(), reverse=True):
            info_path = d / "run_info.json"
            if not info_path.exists():
                continue
            info = json.loads(info_path.read_text("utf-8"))
            sync_results(db, info)
            figs = sorted(p.name for p in (d / "figures").glob("*.png")) if (d / "figures").exists() else []
            runs.append({"run_id": info["run_id"], "quick": info.get("quick"), "chosen": info.get("chosen"),
                         "duration_seconds": info.get("duration_seconds"), "libraries": info.get("libraries"),
                         "split": (info.get("split") or {}).get("split_version"),
                         "results": info.get("test_results", []),
                         "before_after_optimization": info.get("before_after_optimization") or [],
                         "cv_results": info.get("cv_results") or [],
                         "figures": [f"/static/experiments/{d.name}/figures/{f}" for f in figs]})
        db.commit()
    runs.sort(key=lambda r: r["run_id"], reverse=True)
    return sorted(runs, key=lambda r: bool(r["quick"]))


# ---------------------------------------------------------------- Nhật ký gợi ý & Kiểm duyệt bình luận
@router.get("/recommendation-logs")
def recommendation_logs(limit: int = Query(30, ge=5, le=200), db: Session = Depends(get_db)):
    """Nhật ký phục vụ gợi ý thời gian thực (AI Telemetry Logs)."""
    rows = db.scalars(
        select(RecommendationEvent).order_by(RecommendationEvent.id.desc()).limit(limit)
    ).all()
    uids = {r.user_id for r in rows if r.user_id is not None}
    users = {u.id: u.username for u in db.scalars(select(User).where(User.id.in_(uids)))} if uids else {}
    return [
        {
            "id": r.id,
            "user_id": r.user_id,
            "username": users.get(r.user_id, "Khách vãng lai") if r.user_id else "Khách vãng lai",
            "requested_method": r.requested_method,
            "served_method": r.served_method,
            "model_version": r.model_version,
            "fallback": r.fallback,
            "n_items": r.n_items,
            "created_at": r.created_at,
        }
        for r in rows
    ]


@router.get("/recent-reviews")
def recent_reviews(limit: int = Query(30, ge=5, le=100), db: Session = Depends(get_db)):
    """Danh sách bình luận văn bản mới nhất trên toàn hệ thống để quản trị viên kiểm duyệt."""
    rows = db.scalars(
        select(Rating)
        .where(Rating.comment.is_not(None))
        .order_by(Rating.updated_at.desc())
        .limit(limit)
    ).all()
    return [
        {
            "id": r.id,
            "user_id": r.user_id,
            "username": r.user.username if r.user else f"user_{r.user_id}",
            "movie_id": r.movie_id,
            "movie_title": r.movie.title if r.movie else f"Movie #{r.movie_id}",
            "score": r.score,
            "comment": r.comment,
            "updated_at": r.updated_at,
        }
        for r in rows
    ]


@router.delete("/reviews/{rating_id}/comment", status_code=204)
def admin_clear_comment(rating_id: int, db: Session = Depends(get_db)):
    """Xóa nội dung bình luận vi phạm (vẫn giữ nguyên điểm sao đánh giá để bảo toàn ma trận AI)."""
    r = db.get(Rating, rating_id)
    if not r:
        raise HTTPException(404, "Không tìm thấy đánh giá")
    r.comment = None
    db.commit()
