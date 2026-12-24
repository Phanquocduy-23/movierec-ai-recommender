"""Giữ một chỉ mục duy nhất cho mỗi cột định danh, như SQLAlchemy."""
from alembic import context, op
import sqlalchemy as sa

revision = "0002_align_indexes"
down_revision = "0001_initial"
branch_labels = None
depends_on = None

IDENTIFIERS = (("users", "email"), ("users", "username"), ("movies", "movielens_id"))


def upgrade():
    # 0001 có sẵn ba UNIQUE INDEX. SQL cũ dùng INDEX thường kèm UNIQUE.
    # Thay INDEX thường trong giao dịch trước khi bỏ ràng buộc trùng.
    offline = context.is_offline_mode()
    for table, col in IDENTIFIERS:
        index = f"ix_{table}_{col}"
        if not offline:
            indexes = {i["name"]: i for i in sa.inspect(op.get_bind()).get_indexes(table)}
            existing = indexes.get(index)
            if existing and (existing["column_names"] != [col]
                             or existing.get("dialect_options", {}).get("postgresql_where")):
                raise RuntimeError(f"Kiểm tra định nghĩa chỉ mục {index} trước khi nâng cấp")
            if existing and not existing["unique"]:
                op.drop_index(index, table_name=table)
            if not existing or not existing["unique"]:
                op.create_index(index, table, [col], unique=True)
        # Khi xuất SQL ngoại tuyến, đầu vào là lược đồ Alembic 0001.
        op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {table}_{col}_key")

    # Hai tên cũ chỉ xuất hiện ở bản khởi tạo từ tệp SQL.
    for old, new in (("version", "dataset_version_id"), ("movie", "movie_id")):
        op.execute(f"ALTER INDEX IF EXISTS ix_dataset_ratings_{old} "
                   f"RENAME TO ix_dataset_ratings_{new}")


def downgrade():
    for table, col in IDENTIFIERS:
        op.create_unique_constraint(f"{table}_{col}_key", table, [col])
