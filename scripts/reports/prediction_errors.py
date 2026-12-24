"""Recompute Chapter 5 from the published split, without loading model files."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ml.train_evaluate import make_model
from recsys.data import sha256_file, to_uir
from recsys.metrics import precision_recall_at_k
from scripts.reports.report_data import METHODS, ROOT, RUN, TEST


def summarize(errors):
    errors = np.asarray(errors, dtype=float)
    if not errors.size or not np.isfinite(errors).all():
        raise ValueError("Missing or invalid predictions")
    absolute = np.abs(errors)
    return {
        "n": len(errors),
        "bias": float(errors.mean()),
        "mae": float(absolute.mean()),
        "rmse": float(np.sqrt(np.mean(errors ** 2))),
        "within_half": int((absolute <= 0.5).sum()),
        "within_one": int((absolute <= 1).sum()),
        "over_one": int((absolute > 1).sum()),
        "over_two": int((absolute > 2).sum()),
        "sse": float((errors ** 2).sum()),
    }


def load_split(name):
    path = ROOT / "data/processed" / (name + ".csv")
    if sha256_file(path) != RUN["data_hash"][name]:
        raise ValueError(f"{name}.csv differs from run {RUN['run_id']}")
    return to_uir(pd.read_csv(path))


def predictions(model, method, pairs, profiles):
    if method != "item_knn":
        return model.predict_many(pairs.user.tolist(), pairs["item"].tolist())
    scores = pd.Series(np.nan, index=pairs.index)
    for uid, group in pairs.groupby("user", sort=False):
        scores.loc[group.index] = model.predict_profile(profiles[uid], group["item"].tolist())
    return scores.to_numpy()


def analyze():
    fit = pd.concat([load_split("train"), load_split("val")], ignore_index=True)
    test = load_split("test")
    if set(zip(fit.user, fit["item"])) & set(zip(test.user, test["item"])):
        raise ValueError("Overlapping fit and test pairs")
    profiles = {u: dict(zip(g["item"], g.rating)) for u, g in fit.groupby("user")}
    known = test.user.isin(profiles) & test["item"].isin(fit["item"])
    pairs = test.loc[known].copy()
    pairs["support"] = pairs["item"].map(fit["item"].value_counts())
    threshold, k = RUN["relevance_threshold"], RUN["k"]
    result = {
        "run": RUN["run_id"], "fit": len(fit), "test": len(test), "eligible": len(pairs),
        "unknown_item": int((~test["item"].isin(fit["item"])).sum()),
        "relevant": int((test.rating >= threshold).sum()),
        "relevant_excluded": int((test.loc[~known, "rating"] >= threshold).sum()),
        "methods": {},
    }
    for method in METHODS:
        model = make_model(method, RUN["chosen"][method]["params"], RUN["seed"]).fit(fit)
        scores = predictions(model, method, pairs, profiles)
        errors = scores - pairs.rating.to_numpy()
        stats = summarize(errors)
        reference = TEST[method]
        if (len(pairs) != reference["n_pairs_eligible"] or len(test) != reference["n_pairs_total"]
                or any(abs(stats[m] - reference[m]) > 1e-7 for m in ("mae", "rmse"))):
            raise ValueError(f"Metrics differ from the published test results for {method}")
        result["methods"][method] = stats
        if method == "svd":
            svd = model
            pairs["prediction"] = scores
            pairs["error"] = errors

    # Group labels describe the observed scores and the count of ratings in train + val.
    for field, edges, names in [
        ("rating", [0, 2, 3.5, 5], ["0.5-2", "2.5-3.5", "4-5"]),
        ("support", [0, 9, 49, np.inf], ["1-9", "10-49", "50+"]),
    ]:
        bins = pd.cut(pairs[field], edges, labels=names)
        if bins.isna().any():
            raise ValueError(f"Invalid group for {field}")
        result[field] = {label: summarize(g.error) for label, g in pairs.groupby(bins, observed=True)}

    relevant = pairs.loc[pairs.rating >= threshold].copy()
    # Recall uses all relevant test films, including unseen items.
    truth = {u: set(g.loc[g.rating >= threshold, "item"]) for u, g in test.groupby("user")}
    lists = {u: [i for i, _ in svd.recommend(u, n=k, exclude=set(profiles.get(u, {})))]
             for u, items in truth.items() if items}
    metrics = precision_recall_at_k(lists, truth, k)
    if any(abs(value - TEST["svd"][key]) > 1e-7 for key, value in metrics.items()):
        raise ValueError("SVD ranking differs from the published test")
    relevant["hit"] = [i in lists[u] for u, i in zip(relevant.user, relevant["item"])]
    close = relevant.error.abs() <= 0.5
    result["ranking"] = {
        **metrics,
        "eligible_relevant": len(relevant), "hits": int(relevant.hit.sum()),
        "close": int(close.sum()), "close_misses": int((close & ~relevant.hit).sum()),
    }
    # Select the extremes and the most accurate missed relevant rating deterministically.
    titles = pd.read_csv(ROOT / "data/raw/ml-latest-small/movies.csv").set_index("movieId").title
    examples = {}
    for key, index in [
        ("over", pairs.error.idxmax()), ("under", pairs.error.idxmin()),
        ("miss", relevant.loc[~relevant.hit, "error"].abs().idxmin()),
    ]:
        row = pairs.loc[index]
        uid, movie = int(row.user), int(row["item"])
        ranking = svd.recommend(uid, n=len(svd.items), exclude=set(profiles[uid]))
        rank = next(i for i, (item, _) in enumerate(ranking, 1) if item == movie)
        score = ranking[rank - 1][1]
        examples[key] = {
            "user": uid, "movie": movie, "title": str(titles.at[movie]),
            "rank": rank, "tied": sum(s == score for _, s in ranking),
            "actual": float(row.rating), "prediction": float(row.prediction),
            "error": float(row.error), "support": int(row.support),
        }
    result["examples"] = examples
    return result


def check_report(result):
    """Compare the four Word tables at their displayed precision, including labels."""
    from scripts.reports.report_data import chapter5, vn

    tables, _ = chapter5()

    def count(value):
        return f"{value:,}".replace(",", ".")

    def signed(value):
        return ("+" if value > 0 else "−" if value < 0 else "") + vn(abs(value))

    def compare(number, rows):
        actual = tables[number][1:]
        if len(actual) != len(rows):
            raise ValueError(f"Bảng 5.{number} thiếu hoặc thừa dòng.")
        for row, expected in zip(actual, rows):
            if row != expected:
                raise ValueError(f"Bảng 5.{number}: {row} khác kết quả tính lại {expected}")

    distribution = []
    for key, label in METHODS.items():
        s = result["methods"][key]
        distribution.append([label, signed(s["bias"]), count(s["within_half"]),
                             count(s["within_one"] - s["within_half"]),
                             count(s["over_one"]), count(s["over_two"])])
    compare(12, distribution)
    for number, group, labels in [
        (13, "rating", {"0.5-2": "0,5–2,0", "2.5-3.5": "2,5–3,5", "4-5": "4,0–5,0"}),
        (14, "support", {"1-9": "1–9", "10-49": "10–49", "50+": "Từ 50"}),
    ]:
        rows = []
        for key, label in labels.items():
            s = result[group][key]
            rows.append([label, count(s["n"]), signed(s["bias"]), vn(s["mae"]),
                         vn(s["rmse"]), count(s["over_one"]), vn(100 * s["over_one"] / s["n"], 2)])
        compare(number, rows)
    compare(15, [[str(r["user"]), r["title"], vn(r["actual"], 1), vn(r["prediction"]),
                  signed(r["error"]), count(r["rank"])] for r in result["examples"].values()])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-report", action="store_true", help="Verify Word tables 5.12–5.15")
    args = parser.parse_args()
    result = analyze()
    if args.check_report:
        check_report(result)
        print(f"{result['run']} OK: tables 5.12–5.15, {result['eligible']} eligible ratings")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
