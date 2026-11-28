# MovieRec Authentication, Role Authorization & AI Namespace Setup

Tài liệu này mô tả cơ chế xác thực JWT, mã hóa mật khẩu Bcrypt, kiểm soát truy cập theo vai trò (`RBAC`) và cơ chế liên kết tài khoản Web với bộ máy gợi ý AI trong **MovieRec**.

---

## 1. Kiến trúc Xác thực & Phân quyền (`JWT + Bcrypt`)

- **Mã hóa mật khẩu:** Sử dụng thuật toán băm `Bcrypt` (`passlib` / `bcrypt`) trong `backend/app/security.py`. Không bao giờ lưu mật khẩu dạng văn bản thuần.
- **Cấp phát Access Token (`JWT`):**
  - Khi đăng nhập thành công tại `POST /api/auth/login`, hệ thống phát hành chuỗi JWT ký bằng thuật toán `HS256` với khóa bí mật `JWT_SECRET`.
  - Payload chứa: `sub` (mã `user.id`), `role` (`user` hoặc `admin`), và `exp` (thời hạn hiệu lực).
- **Bảo vệ Endpoint theo vai trò (`Role Guards`):**
  - `get_current_user`: Yêu cầu Bearer Token hợp lệ cho các thao tác cá nhân (`/api/ratings`, `/api/watchlist`, `/api/profile`).
  - `require_admin`: Kiểm tra `user.role_name == "admin"` cho toàn bộ phân hệ quản trị (`/api/admin/*`).

---

## 2. Cơ chế Chuyển Pha Gợi Ý Theo Trạng Thái Tài Khoản (`3-Stage Adaptive Routing`)

Hệ thống kết hợp trạng thái xác thực và độ dày lịch sử đánh giá của tài khoản (`users.id` & `users.ratings_updated_at`) để điều phối thuật toán tối ưu:

```text
[Khách hoặc User = 0 điểm] ──> Nhánh 1: Popularity Weighted Rating (Cold-start Baseline)
[User mới chấm 1..4 phim]  ──> Nhánh 2: Item-based KNN (Adjusted Cosine, chấm tức thời từ hồ sơ)
[User đã chấm >= 5 phim]   ──> Nhánh 3: Biased SVD (Matrix Factorization) hoặc Item-KNN nếu vừa cập nhật điểm mới
```

---

## 3. Tài khoản Khởi tạo Sẵn Phục vụ Kiểm thử & Demo Bảo vệ

Khi chạy `python scripts/setup_and_seed.py`, hệ thống tự động khởi tạo 4 tài khoản mẫu đại diện cho đủ 4 kịch bản kiểm thử:

| Tài khoản (`username`) | Email | Mật khẩu | Vai trò | Kịch bản kiểm thử |
| :--- | :--- | :--- | :---: | :--- |
| `admin` | `admin@movierec.local` | `Admin@123` | `admin` | Quản trị hệ thống, nhập dữ liệu MovieLens, huấn luyện & Rollback mô hình |
| `demo_action` | `action@movierec.local` | `Demo@123` | `user` | Đã chấm 20 phim Action/Sci-Fi $\rightarrow$ Minh họa gợi ý cá nhân hóa bằng **Biased SVD** |
| `demo_romance` | `romance@movierec.local` | `Demo@123` | `user` | Đã chấm 18 phim Romance/Drama $\rightarrow$ Đối chứng danh sách gợi ý SVD theo gu khác biệt |
| `demo_new` | `new@movierec.local` | `Demo@123` | `user` | Tài khoản mới `0` lượt chấm $\rightarrow$ Minh họa **Cold-start Fallback** sang Popularity WR |
