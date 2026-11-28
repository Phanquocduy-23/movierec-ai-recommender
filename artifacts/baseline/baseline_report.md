# Báo Cáo G2.3: Trích Xuất Đặc Trưng (Feature Engineering / Embedding) & Mô Hình Baseline

## 1. Trích xuất đặc trưng (Feature Engineering & Latent Embedding)
- **Ma trận đặc trưng phim (`data/processed/movie_features.csv`):** `9,742` bộ phim × `27` cột đặc trưng (mã hóa Multi-hot `19` thể loại, năm phát hành, thập niên, số lượt chấm $v_i$, điểm trung bình $R_i$ và điểm trọng số Bayes $WR_i$).
- **Ma trận đặc trưng người dùng (`data/processed/user_features.csv`):** `610` người dùng × `7` đặc trưng thống kê hành vi (`n_ratings`, `mean_rating`, `std_rating`, độ thiên lệch `user_bias` $b_u = \bar{r}_u - \mu$).
- **Không gian nhúng nhân tố ẩn (`data/processed/svd_embeddings.npz`):** Vector nhúng người dùng $P \in \mathbb{R}^{610 \times 25}$ và vector nhúng phim $Q \in \mathbb{R}^{8983 \times 25}$ trích xuất từ phân rã ma trận có điều chuẩn.

## 2. Kết quả Mô hình Baseline (`Popularity Weighted Rating`)
Công thức xếp hạng trọng số Bayes (IMDb Weighted Rating):
$$WR_i = \frac{v_i}{v_i + m} R_i + \frac{m}{v_i + m} C$$
với trung bình toàn cục $C = 3.5087$.

### Bảng kết quả thực nghiệm Baseline trên tập Validation và Test (`artifacts/baseline/baseline_grid_results.csv`)
| Tập đánh giá | Tham số làm mịn $m$ | RMSE ↓ | MAE ↓ | Precision@10 ↑ | Recall@10 ↑ | Coverage ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `validation` | `5` | `0.9688` | `0.7475` | `0.0207` | `0.0213` | `0.56%` |
| `validation` | `10` | `0.9747` | `0.7529` | `0.0399` | `0.0432` | `0.66%` |
| `validation` | `25` | `0.9874` | `0.7650` | `0.0492` | `0.0602` | `0.78%` |
| `validation` | `50` | `0.9986` | `0.7760` | `0.0522` | `0.0664` | `0.85%` |
| `test` | `5` | `0.9743` | `0.7545` | `0.0191` | `0.0214` | `0.43%` |
| `test` | `10` | `0.9816` | `0.7614` | `0.0326` | `0.0372` | `0.65%` |
| `test` | `25` | `0.9964` | `0.7750` | `0.0409` | `0.0473` | `0.78%` |
| `test` | `50` | `1.0094` | `0.7869` | `0.0440` | `0.0531` | `0.84%` |

## 3. Nhận xét Kết quả Baseline (`m = 10` trên tập Test)
- **Sai số dự đoán điểm:** `RMSE = 0.9816`, `MAE = 0.7614`.
- **Chất lượng xếp hạng Top-10:** `Precision@10 = 0.0326`, `Recall@10 = 0.0372`.
- **Giới hạn của Baseline:** Độ phủ danh mục thấp (`Coverage = 0.65%`) do mô hình không cá nhân hóa theo lịch sử riêng của từng người dùng. Đây là mốc tham chiếu chuẩn (benchmark) để đối sánh với các mô hình Lọc cộng tác (`User-based KNN`, `Item-based KNN`, `Biased SVD`) ở Giai đoạn 3 (`G3.1` & `G3.2`).
