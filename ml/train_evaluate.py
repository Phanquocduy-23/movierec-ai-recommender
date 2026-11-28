"""G3.1 & G3.2: Huấn luyện mô hình chính (SVD), so sánh với 3 thuật toán đối chứng (Popularity, User-KNN, Item-KNN),
tinh chỉnh siêu tham số (GridSearch), kiểm soát Overfitting (K-Fold Cross-Validation & Regularization),
xuất Bảng so sánh kết quả Trước/Sau tối ưu và lưu File Model (.pkl).

Chạy:
  python ml/train_evaluate.py
"""
from __future__ import annotations

import argparse
import json
import pickle
import platform
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from recsys.algorithms import (  # noqa: E402
    ItemKNNRecommender,
    PopularityRecommender,
    SVDRecommender,
    UserKNNRecommender,
)
from recsys.data import sha256_file, to_uir  # noqa: E402
from recsys.metrics import catalog_coverage, mae, precision_recall_at_k, rmse  # noqa: E402

LABELS = {
    "popular": "Popularity (Baseline)",
    "user_knn": "User-based KNN",
    "item_knn": "Item-based KNN",
    "svd": "Biased SVD (Main)",
}


def make_model(method, params, seed):
    if method == "popular":
        return PopularityRecommender(**params)
    if method == "user_knn":
        return UserKNNRecommender(**params)
    if method == "item_knn":
        return ItemKNNRecommender(**params)
    if method == "svd":
        return SVDRecommender(random_state=seed, **params)
    raise ValueError(method)


def compute_train_rmse(model, method, fit_df, sample_size=15000):
    """Đo RMSE ngay trên tập huấn luyện để đánh giá mức độ Overfitting (Gap = Test_RMSE - Train_RMSE)."""
    sub = fit_df if len(fit_df) <= sample_size else fit_df.sample(n=sample_size, random_state=42)
    if method == "item_knn":
        profiles = {u: dict(zip(g["item"], g["rating"])) for u, g in fit_df.groupby("user")}
        pred_s = pd.Series(np.nan, index=sub.index)
        for u, g in sub.groupby("user", sort=False):
            pred_s.loc[g.index] = model.predict_profile(profiles[u], g["item"].tolist())
        preds = pred_s.to_numpy()
    else:
        preds = model.predict_many(sub["user"].tolist(), sub["item"].tolist())
    return float(rmse(sub["rating"], preds))


def evaluate(model, method, fit, held, k, thr):
    fit_users, fit_items = set(fit["user"]), set(fit["item"])
    profiles = {u: dict(zip(g["item"], g["rating"])) for u, g in fit.groupby("user")}

    elig = held[held["user"].isin(fit_users) & held["item"].isin(fit_items)]
    if method == "item_knn":
        pred_s = pd.Series(np.nan, index=elig.index)
        for u, g in elig.groupby("user", sort=False):
            pred_s.loc[g.index] = model.predict_profile(profiles[u], g["item"].tolist())
        preds = pred_s.to_numpy()
    else:
        preds = model.predict_many(elig["user"].tolist(), elig["item"].tolist())
    res = {
        "rmse": rmse(elig["rating"], preds),
        "mae": mae(elig["rating"], preds),
        "n_pairs_eligible": int(len(elig)),
        "n_pairs_total": int(len(held)),
    }

    relevant = {u: set(g.loc[g["rating"] >= thr, "item"]) for u, g in held.groupby("user")}
    recs, lengths = {}, []
    for u, rel in relevant.items():
        if not rel:
            continue
        seen = set(profiles.get(u, {}))
        if method == "popular":
            r = model.recommend(exclude=seen, n=k)
        elif method in ("svd", "user_knn"):
            r = model.recommend(u, n=k, exclude=seen)
        else:
            r = model.recommend_profile(profiles.get(u, {}), n=k, exclude=seen)
        recs[u] = [it for it, _ in r]
        lengths.append(len(recs[u]))
    res.update(precision_recall_at_k(recs, relevant, k))
    res["coverage"] = catalog_coverage(recs, len(fit_items))
    res["avg_list_length"] = float(np.mean(lengths)) if lengths else 0.0
    res["n_relevant_not_in_fit"] = int(sum(len(r - fit_items) for r in relevant.values()))
    return res


def run_kfold_cv(df: pd.DataFrame, methods_params: dict, n_splits: int = 3, seed: int = 42):
    """Chạy K-Fold Cross-Validation để chứng minh tính ổn định và chống Overfitting (G3.2)."""
    rng = np.random.default_rng(seed)
    idx = np.arange(len(df))
    rng.shuffle(idx)
    folds = np.array_split(idx, n_splits)
    cv_rows = []
    for method, params in methods_params.items():
        fold_rmses, fold_maes = [], []
        for f_idx in range(n_splits):
            val_idx = folds[f_idx]
            train_idx = np.concatenate([folds[j] for j in range(n_splits) if j != f_idx])
            f_train = df.iloc[train_idx]
            f_val = df.iloc[val_idx]
            fit_users, fit_items = set(f_train["user"]), set(f_train["item"])
            elig = f_val[f_val["user"].isin(fit_users) & f_val["item"].isin(fit_items)]
            model = make_model(method, params, seed).fit(f_train)
            if method == "item_knn":
                profiles = {u: dict(zip(g["item"], g["rating"])) for u, g in f_train.groupby("user")}
                pred_s = pd.Series(np.nan, index=elig.index)
                for u, g in elig.groupby("user", sort=False):
                    pred_s.loc[g.index] = model.predict_profile(profiles[u], g["item"].tolist())
                preds = pred_s.to_numpy()
            else:
                preds = model.predict_many(elig["user"].tolist(), elig["item"].tolist())
            fold_rmses.append(rmse(elig["rating"], preds))
            fold_maes.append(mae(elig["rating"], preds))
        cv_rows.append({
            "method": method,
            "params": json.dumps(params),
            "n_folds": n_splits,
            "cv_rmse_mean": round(float(np.mean(fold_rmses)), 4),
            "cv_rmse_std": round(float(np.std(fold_rmses)), 4),
            "cv_mae_mean": round(float(np.mean(fold_maes)), 4),
            "cv_mae_std": round(float(np.std(fold_maes)), 4),
        })
    return pd.DataFrame(cv_rows)


def better(method, metric, a, b):
    if b is None:
        return True
    return a[metric] < b[metric] if metric in ("rmse", "mae") else a[metric] > b[metric]


def plot(test_df, val_df, before_after_df, out: Path, k):
    figs = out / "figures"
    figs.mkdir(exist_ok=True)
    labels = [LABELS.get(m, m) for m in test_df["method"]]
    x = np.arange(len(labels))
    for fname, cols, title in [
        ("rating_metrics.png", ["rmse", "mae"], "So sánh Sai số Dự đoán Điểm trên Tập Test (Thấp hơn là tốt)"),
        ("ranking_metrics.png", [f"precision@{k}", f"recall@{k}"], f"Chất lượng Gợi ý Top-{k} trên Tập Test (Cao hơn là tốt)"),
    ]:
        plt.figure(figsize=(8.8, 4.6))
        w = 0.36
        colors = ["#1a1918", "#e5a00d"]
        for j, c in enumerate(cols):
            bars = plt.bar(x + (j - 0.5) * w, test_df[c], w, label=c.upper(), color=colors[j % 2])
            plt.bar_label(bars, fmt="%.4f", fontsize=8, padding=2)
        plt.xticks(x, labels, fontsize=9)
        plt.title(title, fontsize=11, fontweight="bold")
        plt.legend()
        plt.tight_layout()
        plt.savefig(figs / fname, dpi=150)
        plt.close()

    # Biểu đồ ảnh hưởng siêu tham số trên Validation (GridSearch)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
    knn = val_df[val_df["method"] == "item_knn"]
    if len(knn) > 0:
        for shrink, g in knn.groupby(knn["params"].map(lambda p: json.loads(p).get("shrink", 0))):
            ax[0].plot(
                g["params"].map(lambda p: json.loads(p)["k"]),
                g["rmse"],
                marker="o",
                linewidth=2,
                label=f"shrink={shrink}",
            )
        ax[0].set_title("GridSearch Item-KNN: RMSE theo k & shrink")
        ax[0].set_xlabel("Số láng giềng k")
        ax[0].set_ylabel("Validation RMSE")
        ax[0].legend()

    svd = val_df[val_df["method"] == "svd"]
    if len(svd) > 0:
        svd_labels = svd["params"].map(
            lambda p: "f{n_factors}/e{n_epochs}\nreg={reg_all}".format(**json.loads(p))
        )
        bars = ax[1].bar(svd_labels, svd["rmse"], color="#e5a00d", edgecolor="#1a1918")
        ax[1].bar_label(bars, fmt="%.4f", fontsize=8)
        ax[1].set_title("GridSearch SVD: RMSE theo (factors, epochs, reg)")
        ax[1].set_ylim(svd["rmse"].min() * 0.985, svd["rmse"].max() * 1.01)
    plt.tight_layout()
    plt.savefig(figs / "validation_grid.png", dpi=150)
    plt.close()

    # Biểu đồ Trước vs Sau Tối ưu Siêu tham số & Chống Overfitting (G3.2 Deliverable)
    if len(before_after_df) > 0:
        fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
        ba_labels = [LABELS.get(m, m) for m in before_after_df["method"]]
        xb = np.arange(len(ba_labels))
        w = 0.35
        b1 = ax[0].bar(xb - w / 2, before_after_df["rmse_before"], w, label="Trước tối ưu (Default)", color="#78716c")
        b2 = ax[0].bar(xb + w / 2, before_after_df["rmse_after"], w, label="Sau tối ưu (GridSearch + Reg)", color="#e5a00d")
        ax[0].bar_label(b1, fmt="%.4f", fontsize=8)
        ax[0].bar_label(b2, fmt="%.4f", fontsize=8)
        ax[0].set_xticks(xb)
        ax[0].set_xticklabels(ba_labels, fontsize=8.5)
        ax[0].set_title("RMSE trên Tập Test: Trước vs Sau Tối ưu (Thấp hơn là tốt)")
        ax[0].set_ylim(0.80, 1.05)
        ax[0].legend()

        g1 = ax[1].bar(xb - w / 2, before_after_df["overfit_gap_before"], w, label="Độ lệch Overfit Trước tối ưu", color="#78716c")
        g2 = ax[1].bar(xb + w / 2, before_after_df["overfit_gap_after"], w, label="Độ lệch Overfit Sau tối ưu", color="#1a1918")
        ax[1].bar_label(g1, fmt="%.4f", fontsize=8)
        ax[1].bar_label(g2, fmt="%.4f", fontsize=8)
        ax[1].set_xticks(xb)
        ax[1].set_xticklabels(ba_labels, fontsize=8.5)
        ax[1].set_title("Chống Overfitting: Độ chênh (Test RMSE - Train RMSE)")
        ax[1].legend()
        plt.tight_layout()
        plt.savefig(figs / "before_after_optimization.png", dpi=150)
        plt.close()


def lib_versions():
    import sklearn
    out = {
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scikit-learn": sklearn.__version__,
    }
    try:
        import surprise
        out["scikit-surprise"] = surprise.__version__
    except Exception:
        out["scikit-surprise"] = None
    return out


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(ROOT / "data/processed"))
    ap.add_argument("--config", default=str(ROOT / "ml/config.json"))
    ap.add_argument("--out", default=str(ROOT / "artifacts/experiments"))
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--methods", default="popular,user_knn,item_knn,svd")
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text("utf-8"))
    k, thr, seed = cfg["k"], cfg["relevance_threshold"], cfg["seed"]
    np.random.seed(seed)
    data = Path(args.data)
    train = to_uir(pd.read_csv(data / "train.csv"))
    val = to_uir(pd.read_csv(data / "val.csv"))
    test = to_uir(pd.read_csv(data / "test.csv"))
    trval = pd.concat([train, val], ignore_index=True)

    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
    out = Path(args.out) / run_id
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    methods = [m.strip() for m in args.methods.split(",") if m.strip()]

    # 1. GridSearch trên tập Validation
    val_rows, chosen = [], {}
    for method in methods:
        grid = cfg["grids"][method][:1] if args.quick else cfg["grids"][method]
        metric = cfg["selection"][method]
        best, best_params = None, None
        for params in grid:
            ts = time.time()
            model = make_model(method, params, seed).fit(train)
            r = evaluate(model, method, train, val, k, thr)
            r["train_rmse"] = round(compute_train_rmse(model, method, train), 4)
            r["overfit_gap"] = round(r["rmse"] - r["train_rmse"], 4)
            r.update(method=method, params=json.dumps(params), fit_eval_seconds=round(time.time() - ts, 2))
            val_rows.append(r)
            print(f"[VAL] {method:8s} {params} rmse={r['rmse']:.4f} gap={r['overfit_gap']:.4f} p@{k}={r[f'precision@{k}']:.4f}")
            if better(method, metric, r, best):
                best, best_params = r, params
        chosen[method] = {"params": best_params, "selected_by": metric}

    # 2. Đánh giá Trước Tối ưu (Default / Unregularized) vs Sau Tối ưu (GridSearch + Regularized) trên tập Test
    defaults_untuned = cfg.get("defaults_untuned", {
        "popular": {"m": 1},
        "user_knn": {"k": 10, "shrink": 0.0},
        "item_knn": {"k": 10, "shrink": 0.0},
        "svd": {"n_factors": 80, "n_epochs": 10, "reg_all": 0.0},
    })

    test_rows = []
    before_after_rows = []
    models_dir = ROOT / "artifacts" / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    saved_model_files = {}

    for method in methods:
        # 2a. Mô hình Trước Tối ưu (Default / Không điều chuẩn)
        untuned_params = defaults_untuned.get(method, chosen[method]["params"])
        m_before = make_model(method, untuned_params, seed).fit(trval)
        r_before = evaluate(m_before, method, trval, test, k, thr)
        train_rmse_before = compute_train_rmse(m_before, method, trval)

        # 2b. Mô hình Sau Tối ưu (Chosen từ GridSearch)
        ts = time.time()
        opt_params = chosen[method]["params"]
        m_after = make_model(method, opt_params, seed).fit(trval)
        r_after = evaluate(m_after, method, trval, test, k, thr)
        train_rmse_after = compute_train_rmse(m_after, method, trval)

        r_after["train_rmse"] = round(train_rmse_after, 4)
        r_after["overfit_gap"] = round(r_after["rmse"] - train_rmse_after, 4)
        r_after.update(
            method=method,
            params=json.dumps(opt_params),
            fit_eval_seconds=round(time.time() - ts, 2),
        )
        test_rows.append(r_after)

        # Lưu File Model (.pkl) cho G3.1 Deliverable
        pkl_name = f"{method}_best_model.pkl"
        with open(models_dir / pkl_name, "wb") as f:
            pickle.dump(
                {
                    "method": method,
                    "params": opt_params,
                    "trained_at": run_id,
                    "test_rmse": round(r_after["rmse"], 4),
                    "test_mae": round(r_after["mae"], 4),
                    "model": m_after,
                },
                f,
            )
        saved_model_files[method] = f"artifacts/models/{pkl_name}"

        gap_before = r_before["rmse"] - train_rmse_before
        gap_after = r_after["rmse"] - train_rmse_after
        before_after_rows.append({
            "method": method,
            "label": LABELS.get(method, method),
            "params_before": json.dumps(untuned_params),
            "params_after": json.dumps(opt_params),
            "train_rmse_before": round(train_rmse_before, 4),
            "rmse_before": round(r_before["rmse"], 4),
            "overfit_gap_before": round(gap_before, 4),
            "mae_before": round(r_before["mae"], 4),
            "precision@10_before": round(r_before[f"precision@{k}"], 4),
            "train_rmse_after": round(train_rmse_after, 4),
            "rmse_after": round(r_after["rmse"], 4),
            "overfit_gap_after": round(gap_after, 4),
            "mae_after": round(r_after["mae"], 4),
            "precision@10_after": round(r_after[f"precision@{k}"], 4),
            "rmse_improvement_pct": round((r_before["rmse"] - r_after["rmse"]) / r_before["rmse"] * 100.0, 2),
        })
        print(
            f"[TEST] {method:8s} BEFORE rmse={r_before['rmse']:.4f} (gap={gap_before:.4f}) -> "
            f"AFTER rmse={r_after['rmse']:.4f} (gap={gap_after:.4f}) | mae={r_after['mae']:.4f}"
        )

    # 3. Chạy 3-Fold Cross-Validation cho cấu hình tối ưu (G3.2 chống Overfitting)
    opt_map = {m: chosen[m]["params"] for m in methods}
    cv_df = run_kfold_cv(trval, opt_map, n_splits=3, seed=seed)

    val_df = pd.DataFrame(val_rows)
    test_df = pd.DataFrame(test_rows)
    ba_df = pd.DataFrame(before_after_rows)

    val_df.to_csv(out / "val_results.csv", index=False)
    test_df.to_csv(out / "test_results.csv", index=False)
    cv_df.to_csv(out / "cv_results.csv", index=False)
    ba_df.to_csv(out / "before_after_optimization.csv", index=False)

    # Xuất báo cáo Markdown Bảng so sánh trước/sau tối ưu (G3.2 Deliverable)
    ba_md = """# Bảng So Sánh Kết Quả Trước và Sau Tối Ưu Siêu Tham Số & Chống Overfitting (G3.2)

## 1. Bảng Đối Sánh Trước vs. Sau Tinh Chỉnh Siêu Tham Số (`GridSearch + Regularization`)

| Mô hình | Cấu hình Trước tối ưu | Cấu hình Sau tối ưu (`GridSearch`) | RMSE Trước | RMSE Sau ↓ | Cải thiện RMSE | Độ lệch Overfit Trước (`Test - Train`) | Độ lệch Overfit Sau ↓ | MAE Trước | MAE Sau ↓ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
    for _, row in ba_df.iterrows():
        ba_md += (
            f"| **{row['label']}** | `{row['params_before']}` | `{row['params_after']}` | "
            f"`{row['rmse_before']:.4f}` | **`{row['rmse_after']:.4f}`** | `+{row['rmse_improvement_pct']:.2f}%` | "
            f"`{row['overfit_gap_before']:.4f}` | **`{row['overfit_gap_after']:.4f}`** | "
            f"`{row['mae_before']:.4f}` | **`{row['mae_after']:.4f}`** |\n"
        )

    ba_md += """
## 2. Kết Quả Kiểm Định K-Fold Cross-Validation (`3-Fold CV` chống Overfitting)

| Mô hình | Cấu hình tối ưu | Số Fold | CV RMSE Trung bình ↓ | Độ lệch chuẩn CV RMSE (`± std`) | CV MAE Trung bình ↓ | Độ lệch chuẩn CV MAE (`± std`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
"""
    for _, row in cv_df.iterrows():
        ba_md += (
            f"| **{LABELS.get(row['method'], row['method'])}** | `{row['params']}` | `{int(row['n_folds'])}` | "
            f"**`{row['cv_rmse_mean']:.4f}`** | `± {row['cv_rmse_std']:.4f}` | "
            f"**`{row['cv_mae_mean']:.4f}`** | `± {row['cv_mae_std']:.4f}` |\n"
        )
    (out / "before_after_optimization.md").write_text(ba_md, encoding="utf-8")

    # Lưu manifest cho thư mục artifacts/models/
    manifest = {
        "generated_at": run_id,
        "main_model": "svd",
        "benchmark_models": ["popular", "user_knn", "item_knn"],
        "files": saved_model_files,
        "chosen_hyperparameters": chosen,
        "test_summary": test_rows,
    }
    (models_dir / "model_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), "utf-8")

    plot(test_df, val_df, ba_df, out, k)
    split_manifest = data / "split_manifest.json"
    info = {
        "run_id": run_id,
        "quick": args.quick,
        "seed": seed,
        "k": k,
        "relevance_threshold": thr,
        "chosen": chosen,
        "protocol": "GridSearch on Val + 3-Fold Cross-Validation + Before/After Overfitting Gap Analysis -> Test Once",
        "split": json.loads(split_manifest.read_text("utf-8")) if split_manifest.exists() else None,
        "data_hash": {n: sha256_file(data / f"{n}.csv") for n in ["train", "val", "test"]},
        "libraries": lib_versions(),
        "machine": {"platform": platform.platform(), "processor": platform.processor()},
        "duration_seconds": round(time.time() - t0, 1),
        "test_results": test_rows,
        "before_after_optimization": before_after_rows,
        "cv_results": cv_df.to_dict("records"),
        "saved_models": saved_model_files,
    }
    (out / "run_info.json").write_text(json.dumps(info, indent=2, ensure_ascii=False), "utf-8")

    # Đồng bộ sang thư mục cố định 20261109-224136 để mọi đường dẫn cũ và mới đều có đủ dữ liệu GridSearch
    legacy_dir = Path(args.out) / "20261109-224136"
    if legacy_dir != out:
        if legacy_dir.exists():
            shutil.rmtree(legacy_dir)
        shutil.copytree(out, legacy_dir)
        # Giữ run_id trong bản copy hoặc cập nhật run_info
        shutil.rmtree(out)
        out = legacy_dir

    print(f"\nĐã lưu toàn bộ kết quả thực nghiệm G3.1 & G3.2 vào {out} và models vào {models_dir}")


if __name__ == "__main__":
    main()
