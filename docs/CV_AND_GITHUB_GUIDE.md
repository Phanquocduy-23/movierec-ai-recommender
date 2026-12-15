# Hướng dẫn Đưa Dự án lên GitHub & Mẫu Mô tả Dự án trong CV (Resume)

**Sinh viên:** Phan Quốc Duy — **GitHub:** `https://github.com/Phanquocduy-23`

---

## 1. Mẫu ghi Dự án vào CV (Copy dùng ngay cho CV Thực tập / Fresher)

### 🇻🇳 Bản Tiếng Việt (Dùng cho CV Tiếng Việt)
> **MovieRec — Website Gợi ý Phim Cá nhân hóa Ứng dụng AI (Lọc Cộng tác)**
> *Vai trò: Full-Stack & AI Developer (Đồ án cá nhân) | Công nghệ: Python, FastAPI, ReactJS, PostgreSQL, SQLAlchemy, Scikit-learn, SVD/KNN*
> - So sánh trọng số Bayes, User-KNN, Item-KNN và Biased SVD trên 100.836 đánh giá của MovieLens. SVD đạt RMSE 0,8721 và MAE 0,6710 trên 13.875 cặp hợp lệ. User-KNN đạt Precision@10 5,52%.
> - **Thiết kế kiến trúc phục vụ trực tuyến xử lý Cold-start:** Tự động điều phối giữa 3 nhánh (*Popularity* cho người dùng mới chưa chấm điểm $\rightarrow$ *Item-based KNN* chấm điểm tức thời kèm lời giải thích cho hồ sơ vừa cập nhật $\rightarrow$ *SVD* cho người dùng đã học vector ẩn), kết hợp bộ nhớ đệm LRU và tách biệt namespace (`ml:<id>` / `web:<id>`).
> - **Phát triển Full-Stack Web & Cổng Quản trị:** Thiết kế CSDL chuẩn hóa 3NF gồm **15 bảng** (Alembic Migration), xác thực **JWT/Bcrypt** phân quyền Role-based (`user`/`admin`), tích hợp **Model Registry** hỗ trợ huấn luyện nền bất đồng bộ, kiểm tra mô hình tự động và **Rollback** phiên bản an toàn; vượt qua **15/15** kịch bản kiểm thử tự động với `pytest`.

---

### 🌐 Bản Tiếng Anh (Dùng cho CV Tiếng Anh / Công ty Quốc tế)
> **MovieRec — AI-Powered Personalized Movie Recommendation Platform**
> *Role: Full-Stack & ML Engineer (Solo Project) | Tech Stack: Python, FastAPI, React 18, PostgreSQL, SQLAlchemy 2.0, Scikit-learn, SVD, Pytest*
> - Compared weighted popularity, User-KNN, Item-KNN and biased SVD on 100,836 MovieLens ratings. SVD achieved 0.8721 RMSE and 0.6710 MAE on 13,875 eligible test pairs. User-KNN achieved 5.52% Precision@10.
> - **Solved Real-Time Cold-Start & Explainable Serving:** Designed a hybrid online serving router that dynamically switches between *SVD* latent factors, real-time *Item-based KNN* profile scoring with *"Because you liked..."* explanations for newly rated items, and *Popularity* fallback, backed by version-aware LRU caching.
> - **Built Production-Grade Full-Stack Web & MLOps Admin Portal:** Architected a **15-table** 3NF schema with Alembic migrations, JWT/Bcrypt RBAC security, asynchronous background model training with pre-activation validation and 1-click **Model Rollback**, and an interactive React cinema UI; verified by **15/15** automated unit and API integration tests (`pytest`).

---

## 2. Trước khi cập nhật GitHub

Xem danh sách tệp thay đổi, chạy bộ kiểm thử trong README và đối chiếu kết quả với Chương 5. Chỉ đưa vào commit các tệp thuộc sản phẩm. Giữ cấu hình máy, ghi chú cá nhân và lịch sử trao đổi bên ngoài repo.
