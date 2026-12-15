# Báo Cáo G2.3: Trích Xuất Đặc Trưng (Feature Engineering / Embedding) & Mô Hình Baseline

## 1. Trích xuất đặc trưng (Feature Engineering & Latent Embedding)
- **Phim.** Tệp `data/processed/movie_features.csv` có 9.742 phim và 27 cột. Ngoài mã `movieId`, mỗi phim có 26 trường mô tả, gồm tên phim, năm phát hành, thập niên, chuỗi thể loại, ba thống kê điểm và 19 cột đánh dấu thể loại. Nhãn `(no genres listed)` chỉ phim chưa phân loại.
- **Người dùng.** Tệp `data/processed/user_features.csv` có 610 người dùng. Ngoài mã `userId`, mỗi dòng ghi số lượt chấm, điểm trung bình, độ lệch chuẩn, điểm thấp nhất, điểm cao nhất và độ lệch so với trung bình chung.
- **Đặc trưng ẩn.** Tệp `data/processed/svd_embeddings.npz` lưu hai ma trận kích thước 610 × 25 cho người dùng và 8.604 × 25 cho phim có đánh giá trong hai tập đầu. Các vectơ này phục vụ khảo sát đặc trưng ở G2.3. Mô hình Biased SVD trong Bảng 5.2 dùng 15 nhân tố.

## 2. Kết quả Mô hình Baseline (`Popularity Weighted Rating`)
Công thức xếp hạng trọng số Bayes (IMDb Weighted Rating):
$$WR_i = \frac{v_i}{v_i + m} R_i + \frac{m}{v_i + m} C$$
Trên tập huấn luyện gộp với tập xác thực, điểm trung bình là $C = 3.5087$. Cột `bayesian_wr_m10` minh họa cách tính với $m = 10$. Cấu hình có RMSE thấp nhất trên tập xác thực là $m = 5$, được dùng để đối chiếu với Bảng 5.1.

### Bảng kết quả thực nghiệm Baseline trên tập Validation và Test (`artifacts/baseline/baseline_grid_results.csv`)
| Tập đánh giá | Tham số làm mịn $m$ | RMSE ↓ | MAE ↓ | Precision@10 ↑ | Recall@10 ↑ | Coverage ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `validation` | `5` | `0.9688` | `0.7475` | `2.07%` | `2.13%` | `0.56%` |
| `validation` | `10` | `0.9747` | `0.7529` | `3.99%` | `4.32%` | `0.66%` |
| `validation` | `25` | `0.9874` | `0.7650` | `4.92%` | `6.02%` | `0.78%` |
| `validation` | `50` | `0.9986` | `0.7760` | `5.22%` | `6.64%` | `0.85%` |
| `test` | `5` | `0.9743` | `0.7545` | `1.91%` | `2.14%` | `0.43%` |
| `test` | `10` | `0.9816` | `0.7614` | `3.26%` | `3.72%` | `0.65%` |
| `test` | `25` | `0.9964` | `0.7750` | `4.09%` | `4.73%` | `0.78%` |
| `test` | `50` | `1.0094` | `0.7869` | `4.40%` | `5.31%` | `0.84%` |

## 3. Nhận xét Kết quả Baseline (`m = 5` trên tập Test)
- **Sai số dự đoán điểm:** `RMSE = 0.9743`, `MAE = 0.7545`.
- **Chất lượng xếp hạng Top-10:** `Precision@10 = 1.91%`, `Recall@10 = 2.14%`.
- **Giới hạn của Baseline:** Độ phủ danh mục thấp (`Coverage = 0.43%`) do mô hình không cá nhân hóa theo lịch sử riêng của từng người dùng. Đây là mốc tham chiếu chuẩn (benchmark) để đối sánh với các mô hình Lọc cộng tác (`User-based KNN`, `Item-based KNN`, `Biased SVD`) ở Giai đoạn 3 (`G3.1` & `G3.2`).
