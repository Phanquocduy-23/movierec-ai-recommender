"""Đồng bộ các giá trị mặc định cho bản cài qua SQL, Alembic và ORM."""
from alembic import op
import sqlalchemy as sa

revision = "0003_server_defaults"
down_revision = "0002_align_indexes"
branch_labels = None
depends_on = None

# 0002 có 19 mặc định nếu tạo bằng Alembic, bản tạo bằng ORM cũ có thể thiếu cả 19.
# Chỉ đổi metadata. Không cập nhật dữ liệu hoặc tạo lại bảng trên PostgreSQL.
_DEFAULTS = (
    ("users", "is_active", "TRUE"),
    ("users", "created_at", None),
    ("movies", "is_active", "TRUE"),
    ("movies", "rating_count", "0"),
    ("movies", "rating_sum", "0.0"),
    ("movies", "created_at", None),
    ("ratings", "created_at", None),
    ("ratings", "updated_at", None),
    ("watchlist_items", "added_at", None),
    ("dataset_versions", "n_movies", "0"),
    ("dataset_versions", "n_ratings", "0"),
    ("dataset_versions", "n_users", "0"),
    ("dataset_versions", "imported_at", None),
    ("import_jobs", "status", "'pending'"),
    ("import_jobs", "rows_ok", "0"),
    ("import_jobs", "rows_error", "0"),
    ("import_jobs", "created_at", None),
    ("model_versions", "status", "'ready'"),
    ("model_versions", "n_users", "0"),
    ("model_versions", "n_items", "0"),
    ("model_versions", "n_ratings", "0"),
    ("model_versions", "trained_at", None),
    ("training_runs", "status", "'pending'"),
    ("training_runs", "auto_activate", "TRUE"),
    ("training_runs", "created_at", None),
    ("evaluation_results", "split", "'test'"),
    ("evaluation_results", "created_at", None),
    ("recommendation_events", "fallback", "FALSE"),
    ("recommendation_events", "n_items", "0"),
    ("recommendation_events", "created_at", None),
)


def upgrade():
    dialect = op.get_context().dialect.name
    stamp = "timezone('UTC', now())" if dialect == "postgresql" else "CURRENT_TIMESTAMP"
    for table, column, value in _DEFAULTS:
        with op.batch_alter_table(table) as batch:
            batch.alter_column(column, server_default=sa.text(value or stamp))


def downgrade():
    # Khôi phục định nghĩa 0002 của Alembic, giữ nguyên 19 mặc định ban đầu.
    for table, column, value in reversed(_DEFAULTS):
        if value in ("TRUE", "FALSE"):
            old = sa.true() if value == "TRUE" else sa.false()
        else:
            # 0001 dùng literal chuỗi (kể cả "0.0"), để PostgreSQL ép kiểu theo cột.
            old = value.strip("'") if value is not None else None
        with op.batch_alter_table(table) as batch:
            batch.alter_column(column, server_default=old)
