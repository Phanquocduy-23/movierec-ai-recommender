"""Chuyển dữ liệu MovieRec vào PostgreSQL trống, không chạy seed hoặc huấn luyện."""
import argparse
from itertools import zip_longest
import os
from pathlib import Path
import sqlite3
import sys

from dotenv import dotenv_values
from sqlalchemy import create_engine, func, inspect, select, text
from sqlalchemy.engine import make_url

BACKEND = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND))
from app import models  # noqa: E402, F401 - đăng ký đầy đủ các bảng
from app.database import Base  # noqa: E402

BATCH = 1000


class MigrationError(Exception):
    pass


def check_schema(conn):
    inspector = inspect(conn)
    if set(inspector.get_table_names()) != set(Base.metadata.tables):
        raise MigrationError("Danh sách bảng khác với mô hình MovieRec. Hãy kiểm tra lược đồ.")
    for table in Base.metadata.sorted_tables:
        if {col["name"] for col in inspector.get_columns(table.name)} != set(table.c.keys()):
            raise MigrationError(f"Các cột của bảng {table.name} không khớp.")


def rows(conn, table):
    stmt = select(table).order_by(*table.primary_key.columns)
    return conn.execute(stmt.execution_options(yield_per=BATCH)).mappings().partitions(BATCH)


def copy_table(src, dst, table):
    for batch in rows(src, table):
        dst.execute(table.insert(), [dict(row) for row in batch])
    # ID được nhập tường minh, PostgreSQL chưa tự tăng bộ đếm SERIAL.
    if "id" in table.c:
        maximum = dst.scalar(select(func.max(table.c.id)))
        if maximum is not None:
            dst.execute(text("SELECT setval(pg_get_serial_sequence(:name, 'id'), :value, true)"),
                        {"name": table.name, "value": maximum})


def verify_table(src, dst, table):
    count = 0
    for left, right in zip_longest(rows(src, table), rows(dst, table)):
        if left != right:
            raise MigrationError(f"Dữ liệu không khớp ở bảng {table.name}, sau {count} dòng đã kiểm tra.")
        count += len(left)
    return count


def migrate(source: Path, target_url: str, verify_only=False):
    if not source.is_file():
        raise MigrationError("Không tìm thấy tệp SQLite nguồn.")
    if not target_url or make_url(target_url).get_backend_name() != "postgresql":
        raise MigrationError("Cần DATABASE_URL trỏ đến PostgreSQL.")
    uri = source.resolve().as_uri() + "?mode=ro"
    source_engine = create_engine("sqlite://", creator=lambda: sqlite3.connect(uri, uri=True))
    target = create_engine(target_url, hide_parameters=True, isolation_level="REPEATABLE READ")
    try:
        with source_engine.connect() as src, target.begin() as dst:
            src.exec_driver_sql("BEGIN")
            if src.exec_driver_sql("PRAGMA integrity_check").scalars().all() != ["ok"]:
                raise MigrationError("SQLite không vượt qua kiểm tra toàn vẹn.")
            if src.exec_driver_sql("PRAGMA foreign_key_check").first() is not None:
                raise MigrationError("SQLite có khóa ngoại không hợp lệ.")
            check_schema(src)
            if verify_only:
                dst.exec_driver_sql("SET TRANSACTION READ ONLY")
            else:
                if inspect(dst).get_table_names():
                    raise MigrationError("PostgreSQL đã có bảng. Chỉ dùng --verify-only để đối chiếu.")
                Base.metadata.create_all(dst, checkfirst=False)
                for table in Base.metadata.sorted_tables:
                    copy_table(src, dst, table)
            check_schema(dst)
            return {t.name: verify_table(src, dst, t) for t in Base.metadata.sorted_tables}
    finally:
        source_engine.dispose()
        target.dispose()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Đường dẫn tệp SQLite hiện có")
    parser.add_argument("--verify-only", action="store_true", help="Chỉ so sánh, không ghi dữ liệu")
    args = parser.parse_args()
    url = os.getenv("DATABASE_URL") or dotenv_values(BACKEND / ".env").get("DATABASE_URL")
    try:
        counts = migrate(args.source, url, args.verify_only)
    except MigrationError as exc:
        raise SystemExit(str(exc)) from None
    except Exception as exc:
        # Không đưa URL, thông tin tài khoản hoặc nội dung bản ghi vào log.
        raise SystemExit(f"Chuyển/kiểm tra thất bại ({type(exc).__name__}). Kiểm tra CSDL và quyền truy cập.") from None
    for name, count in counts.items():
        print(f"{name}: {count}")
    print(f"Trùng khớp {len(counts)} bảng, {sum(counts.values())} dòng.")


if __name__ == "__main__":
    main()
