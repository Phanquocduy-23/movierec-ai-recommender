"""Đối chiếu PostgreSQL trong các lược đồ tạm của CSDL kiểm thử."""
import os
from pathlib import Path
import re
import subprocess
import sys
from uuid import uuid4

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session
from sqlalchemy.schema import CreateSchema, DropSchema

BACKEND = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND))


def check_stats(db):
    from app.models import Genre, Movie, RecommendationEvent
    from app.services.admin_stats import recommendation_stats, top_by_genre

    assert recommendation_stats(db)["fallback_summary"]["fallback_rate_pct"] is None
    assert top_by_genre(db) == []
    a, b = Genre(name="A"), Genre(name="B")
    for name, count, avg, active in [
        ("short", 49, 5, True), ("hidden", 60, 5, False), ("first", 60, 4, True),
        ("second", 50, 4, True), ("third", 50, 4, True), ("fourth", 50, 4, True),
    ]:
        db.add(Movie(title=name, rating_count=count, rating_sum=count * avg,
                     is_active=active, genres=[a, b] if name == "third" else [a]))
        db.flush()
    for requested, served, flag in [("auto", "popular", True), ("auto", "svd", False),
                                    ("auto", "svd", False), ("item_knn", "item_knn", True),
                                    ("popular", "popular", False), ("popular", "popular", False)]:
        db.add(RecommendationEvent(requested_method=requested, served_method=served, fallback=flag))
    db.flush()
    assert [(r["genre"], r["title"], r["rank"]) for r in top_by_genre(db)] == [
        ("A", "first", 1), ("A", "second", 2), ("A", "third", 3), ("B", "third", 1)]
    stats = recommendation_stats(db)
    summary = stats["fallback_summary"]
    assert (summary["count"], summary["fallback"], summary["fallback_rate_pct"]) == (6, 2, 33.33)
    assert [r["fallback_rate_pct"] for r in summary["by_route"]] == [100, 0, 100, 0]
    assert next(m for m in stats["recommendation_methods"] if m["method"] == "popular") == {
        "method": "popular", "count": 3, "fallback": 1, "fallback_rate_pct": 33.33}


def main():
    url = make_url(os.environ["MOVIEREC_TEST_POSTGRES_URL"])
    if url.get_backend_name() != "postgresql" or not (url.database or "").endswith("_test"):
        raise ValueError("Cần PostgreSQL kiểm thử có tên kết thúc bằng _test.")
    if not __debug__:
        raise RuntimeError("Cần chạy Python không có tùy chọn -O.")
    sql = (BACKEND / "database/verify_movierec.sql").read_text(encoding="utf-8")
    queries = [q.strip() for q in re.sub(r"(?m)^--.*$", "", sql).split(";") if q.strip()]
    assert len(queries) == 6 and all(q.startswith(("SELECT", "WITH")) for q in queries)
    server = create_engine(url)
    reference = None
    for source in ("alembic", "sql", "orm"):
        schema = "check_" + uuid4().hex
        target = url.update_query_dict({"options": "-csearch_path=" + schema})
        env = dict(os.environ, DATABASE_URL=target.render_as_string(hide_password=False))
        with server.begin() as conn:
            conn.execute(CreateSchema(schema))
        engine = create_engine(target)
        try:
            with engine.begin() as conn:
                assert conn.exec_driver_sql("SELECT current_schema()").scalar_one() == schema
                if source == "sql":
                    ddl = (BACKEND / "database/schema_movierec.sql").read_text(encoding="utf-8")
                    conn.exec_driver_sql(ddl)
                    conn.exec_driver_sql(ddl)
                elif source == "orm":
                    os.environ["DATABASE_URL"] = env["DATABASE_URL"]
                    from app import models
                    models.Base.metadata.create_all(conn)
                else:
                    subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"],
                                   cwd=BACKEND, env=env, check=True)
            with engine.begin() as conn:
                conn.exec_driver_sql("SET TRANSACTION READ ONLY")
                columns = conn.exec_driver_sql("""
                    SELECT table_name, column_name, data_type, character_maximum_length,
                           is_nullable, CASE WHEN column_default LIKE 'nextval(%%'
                                             THEN 'serial' ELSE column_default END
                    FROM information_schema.columns
                    WHERE table_schema = current_schema() AND table_name <> 'alembic_version'
                    ORDER BY table_name, column_name
                """).all()
                assert len(columns) == 105
                defaults = [r[-1] for r in columns if r[-1] not in (None, 'serial')]
                assert len(defaults) == 30 and sum('timezone(' in d for d in defaults) == 11
                if reference is None:
                    reference = set(columns)
                assert set(columns) == reference, (source, set(columns) ^ reference)
                rows = [conn.exec_driver_sql(q.replace("public", schema)).all() for q in queries]
                assert rows[0] == [(15, 15, 15, 8, 2, 37)], rows[0]
                assert len(rows[1]) == 3 and all(r[3] and r[4] is None for r in rows[1])
                assert rows[4] == [(None, None, 0, 0, None)]
            with engine.begin() as conn:
                # Lệnh SQL trực tiếp bỏ qua giá trị mặc định phía Python.
                conn.exec_driver_sql("SET LOCAL TIME ZONE 'Asia/Ho_Chi_Minh'")
                values = conn.exec_driver_sql("""
                    INSERT INTO movies (title) VALUES ('default_probe')
                    RETURNING is_active, rating_count, rating_sum,
                              created_at = timezone('UTC', now())
                """).one()
                assert tuple(values) == (True, 0, 0.0, True)
                conn.rollback()
            if source == "orm":
                with Session(engine) as db:
                    check_stats(db)
            print(f"{source}: 15 tables, 37 indexes, 30 defaults (11 UTC), 6 queries OK")
        finally:
            engine.dispose()
            with server.begin() as conn:
                conn.execute(DropSchema(schema, cascade=True))
    server.dispose()


if __name__ == "__main__":
    main()
