"""Đồng bộ từng lần chạy kể cả khi hai cửa sổ quản trị cùng mở."""
import json

from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert

from ..models import EvaluationResult


def sync_results(db, info):
    insert = {"sqlite": sqlite_insert, "postgresql": pg_insert}[db.get_bind().dialect.name]
    rows = [
        dict(run_id=info["run_id"], method=r["method"], split="test",
             params=json.loads(r["params"]) if isinstance(r["params"], str) else r["params"],
             rmse=r["rmse"], mae=r["mae"], precision_at_10=r.get("precision@10"),
             recall_at_10=r.get("recall@10"),
             extra={k: r.get(k) for k in ("coverage", "n_pairs_eligible", "n_users_ranked")})
        for r in info.get("test_results", [])
    ]
    if rows:
        db.execute(insert(EvaluationResult).values(rows).on_conflict_do_nothing(
            index_elements=["run_id", "method", "split"]
        ))
