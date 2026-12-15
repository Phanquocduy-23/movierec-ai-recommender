"""Số liệu dùng chung cho Chương 5, báo cáo tuần và slide."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FULL = DOCS / "Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx"
SHORT = DOCS / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx"
# Published benchmark. Do not silently switch to the latest local or quick run.
SOURCE = ROOT / "artifacts/experiments/20261109-224136/run_info.json"
RUN = json.loads(SOURCE.read_text("utf-8"))
METHODS = {"popular": "Trọng số Bayes", "user_knn": "User-KNN", "item_knn": "Item-KNN", "svd": "Biased SVD"}


def by_method(key):
    rows = {row["method"]: row for row in RUN[key]}
    if RUN["quick"] or rows.keys() != METHODS.keys():
        raise ValueError(f"Thiếu cấu hình đầy đủ trong {key}")
    return rows


TEST = by_method("test_results")
CV = by_method("cv_results")
CHANGE = by_method("before_after_optimization")


def vn(value, places=4):
    return f"{float(value):.{places}f}".replace(".", ",")


def pct(value):
    return vn(float(value) * 100, 2) + "%"


def test_rows():
    return [[name, vn(t["rmse"]), vn(t["mae"]), pct(t["precision@10"]), pct(t["recall@10"]), pct(t["coverage"])]
            for m, name in METHODS.items() for t in [TEST[m]]]


def variation(row, metric):
    return vn(row[f"cv_{metric}_mean"]) + " ± " + vn(row[f"cv_{metric}_std"])


def tuning_rows():
    return [[name, vn(c["rmse_before"]), vn(c["rmse_after"]), vn(c["rmse_improvement_pct"], 2) + "%",
             variation(CV[m], "rmse")] for m, name in METHODS.items() for c in [CHANGE[m]]]


def baseline_rows():
    path = ROOT / "artifacts/baseline/baseline_grid_results.csv"
    with path.open(encoding="utf-8-sig", newline="") as fp:
        return [["Xác thực" if r["split"] == "validation" else "Kiểm tra", r["m"], vn(r["rmse"]),
                 vn(r["mae"]), pct(r["precision@10"]), pct(r["recall@10"])]
                for r in csv.DictReader(fp) if int(r["m"]) in (5, 10)]
