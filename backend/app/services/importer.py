"""Nhập dữ liệu MovieLens vào PostgreSQL (idempotent: cùng SHA-256 thì không nhập lại)."""
from __future__ import annotations

import re
import zipfile
import shutil
import tempfile
import zlib
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
from sqlalchemy import func, insert, select, update
from sqlalchemy.orm import Session

from recsys.data import clean_ratings, sha256_file

from ..config import settings
from ..database import SessionLocal
from ..models import (DatasetRating, DatasetVersion, Genre, ImportJob, Movie, MovieLink, Rating,
                      utcnow)

YEAR_RE = re.compile(r"\s*\((\d{4})\)\s*$")
ARTICLE_RE = re.compile(r"^(.*),\s+(The|A|An)$", re.IGNORECASE)


def normalize_article(title: str) -> str:
    m = ARTICLE_RE.match(title.strip())
    if m:
        return f"{m.group(2)} {m.group(1).strip()}"
    return title.strip()


def parse_title(raw: str):
    m = YEAR_RE.search(raw)
    if not m:
        return normalize_article(raw), None
    return normalize_article(raw[: m.start()]), int(m.group(1))


def imdb_poster_url(imdb_id: str | None) -> str | None:
    if not imdb_id:
        return None
    return f"https://images.metahub.space/poster/medium/{imdb_id}/img"


def find_dataset_dir(root: Path) -> Path:
    for p in [root, *root.rglob("*")]:
        if p.is_dir() and (p / "ratings.csv").exists() and (p / "movies.csv").exists():
            return p
    raise ValueError("Không tìm thấy movies.csv và ratings.csv trong nguồn đã chọn")


MAX_ZIP = 16 * 1024 * 1024
MAX_EXPANDED = 64 * 1024 * 1024
MAX_ENTRIES = 32


def extract_upload(zip_path: Path) -> Path:
    """Read only the three known CSV names into a private, flat directory."""
    if zip_path.stat().st_size > MAX_ZIP:
        raise ValueError("ZIP vượt 16 MiB")
    with zipfile.ZipFile(zip_path) as archive:
        entries = archive.infolist()
        if len(entries) > MAX_ENTRIES or sum(e.file_size for e in entries) > MAX_EXPANDED:
            raise ValueError("ZIP vượt 32 mục hoặc 64 MiB sau giải nén")
        members = {}
        for item in entries:
            name = item.filename
            if (name.startswith("/") or ":" in name or chr(92) in name or ".." in name.split("/")
                    or item.flag_bits & 1 or item.compress_type not in {zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED}):
                raise ValueError("ZIP chứa mục không hợp lệ")
            leaf = name.split("/")[-1]
            if leaf not in {"movies.csv", "ratings.csv", "links.csv"}:
                continue
            if leaf in members:
                raise ValueError("ZIP chứa tên CSV trùng")
            members[leaf] = item
        if not {"movies.csv", "ratings.csv"} <= members.keys():
            raise ValueError("ZIP cần movies.csv và ratings.csv")
        if len({str(Path(e.filename).parent) for e in members.values()}) != 1:
            raise ValueError("Các CSV phải nằm cùng thư mục")
        dest = Path(tempfile.mkdtemp(prefix="dataset-", dir=zip_path.parent))
        remaining = MAX_EXPANDED
        try:
            for leaf, item in members.items():
                with archive.open(item) as src, (dest / leaf).open("xb") as out:
                    while chunk := src.read(65536):
                        remaining -= len(chunk)
                        if remaining < 0:
                            raise ValueError("Dữ liệu giải nén quá lớn")
                        out.write(chunk)
            return dest
        except Exception:
            shutil.rmtree(dest, ignore_errors=True)
            raise


def store_upload(stream, folder: Path):
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=folder, suffix=".zip", delete=False) as tmp:
        path = Path(tmp.name)
    try:
        with path.open("wb") as out:
            while chunk := stream.read(65536):
                if out.tell() + len(chunk) > MAX_ZIP:
                    raise ValueError("ZIP vượt 16 MiB")
                out.write(chunk)
        return extract_upload(path)
    except (zipfile.BadZipFile, RuntimeError, zlib.error, EOFError, UnicodeError) as exc:
        raise ValueError("File tải lên không phải ZIP hợp lệ") from exc
    finally:
        path.unlink(missing_ok=True)


def recompute_movie_stats(db: Session):
    """Tính lại rating_count/rating_sum từ dataset_ratings + ratings (web)."""
    agg: dict[int, list[float]] = {}
    for model in (DatasetRating, Rating):
        rows = db.execute(select(model.movie_id, func.count(), func.sum(model.score)).group_by(model.movie_id))
        for mid, c, s in rows:
            a = agg.setdefault(mid, [0, 0.0])
            a[0] += c; a[1] += float(s or 0)
    db.execute(update(Movie).values(rating_count=0, rating_sum=0.0))
    if agg:
        db.execute(update(Movie), [{"id": k, "rating_count": v[0], "rating_sum": v[1]} for k, v in agg.items()])


def import_movielens_dir(db: Session, src: Path, job: ImportJob | None = None) -> DatasetVersion:
    src = find_dataset_dir(Path(src))
    sha = sha256_file(src / "ratings.csv")
    if db.scalar(select(DatasetVersion).where(DatasetVersion.file_sha256 == sha)):
        raise ValueError("Bộ dữ liệu này đã được nhập trước đó (trùng SHA-256) - bỏ qua để tránh nhân đôi")

    movies_df = pd.read_csv(src / "movies.csv")
    ratings_df = pd.read_csv(src / "ratings.csv")
    required = {"movies.csv": {"movieId", "title", "genres"},
                "ratings.csv": {"userId", "movieId", "rating", "timestamp"}}
    for fname, cols in required.items():
        df = movies_df if fname == "movies.csv" else ratings_df
        if not cols.issubset(df.columns):
            raise ValueError(f"{fname} thiếu cột: {sorted(cols - set(df.columns))}")
    links_df = pd.read_csv(src / "links.csv") if (src / "links.csv").exists() else None

    # --- Thể loại
    names = sorted({g for gs in movies_df["genres"].fillna("") for g in gs.split("|")
                    if g and g != "(no genres listed)"})
    genres = {g.name: g for g in db.scalars(select(Genre))}
    for n in names:
        if n not in genres:
            genres[n] = Genre(name=n); db.add(genres[n])
    db.flush()

    # --- Phim (upsert theo movielens_id)
    existing = {m.movielens_id: m for m in db.scalars(select(Movie).where(Movie.movielens_id.isnot(None)))}
    links = {}
    if links_df is not None:
        for r in links_df.itertuples(index=False):
            links[int(r.movieId)] = (f"tt{int(r.imdbId):07d}" if pd.notna(r.imdbId) else None,
                                     int(r.tmdbId) if pd.notna(r.tmdbId) else None)
    new_movies = []
    for r in movies_df.itertuples(index=False):
        mlid = int(r.movieId)
        title, year = parse_title(str(r.title))
        gs = [genres[g] for g in str(r.genres).split("|") if g in genres]
        m = existing.get(mlid)
        imdb_id, tmdb_id = links.get(mlid, (None, None))
        if m is None:
            m = Movie(movielens_id=mlid, title=title, year=year, genres=gs,
                      poster_url=imdb_poster_url(imdb_id))
            new_movies.append(m)
            existing[mlid] = m
        elif not m.poster_url and imdb_id:
            m.poster_url = imdb_poster_url(imdb_id)
        if mlid in links and m.link is None:
            m.link = MovieLink(imdb_id=imdb_id, tmdb_id=tmdb_id)
    db.add_all(new_movies)
    db.flush()

    # --- Đánh giá
    clean, log = clean_ratings(ratings_df, movies_df)
    dv = DatasetVersion(name=src.name, source=str(src), file_sha256=sha, n_movies=len(movies_df),
                        n_ratings=len(clean), n_users=int(clean["userId"].nunique()))
    db.add(dv); db.flush()
    id_map = {mlid: m.id for mlid, m in existing.items()}
    rows = [{"dataset_version_id": dv.id, "source_user_id": int(u), "movie_id": id_map[int(mv)],
             "score": float(s), "rated_at": datetime.fromtimestamp(int(t), timezone.utc).replace(tzinfo=None)}
            for u, mv, s, t in clean[["userId", "movieId", "rating", "timestamp"]].itertuples(index=False)]
    for i in range(0, len(rows), 5000):
        db.execute(insert(DatasetRating), rows[i:i + 5000])
    recompute_movie_stats(db)
    if job is not None:
        job.dataset_version_id = dv.id
        job.rows_ok = len(clean)
        job.rows_error = len(ratings_df) - len(clean)
        job.message = "; ".join(f"{s['rule']}: {s['before']}→{s['after']}" for s in log)
    db.commit()
    return dv


def run_import_job(job_id: int, src: str, *, temporary=False):
    db = SessionLocal()
    try:
        job = db.get(ImportJob, job_id)
        job.status = "running"; db.commit()
        try:
            import_movielens_dir(db, Path(src), job)
            job.status = "succeeded"
        except Exception as e:  # noqa: BLE001 - lưu lỗi vào job cho quản trị xem
            db.rollback()
            job = db.get(ImportJob, job_id)
            job.status = "failed"
            job.message = ("Dữ liệu đã có cùng SHA-256" if "trùng SHA-256" in str(e)
                           else "Không nhập được dữ liệu. Kiểm tra định dạng và cột của tệp CSV.")
        job.finished_at = utcnow()
        db.commit()
    finally:
        db.close()
        if temporary:
            shutil.rmtree(src, ignore_errors=True)


def default_dataset_dir() -> Path:
    return settings.data_dir / "raw" / "ml-latest-small"
