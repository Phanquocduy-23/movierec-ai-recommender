"""Chạy bằng MOVIEREC_TEST_POSTGRES_URL trên một CSDL kiểm thử riêng."""
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, inspect, select
from sqlalchemy.exc import DataError

from app.database import Base
from app.models import Role
from conftest import POSTGRES, temporary_schema
from scripts.migrate_sqlite_to_postgres import MigrationError, migrate


@pytest.mark.skipif(not POSTGRES, reason="Cần PostgreSQL kiểm thử")
def test_migrate_and_verify(tmp_path):
    source = tmp_path / "source.db"
    sqlite = create_engine(f"sqlite:///{source.as_posix()}")
    Base.metadata.create_all(sqlite)
    with sqlite.begin() as conn:
        conn.execute(Role.__table__.insert(), {"id": 8, "name": "admin", "description": "Quản trị viên"})
        # SQLite cho phép vượt độ dài VARCHAR. PostgreSQL phải hủy toàn bộ giao dịch.
        conn.execute(Role.__table__.insert(), {"id": 12, "name": "x" * 30})
    with temporary_schema("migration_" + uuid4().hex) as url:
        target = create_engine(url)
        try:
            with pytest.raises(DataError):
                migrate(source, url)
            assert not inspect(target).get_table_names()
            with sqlite.begin() as conn:
                conn.execute(Role.__table__.update().where(Role.id == 12).values(name="user"))
            sqlite.dispose()
            original = source.read_bytes()
            counts = migrate(source, url)
            assert len(counts) == 15 and counts["roles"] == 2
            assert migrate(source, url, verify_only=True) == counts
            with pytest.raises(MigrationError, match="đã có bảng"):
                migrate(source, url)
            with target.begin() as conn:
                assert conn.scalar(select(Role.description).where(Role.id == 8)) == "Quản trị viên"
                conn.execute(Role.__table__.update().where(Role.id == 8).values(description="Thay đổi"))
            with pytest.raises(MigrationError, match="không khớp"):
                migrate(source, url, verify_only=True)
            with target.begin() as conn:
                assert conn.scalar(Role.__table__.insert().values(name="next").returning(Role.id)) == 13
            assert source.read_bytes() == original
        finally:
            target.dispose()
