"""Thống kê quản trị dựa trên điểm đã tổng hợp và nhật ký phục vụ."""
from decimal import Decimal, ROUND_HALF_UP

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..models import Genre, Movie, RecommendationEvent, movie_genres

MIN_RATINGS = 50


def top_by_genre(db: Session) -> list[dict]:
    """Phân hạng trước khi làm tròn. Mỗi phim được xếp ở mọi thể loại mà phim thuộc về."""
    avg = Movie.rating_sum / Movie.rating_count
    rank = func.row_number().over(
        partition_by=movie_genres.c.genre_id,
        order_by=(avg.desc(), Movie.rating_count.desc(), Movie.id),
    )
    ranked = (
        select(movie_genres.c.genre_id, Movie.id, Movie.title, Movie.year,
               Movie.rating_count, avg.label("avg"), rank.label("rank"))
        .join_from(Movie, movie_genres, movie_genres.c.movie_id == Movie.id)
        .where(Movie.is_active.is_(True), Movie.rating_count >= MIN_RATINGS)
        .subquery()
    )
    query = (select(Genre.name.label("genre"), ranked)
             .join_from(Genre, ranked, Genre.id == ranked.c.genre_id)
             .where(ranked.c.rank <= 3).order_by(Genre.name, ranked.c.rank))
    return [{"genre": r.genre, "genre_id": r.genre_id, "rank": r.rank, "id": r.id,
             "title": r.title, "year": r.year, "rating_count": r.rating_count,
             "rating_avg": float(Decimal(str(r.avg)).quantize(Decimal("0.001"), ROUND_HALF_UP))}
            for r in db.execute(query)]


def _summary(count: int, fallback: int) -> dict:
    pct = (Decimal(100 * fallback) / count).quantize(Decimal("0.01"), ROUND_HALF_UP) if count else None
    return {"count": count, "fallback": fallback,
            "fallback_rate_pct": float(pct) if pct is not None else None}


def recommendation_stats(db: Session) -> dict:
    """Đếm một lần cho mỗi yêu cầu, kể cả khách. Auto chọn SVD chưa chắc là dự phòng."""
    event = RecommendationEvent
    query = (select(event.requested_method, event.served_method, func.count(),
                    func.count().filter(event.fallback.is_(True)))
             .group_by(event.requested_method, event.served_method)
             .order_by(event.requested_method, event.served_method))
    methods = {}
    pairs = []
    count = fallback = 0
    for requested, served, n, f in db.execute(query):
        pairs.append({"requested_method": requested, "served_method": served, **_summary(n, f)})
        total, flagged = methods.get(served, (0, 0))
        methods[served] = total + n, flagged + f
        count += n
        fallback += f
    return {
        "recommendation_methods": [{"method": m, **_summary(n, f)}
                                   for m, (n, f) in sorted(methods.items())],
        "fallback_summary": {**_summary(count, fallback), "by_route": pairs},
    }
