"""Check repeatability of full/quick experiments without loading pickle files."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from report_data import METHODS, RUN, SOURCE, ROOT


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def compare(folder, quick):
    info = json.loads((folder / "run_info.json").read_text(encoding="utf-8"))
    require(info["quick"] is quick, f"Wrong run type in {folder}")
    require(info["data_hash"] == RUN["data_hash"], "Different train/validation/test data")
    with (folder / "val_results.csv").open(encoding="utf-8-sig", newline="") as fp:
        grid = list(csv.DictReader(fp))
    require(len(grid) == (4 if quick else 18), "Unexpected grid size")
    for method in METHODS:
        model = folder / info["saved_models"][method]
        require(model.is_file() and model.stat().st_size, f"Missing {model}")
    for field, metrics in [
        ("test_results", ["rmse", "mae", "precision@10", "recall@10", "coverage",
                          "n_pairs_eligible", "n_pairs_total", "n_users_ranked"]),
        ("cv_results", ["n_folds", "cv_rmse_mean", "cv_rmse_std", "cv_mae_mean", "cv_mae_std"]),
        ("before_after_optimization", ["rmse_before", "rmse_after", "rmse_improvement_pct",
                                       "overfit_gap_before", "overfit_gap_after"]),
    ]:
        actual = {x["method"]: x for x in info[field]}
        require(len(info[field]) == 4 and set(actual) == set(METHODS), field)
        if quick:
            continue
        for reference in RUN[field]:
            method = reference["method"]
            row = actual[method]
            for key in metrics:
                require(round(row[key], 4) == round(reference[key], 4),
                        f"{method} {key}: {row[key]} vs {reference[key]}")
    print(folder.name, "OK", len(grid), "configurations, 4 models")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-quick", action="store_true")
    args = parser.parse_args()
    for key, expected in RUN["data_hash"].items():
        file = ROOT / "data" / "processed" / (key + ".csv")
        data = file.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        require(hashlib.sha256(data).hexdigest() == expected, f"Hash mismatch: {file}")
    candidates = sorted(SOURCE.parent.parent.glob("*/run_info.json"), reverse=True)
    for quick in ([False, True] if args.include_quick else [False]):
        new = next((p for p in candidates if p != SOURCE
                    and json.loads(p.read_text(encoding="utf-8"))["quick"] is quick), None)
        require(new, f"Run the experiment first (quick={quick})")
        compare(new.parent, quick)


if __name__ == "__main__":
    main()
