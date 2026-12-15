"""Regression tests for reproducible reports and a non-destructive demo setup."""
import json
from pathlib import Path

import pytest

from app.config import settings
from app.schemas import TrainIn
from conftest import login
from scripts.setup_and_seed import configure


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "artifacts" / "experiments" / "20261109-224136" / "run_info.json"


def test_admin_returns_all_report_tables(client, tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "artifacts_dir", tmp_path)
    src = json.loads(SOURCE.read_text(encoding="utf-8"))
    for name, data in [("reference", src), ("preview", {"run_id": "20990101", "quick": True})]:
        directory = settings.experiments_dir / name
        directory.mkdir(parents=True)
        (directory / "run_info.json").write_text(json.dumps(data), encoding="utf-8")
    headers = login(client, "admin", "Admin@123")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: client.get("/api/admin/experiments", headers=headers), range(2)))
    for response in results:
        assert response.status_code == 200
        reference, preview = response.json()
        assert reference["run_id"] == src["run_id"]
        assert reference["results"] == src["test_results"]
        for field in ("before_after_optimization", "cv_results"):
            assert reference[field] == src[field]
            assert len(reference[field]) == 4
            assert preview[field] == []


def test_demo_defaults_match_selected_parameters():
    selected = {x["method"]: json.loads(x["params"]) for x in
                json.loads(SOURCE.read_text(encoding="utf-8"))["test_results"]}
    cfg = TrainIn()
    assert cfg.pop_m == selected["popular"]["m"]
    assert (cfg.knn_k, cfg.knn_shrink) == (selected["item_knn"]["k"], selected["item_knn"]["shrink"])
    assert (cfg.svd_factors, cfg.svd_epochs, cfg.svd_reg) == tuple(
        selected["svd"][k] for k in ("n_factors", "n_epochs", "reg_all")
    )


def test_configuration_preserved(tmp_path):
    env = tmp_path / ".env"
    url = configure(env, "sqlite", None)
    content = env.read_bytes()
    assert url.startswith("sqlite:///")
    assert configure(env, "sqlite", None) == url
    with pytest.raises(SystemExit):
        configure(env, "postgresql", None)
    assert env.read_bytes() == content


def test_external_database_url_is_not_copied(tmp_path):
    env = tmp_path / ".env"
    url = "postgresql+psycopg2://localhost/example"
    assert configure(env, "postgresql", url) == url
    assert not env.exists()
