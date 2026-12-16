# MovieRec Entity Ownership (15 Normalized 3NF Tables)

Tài liệu này quy định phân hệ (module) sở hữu duy nhất đối với từng bảng dữ liệu và thực thể SQLAlchemy 2.0 trong hệ thống **MovieRec** (`backend/app/models.py`).

| Bảng CSDL (`Database Table`) | Phân hệ sở hữu (`Owning Module`) | Thực thể ORM (`SQLAlchemy Entity`) | Vai trò nghiệp vụ |
| :--- | :--- | :--- | :--- |
| `roles` | `auth` (`routers/auth.py`) | `Role` | Danh mục vai trò truy cập (`user`, `admin`) |
| `users` | `auth` (`routers/auth.py`) | `User` | Tài khoản người dùng đăng ký trên Web (`web:<id>`) |
| `genres` | `movies` (`routers/movies.py`) | `Genre` | 19 thể loại trong bộ MovieLens gốc, loại trừ nhãn chưa phân loại |
| `movies` | `movies` (`routers/movies.py`) | `Movie` | 9.742 phim khi nhập MovieLens, gồm 18 phim chưa có đánh giá |
| `movie_genres` | `movies` (`routers/movies.py`) | `movie_genres` | Bảng liên kết nhiều–nhiều giữa Phim và Thể loại |
| `movie_links` | `movies` (`routers/movies.py`) | `MovieLink` | Ánh xạ mã phim MovieLens sang `imdb_id` và `tmdb_id` |
| `ratings` | `ratings` (`routers/ratings.py`) | `Rating` | Điểm đánh giá (`0.5–5.0`) và bình luận văn bản từ người dùng Web |
| `watchlist_items` | `ratings` (`routers/ratings.py`) | `WatchlistItem` | Danh sách phim muốn xem và ghi chú cá nhân |
| `dataset_versions` | `importer` (`services/importer.py`) | `DatasetVersion` | Phiên bản gói dữ liệu MovieLens kèm mã băm `SHA-256` |
| `dataset_ratings` | `importer` (`services/importer.py`) | `DatasetRating` | 100.836 đánh giá gốc của 610 người dùng MovieLens, định danh `ml:<source_user_id>` khi huấn luyện |
| `import_jobs` | `importer` (`services/importer.py`) | `ImportJob` | Tiến trình nhập và làm sạch dữ liệu bất đồng bộ |
| `model_versions` | `training` (`services/training.py`) | `ModelVersion` | Kho phiên bản mô hình AI (`ready`, `active`, `archived`) |
| `training_runs` | `training` (`services/training.py`) | `TrainingRun` | Nhật ký các job huấn luyện `SVD + Item-KNN + Popularity` |
| `evaluation_results` | `recommender` (`services/recommender.py`) | `EvaluationResult` | Chỉ số thực nghiệm định lượng (`RMSE`, `MAE`, `Precision@10`, `Recall@10`) |
| `recommendation_events` | `recommender` (`services/recommender.py`) | `RecommendationEvent` | Nhật ký Telemetry ghi nhận mọi lượt phục vụ gợi ý trực tuyến |

## Quy tắc Kiến trúc Dữ liệu

1. **Tách biệt tuyệt đối không gian định danh (`Namespace Isolation`):**
   - Người dùng trong bộ dữ liệu nghiên cứu MovieLens (`dataset_ratings.source_user_id`) và người dùng thực đăng ký trên Web (`users.id`) được lưu ở hai bảng độc lập.
   - Khi ghép dữ liệu để huấn luyện mô hình Lọc cộng tác (`services/training.py`), hệ thống gắn tiền tố `"ml:<source_user_id>"` và `"web:<user_id>"` để triệt tiêu hoàn toàn nguy cơ đụng độ khóa (`ID collision`) hoặc rò rỉ lịch sử đánh giá giữa hai nguồn.
2. **Toàn vẹn miền giá trị đánh giá (`Rating Domain Constraints`):**
   - Bảng `ratings` áp dụng ràng buộc mức CSDL: `score >= 0.5 AND score <= 5.0` và bước nhảy nửa sao `CAST(score * 2 AS INTEGER) = score * 2`, kèm khóa duy nhất `UNIQUE(user_id, movie_id)`.
3. **Đồng bộ thống kê và vòng đời mô hình:**
   - Khi người dùng thêm/sửa/xóa điểm trong `ratings`, `services/ratings.py` cập nhật tức thời `movies.rating_count`, `movies.rating_sum` và dấu thời gian `users.ratings_updated_at`.
   - Bộ điều phối `services/recommender.py` đối chiếu `users.ratings_updated_at` với `model_versions.trained_at` để tự động quyết định dùng vector nhân tố ẩn `SVD` hay chuyển sang chấm điểm trực tiếp từ hồ sơ qua ma trận tương đồng `Item-based KNN`.
