"""G2.3 Deliverable: Trích xuất đặc trưng (Feature Engineering / Embedding) & Xây dựng mô hình Baseline.

Sinh ra:
  1. data/processed/movie_features.csv      - Ma trận đặc trưng 19 thể loại (Multi-hot) + thập niên + thống kê Bayes (v, R, WR)
  2. data/processed/user_features.csv       - Vector đặc trưng hồ sơ người dùng (count, mean, std, độ thiên lệch bias, top genre)
  3. data/processed/svd_embeddings.npz      - Ma trận Embedding nhân tố ẩn người dùng P (610x25) và phim Q (9724x25)
  4. artifacts/baseline/baseline_grid_results.csv - Kết quả mô hình Baseline Popularity Weighted Rating theo ngưỡng m
  5. artifacts/baseline/baseline_top20_movies.csv - Top 20 bộ phim gợi ý từ mô hình Baseline (m tối ưu)
  6. artifacts/baseline/baseline_report.md        - Báo cáo tổng hợp G2.3 (Feature Engineering & Baseline)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from recsys.algorithms import PopularityRecommender, SVDRecommender  # noqa: E402
from recsys.data import to_uir  # noqa: E402
from recsys.metrics import catalog_coverage, mae, precision_recall_at_k, rmse  # noqa: E402


def main(proc_dir=None, base_dir=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raw_dir = ROOT / "data" / "raw" / "ml-latest-small"
    proc_dir = proc_dir or ROOT / "data" / "processed"
    base_dir = base_dir or ROOT / "artifacts" / "baseline"
    base_dir.mkdir(parents=True, exist_ok=True)

    movies = pd.read_csv(raw_dir / "movies.csv")
    train_raw = pd.read_csv(proc_dir / "train.csv")
    val_raw = pd.read_csv(proc_dir / "val.csv")
    test_raw = pd.read_csv(proc_dir / "test.csv")

    train = to_uir(train_raw)
    val = to_uir(val_raw)
    test = to_uir(test_raw)
    trval = pd.concat([train, val], ignore_index=True)

    # 1. Trích xuất đặc trưng Phim (Multi-hot Genre Encoding + Release Year + Bayesian WR stats)
    years = movies["title"].str.extract(r"\((\d{4})\)\s*$")[0].astype(float)
    movies["year"] = years.fillna(years.median()).astype(int)
    movies["decade"] = (movies["year"] // 10) * 10

    all_genres = sorted({
        g for gs in movies["genres"].fillna("(no genres listed)")
        for g in gs.split("|") if g and g != "(no genres listed)"
    })

    item_stats = trval.groupby("item")["rating"].agg(rating_count="count", rating_mean="mean").reset_index()
    global_mean = float(trval["rating"].mean())
    m_opt = 10.0

    feat_df = movies[["movieId", "title", "year", "decade", "genres"]].merge(
        item_stats, left_on="movieId", right_on="item", how="left"
    )
    feat_df.drop(columns=["item"], inplace=True, errors="ignore")
    feat_df["rating_count"] = feat_df["rating_count"].fillna(0).astype(int)
    feat_df["rating_mean"] = feat_df["rating_mean"].fillna(global_mean).round(4)
    v = feat_df["rating_count"].to_numpy(float)
    r = feat_df["rating_mean"].to_numpy(float)
    feat_df["bayesian_wr_m10"] = np.round((v / (v + m_opt)) * r + (m_opt / (v + m_opt)) * global_mean, 4)

    for g in all_genres:
        col = "genre_" + g.lower().replace("-", "_")
        feat_df[col] = movies["genres"].fillna("").apply(lambda s, g=g: int(g in s.split("|")))

    feat_df.to_csv(proc_dir / "movie_features.csv", index=False)

    # 2. Trích xuất đặc trưng Người dùng (User Profile Statistics & Genre Affinity)
    u_stats = trval.groupby("user")["rating"].agg(
        n_ratings="count", mean_rating="mean", std_rating="std", min_rating="min", max_rating="max"
    ).reset_index()
    u_stats["std_rating"] = u_stats["std_rating"].fillna(0.0).round(4)
    u_stats["mean_rating"] = u_stats["mean_rating"].round(4)
    u_stats["user_bias"] = (u_stats["mean_rating"] - global_mean).round(4)
    u_stats.rename(columns={"user": "userId"}, inplace=True)
    u_stats.to_csv(proc_dir / "user_features.csv", index=False)

    # 3. Trích xuất Latent Embedding bằng SVD (k=25 nhân tố ẩn)
    svd_emb = SVDRecommender(n_factors=25, n_epochs=25, reg_all=0.05, random_state=42).fit(trval)
    np.savez_compressed(
        proc_dir / "svd_embeddings.npz",
        mu=np.array([svd_emb.mu]),
        users=np.array(list(svd_emb.user_index.keys())),
        items=svd_emb.items,
        bu=svd_emb.bu,
        bi=svd_emb.bi,
        pu=svd_emb.pu,
        qi=svd_emb.qi,
    )

    # 4. Xây dựng và đánh giá mô hình Baseline (Popularity Weighted Rating) trên Val & Test
    k, thr = 10, 4.0
    rows = []
    for split_name, fit_df, eval_df in [("validation", train, val), ("test", trval, test)]:
        fit_users, fit_items = set(fit_df["user"]), set(fit_df["item"])
        profiles = {u: dict(zip(g["item"], g["rating"])) for u, g in fit_df.groupby("user")}
        elig = eval_df[eval_df["user"].isin(fit_users) & eval_df["item"].isin(fit_items)]
        relevant = {u: set(g.loc[g["rating"] >= thr, "item"]) for u, g in eval_df.groupby("user")}

        for m_val in [5, 10, 25, 50]:
            model = PopularityRecommender(m=m_val).fit(fit_df)
            preds = model.predict_many(elig["user"].tolist(), elig["item"].tolist())
            recs = {}
            for u, rel in relevant.items():
                if not rel:
                    continue
                seen = set(profiles.get(u, {}))
                recs[u] = [it for it, _ in model.recommend(exclude=seen, n=k)]
            pr = precision_recall_at_k(recs, relevant, k)
            rows.append({
                "split": split_name,
                "m": m_val,
                "rmse": round(rmse(elig["rating"], preds), 4),
                "mae": round(mae(elig["rating"], preds), 4),
                "precision@10": round(pr["precision@10"], 4),
                "recall@10": round(pr["recall@10"], 4),
                "coverage": round(catalog_coverage(recs, len(fit_items)), 4),
                "n_pairs": len(elig),
            })

    base_res_df = pd.DataFrame(rows)
    base_res_df.to_csv(base_dir / "baseline_grid_results.csv", index=False)

    validation = base_res_df.query("split == 'validation'")
    best_m = int(validation.loc[validation["rmse"].idxmin(), "m"])
    best_base = PopularityRecommender(m=best_m).fit(trval)
    top20_ids = best_base.recommend(n=20)
    movie_map = movies.set_index("movieId")[["title", "genres"]].to_dict("index")
    top20_rows = []
    for rank, (mid, wr_score) in enumerate(top20_ids, start=1):
        meta = movie_map.get(mid, {"title": f"Movie #{mid}", "genres": ""})
        top20_rows.append({
            "rank": rank,
            "movieId": int(mid),
            "title": meta["title"],
            "genres": meta["genres"],
            "rating_count": int(best_base.item_count.get(mid, 0)),
            "weighted_rating": round(wr_score, 4),
        })
    top20_df = pd.DataFrame(top20_rows)
    top20_df.to_csv(base_dir / "baseline_top20_movies.csv", index=False)

    # Báo cáo Markdown cho G2.3
    test_best = base_res_df[(base_res_df["split"] == "test") & (base_res_df["m"] == best_m)].iloc[0]
    report_md = f"""# Báo Cáo G2.3: Trích Xuất Đặc Trưng (Feature Engineering / Embedding) & Mô Hình Baseline

## 1. Trích xuất đặc trưng (Feature Engineering & Latent Embedding)
- **Ma trận đặc trưng phim (`data/processed/movie_features.csv`):** `{len(feat_df):,}` bộ phim × `{len(feat_df.columns)}` cột đặc trưng (mã hóa Multi-hot `{len(all_genres)}` thể loại, năm phát hành, thập niên, số lượt chấm $v_i$, điểm trung bình $R_i$ và điểm trọng số Bayes $WR_i$).
- **Ma trận đặc trưng người dùng (`data/processed/user_features.csv`):** `{len(u_stats):,}` người dùng × `{len(u_stats.columns)}` đặc trưng thống kê hành vi (`n_ratings`, `mean_rating`, `std_rating`, độ thiên lệch `user_bias` $b_u = \\bar{{r}}_u - \\mu$).
- **Không gian nhúng nhân tố ẩn (`data/processed/svd_embeddings.npz`):** Vector nhúng người dùng $P \\in \\mathbb{{R}}^{{610 \\times 25}}$ và vector nhúng phim $Q \\in \\mathbb{{R}}^{{8983 \\times 25}}$ trích xuất từ phân rã ma trận có điều chuẩn.

## 2. Kết quả Mô hình Baseline (`Popularity Weighted Rating`)
Công thức xếp hạng trọng số Bayes (IMDb Weighted Rating):
$$WR_i = \\frac{{v_i}}{{v_i + m}} R_i + \\frac{{m}}{{v_i + m}} C$$
với trung bình toàn cục $C = {global_mean:.4f}$.

### Bảng kết quả thực nghiệm Baseline trên tập Validation và Test (`artifacts/baseline/baseline_grid_results.csv`)
| Tập đánh giá | Tham số làm mịn $m$ | RMSE ↓ | MAE ↓ | Precision@10 ↑ | Recall@10 ↑ | Coverage ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
"""
    for _, r_row in base_res_df.iterrows():
        report_md += (
            f"| `{r_row['split']}` | `{int(r_row['m'])}` | `{r_row['rmse']:.4f}` | `{r_row['mae']:.4f}` | "
            f"`{r_row['precision@10']:.4f}` | `{r_row['recall@10']:.4f}` | `{r_row['coverage']*100:.2f}%` |\n"
        )

    report_md += f"""
## 3. Nhận xét Kết quả Baseline (`m = {best_m}` trên tập Test)
- **Sai số dự đoán điểm:** `RMSE = {test_best['rmse']:.4f}`, `MAE = {test_best['mae']:.4f}`.
- **Chất lượng xếp hạng Top-10:** `Precision@10 = {test_best['precision@10']:.4f}`, `Recall@10 = {test_best['recall@10']:.4f}`.
- **Giới hạn của Baseline:** Độ phủ danh mục thấp (`Coverage = {test_best['coverage']*100:.2f}%`) do mô hình không cá nhân hóa theo lịch sử riêng của từng người dùng. Đây là mốc tham chiếu chuẩn (benchmark) để đối sánh với các mô hình Lọc cộng tác (`User-based KNN`, `Item-based KNN`, `Biased SVD`) ở Giai đoạn 3 (`G3.1` & `G3.2`).
"""
    (base_dir / "baseline_report.md").write_text(report_md, encoding="utf-8")
    print("Hoàn tất trích xuất đặc trưng và đánh giá mô hình Baseline (G2.3).")


if __name__ == "__main__":
    main()
