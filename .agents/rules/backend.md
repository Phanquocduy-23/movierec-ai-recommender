# MovieRec Backend & AI RecSys — Architecture Rules

Tài liệu này quy định các nguyên tắc bắt buộc khi phát triển hoặc mở rộng tầng Backend (`backend/`) và lõi Học máy (`recsys/`, `ml/`) của hệ thống **MovieRec**.

---

## 1. Phân tầng Kiến trúc (`Layered Architecture`)

- **`backend/app/routers/`**: Chỉ đảm nhận định tuyến HTTP, kiểm tra quyền truy cập (`get_current_user`, `require_admin`) và chuẩn hóa dữ liệu vào/ra qua `Pydantic Schemas` (`backend/app/schemas.py`).
- **`backend/app/services/`**: Chứa toàn bộ logic nghiệp vụ:
  - `recommender.py`: Điều phối gợi ý 3 pha (*Popularity WR* $\rightarrow$ *Item-based KNN* $\rightarrow$ *Biased SVD*), giải thích kết quả AI và ghi nhận nhật ký Telemetry (`recommendation_events`).
  - `training.py`: Huấn luyện bất đồng bộ trong luồng nền, kiểm định gói mô hình (`validate_bundle`), kích hoạt hoặc Rollback phiên bản mô hình.
  - `importer.py`: Kiểm tra chữ ký `SHA-256`, làm sạch dữ liệu MovieLens và nạp vào `dataset_ratings`.
- **`backend/app/models.py`**: Quản lý 14 bảng chuẩn hóa 3NF theo đúng đặc tả trong `backend/ENTITY_OWNERSHIP.md` và `backend/database/movierec_schema.dbml`.

---

## 2. Nguyên tắc Bất biến của Hệ thống Gợi ý AI

1. **Chống rò rỉ dữ liệu (`Zero Data Leakage`):**
   - Giao thức đánh giá offline trong `ml/train_evaluate.py` bắt buộc chia tập theo thứ tự thời gian của từng người dùng (`70% Train / 15% Validation / 15% Test`).
   - Siêu tham số chỉ được chọn trên tập `Validation` (`GridSearch`) và kiểm định ổn định bằng `3-Fold Cross-Validation`; tập `Test` chỉ được đo đúng một lần cuối cùng.
2. **Tách biệt Namespace Người dùng:**
   - Luôn định danh người dùng MovieLens là `"ml:<source_user_id>"` và người dùng Web là `"web:<user_id>"`.
3. **Đảm bảo Khả năng Phục vụ Liên tục (`Zero-Downtime Serving`):**
   - Trong lúc job huấn luyện mô hình mới đang chạy, phiên bản `active` hiện hành vẫn tiếp tục phục vụ người dùng bình thường.
   - Mọi lượt gọi `/api/recommendations` đều phải có nhánh dự phòng an toàn (`fallback=True` sang `Popularity WR` hoặc `Item-based KNN`) để không bao giờ trả về danh sách rỗng.
