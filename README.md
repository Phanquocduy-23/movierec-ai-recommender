# 🎬 MovieRec — AI-Powered Personalized Movie Recommendation System
### Xây dựng Website Gợi ý Phim Cá nhân hóa Ứng dụng Trí tuệ Nhân tạo (Lọc Cộng tác)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-18.3_(Vite)-61DAFB?logo=react&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-SQLAlchemy_2.0-4169E1?logo=postgresql&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/AI-Item--KNN_%7C_SVD-F7931E?logo=scikitlearn&logoColor=white)
![Tests](https://img.shields.io/badge/Pytest-18%2F18_Passed-10B981?logo=pytest&logoColor=white)

> **Đồ án Cơ sở 2 — Ngành Công nghệ Thông tin**  
> **Sinh viên thực hiện:** Phan Quốc Duy · **MSSV:** `235019` · **Lớp:** `DH23TIN05`  
> **GitHub:** [@Phanquocduy-23](https://github.com/Phanquocduy-23)

---

## 🌟 Điểm nổi bật của Dự án (Key Highlights)

1. **Hệ thống Gợi ý Đa nhánh (Multi-Branch Collaborative Filtering Engine):**
   - **Popularity Baseline (Weighted Rating kiểu IMDb):** $WR_i = \frac{v_i}{v_i+m}R_i + \frac{m}{v_i+m}C$ làm mốc đối sánh khách quan và xử lý người dùng chưa có lịch sử (Cold-start).
   - **Item-based Collaborative Filtering (KNN Adjusted Cosine):** Chuẩn hóa điểm lệch trung bình từng người dùng $\tilde{r}_{ui} = r_{ui} - \mu_u$, cho phép **cá nhân hóa tức thời** ngay khi người dùng mới chấm vài bộ phim mà không cần huấn luyện lại toàn bộ mô hình, đồng thời **giải thích lý do gợi ý** (*"Vì bạn thích: ..."*).
   - **Matrix Factorization (SVD):** Học các vector nhân tố ẩn $\hat{r}_{ui} = \mu + b_u + b_i + p_u^T q_i$ để nắm bắt sở thích tiềm ẩn sâu của người dùng.
2. **Kiến trúc Phục vụ Trực tuyến & Chống Rò rỉ Dữ liệu (Production-Grade Serving):**
   - Tách biệt hoàn toàn định danh người dùng nghiên cứu MovieLens (`ml:<id>`) và tài khoản thực trên web (`web:<id>`).
   - Quản lý vòng đời mô hình (**Model Registry**): Huấn luyện nền bất đồng bộ, kiểm tra đầu ra tự động (`validate_bundle`) trước khi kích hoạt, hỗ trợ **Rollback** về phiên bản trước nếu mô hình mới gặp sự cố, kèm bộ nhớ đệm LRU gắn với `(user_id, model_version, ratings_updated_at)`.
3. **Giao diện Web Điện ảnh & Trải nghiệm Streaming Thực tế (Full-Stack ReactJS + FastAPI):**
   - **Phòng thí nghiệm Đối sánh 3 Mô hình AI (`Side-by-Side 3-Model Lab`):** So sánh trực quan danh sách gợi ý của `SVD` vs. `Item-KNN` vs. `Popularity` trên cùng một hồ sơ người dùng, kèm xuất báo cáo CSV.
   - **Bảng xếp hạng Trọng số Bayes động (`/leaderboard`):** Tùy chỉnh trực tiếp siêu tham số ngưỡng $m \in \{10, 25, 50, 100, 200\}$, khám phá **Viên Ngọc Ẩn (`Hidden Gems`)**, **Bom Tấn Đông Khán Giả** và **Quán Quân 20 Thể Loại**.
   - **Phòng Chiếu Phim Trực Tuyến (`Cinema Watch Room`) & Đối chiếu AI 2 Bộ Phim (`Double Feature`):** Hỗ trợ chuyển đổi 3 Server phát, chế độ **Tắt đèn rạp phim (`Theater Mode`)**, tính độ tương đồng Item-KNN giữa 2 phim bất kỳ và gợi ý 6 bộ phim giao thoa.
   - **Cộng đồng & Tiện ích thông minh:** Bình luận kèm **Cảnh báo làm mờ Spoiler**, bảng vinh danh **Fan cứng bộ phim**, **Trợ lý nổi chọn phim theo ý bạn**, **Sao lưu/Khôi phục dữ liệu cá nhân (`.JSON`)**, chuyển đổi giao diện **Sáng/Tối (`Light/Dark Mode`)**, và cổng Quản trị 7 phân hệ kèm **Nhật ký Telemetry AI thời gian thực** & **Kiểm duyệt bình luận**.

---

## 📋 Bảng Đối Chiếu Sản Phẩm Đầu Ra Theo Sổ Theo Dõi (`G1.1` → `G3.3`)

| Mã CV | Giai đoạn / Tuần | Nội dung công việc chi tiết (Checklist) | Sản phẩm đầu ra (Deliverable) trên GitHub |
| :---: | :---: | :--- | :--- |
| **`G1.1`** | GĐ 1 · Tuần 1 | Xác định bài toán ML, biến mục tiêu, chỉ số đánh giá và lập đề cương | [docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx](docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx)<br>[docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md](docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md) |
| **`G1.2`** | GĐ 1 · Tuần 1 | Nghiên cứu lý thuyết thuật toán (Collaborative Filtering, KNN, SVD...) | [docs/SYSTEM_DESIGN_UML_AND_DB.md](docs/SYSTEM_DESIGN_UML_AND_DB.md)<br>[docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) |
| **`G1.3`** | GĐ 1 · Tuần 1 | Khảo sát nguồn dữ liệu, dựng môi trường Python/Jupyter và kho mã nguồn Git | [backend/requirements.txt](backend/requirements.txt) · [ml/download_data.py](ml/download_data.py) · [notebooks/](notebooks/) |
| **`G2.1`** | GĐ 2 · Tuần 2 | Thu thập dữ liệu MovieLens và phân tích khám phá dữ liệu (EDA) | [notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb](notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb)<br>[data/raw/ml-latest-small/](data/raw/ml-latest-small/) · [data/processed/figures/](data/processed/figures/) |
| **`G2.2`** | GĐ 2 · Tuần 2 | Làm sạch dữ liệu, xử lý missing/outlier, chuẩn hóa & chia tập 70/15/15 | [ml/prepare_data.py](ml/prepare_data.py) · [data/processed/train.csv](data/processed/train.csv) · [val.csv](data/processed/val.csv) · [test.csv](data/processed/test.csv) |
| **`G2.3`** | GĐ 2 · Tuần 3 | Trích xuất đặc trưng (Feature Engineering/Embedding) & xây dựng mô hình Baseline | [ml/extract_features_and_baseline.py](ml/extract_features_and_baseline.py) · [data/processed/movie_features.csv](data/processed/movie_features.csv)<br>[data/processed/user_features.csv](data/processed/user_features.csv) · [data/processed/svd_embeddings.npz](data/processed/svd_embeddings.npz)<br>[artifacts/baseline/baseline_report.md](artifacts/baseline/baseline_report.md) · [baseline_grid_results.csv](artifacts/baseline/baseline_grid_results.csv) |
| **`G3.1`** | GĐ 3 · Tuần 4 | Huấn luyện mô hình chính (`SVD`) và so sánh với 3 thuật toán đối chứng (`Popularity`, `User-KNN`, `Item-KNN`) | [notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb](notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb)<br>[artifacts/models/svd_best_model.pkl](artifacts/models/svd_best_model.pkl) · [item_knn_best_model.pkl](artifacts/models/item_knn_best_model.pkl)<br>[user_knn_best_model.pkl](artifacts/models/user_knn_best_model.pkl) · [popular_best_model.pkl](artifacts/models/popular_best_model.pkl) |
| **`G3.2`** | GĐ 3 · Tuần 5 | Tinh chỉnh siêu tham số (`GridSearch`), chống Overfitting (`3-Fold Cross-Validation`) | [artifacts/experiments/20261109-224136/before_after_optimization.md](artifacts/experiments/20261109-224136/before_after_optimization.md)<br>[before_after_optimization.csv](artifacts/experiments/20261109-224136/before_after_optimization.csv) · [cv_results.csv](artifacts/experiments/20261109-224136/cv_results.csv) · [val_results.csv](artifacts/experiments/20261109-224136/val_results.csv) |
| **`G3.3`** | GĐ 3 · Tuần 6 | Xây dựng Web/App Demo trực quan hóa kết quả dự báo/gợi ý (FastAPI + React) | [backend/app/](backend/app/) · [frontend/src/](frontend/src/) · [run_web.bat](run_web.bat) |

---

## 📊 Kết quả Thực nghiệm trên MovieLens (`ml-latest-small`)

- **Quy mô dữ liệu:** `100.836` đánh giá · `610` người dùng · `9.742` bộ phim (Độ thưa ma trận: `98.30%`).
- **Giao thức chia tập:** Chia theo thứ tự thời gian của từng người dùng (**70% Train** = `70.580` / **15% Validation** = `15.145` / **15% Test** = `15.111`, kiểm tra chồng lấn = `0`).

### 1. Bảng Đối Sánh Mô Hình Chính (`Biased SVD`) Với 3 Thuật Toán Đối Chứng (`G3.1`)
| Phương pháp | Vai trò | Tham số tối ưu (`GridSearch`) | RMSE ↓ | MAE ↓ | 3-Fold CV RMSE | File Model |
|---|---|---|---:|---:|---:|---|
| **Popularity WR** | Đối chứng 1 (Baseline) | `m = 5` | 0.9743 | 0.7545 | `0.9726 ± 0.0005` | `artifacts/models/popular_best_model.pkl` |
| **User-based KNN** | Đối chứng 2 (User-CF) | `k = 40, shrink = 2.0` | 0.9200 | 0.7090 | `0.9163 ± 0.0017` | `artifacts/models/user_knn_best_model.pkl` |
| **Item-based KNN** | Đối chứng 3 (Item-CF) | `k = 60, shrink = 2.0` | 0.9120 | 0.6969 | `0.9036 ± 0.0029` | `artifacts/models/item_knn_best_model.pkl` |
| **Biased SVD** | **Mô hình chính (Main)** | `factors = 15, epochs = 20, reg = 0.02` | **0.8721** | **0.6710** | **`0.8787 ± 0.0014`** | `artifacts/models/svd_best_model.pkl` |

### 2. Bảng So Sánh Kết Quả Trước & Sau Tối Ưu Siêu Tham Số & Chống Overfitting (`G3.2`)
| Mô hình | Cấu hình Trước tối ưu | Cấu hình Sau tối ưu | RMSE Trước | RMSE Sau ↓ | Cải thiện RMSE | Độ lệch Overfit Trước | Độ lệch Overfit Sau ↓ |
|---|---|---|---:|---:|---:|---:|---:|
| **Popularity WR** | `m = 100` | `m = 5` | 1.0220 | **0.9743** | `+4.66%` | 0.0401 | 0.0712 |
| **User-based KNN** | `k = 10, shrink = 0.0` | `k = 40, shrink = 2.0` | 0.9666 | **0.9200** | `+4.81%` | 0.1063 | **0.0734** |
| **Item-based KNN** | `k = 10, shrink = 0.0` | `k = 60, shrink = 2.0` | 0.9710 | **0.9120** | `+6.07%` | 0.2871 | **0.2856** |
| **Biased SVD** | `f = 80, ep = 10, reg = 0.0` | `f = 15, ep = 20, reg = 0.02` | 0.8741 | **0.8721** | `+0.23%` | 0.3992 | **0.1729** *(giảm 56.7% Overfit)* |

### Trực quan hóa Dữ liệu (EDA) & Kết quả Thực nghiệm
| Phân bố điểm đánh giá | Phân phối đuôi dài (Long-tail) |
|---|---|
| ![Rating Distribution](data/processed/figures/rating_distribution.png) | ![Long Tail](data/processed/figures/long_tail.png) |

| So sánh RMSE & MAE trên tập Test (`G3.1`) | Đối sánh Trước vs. Sau Tối ưu & Chống Overfitting (`G3.2`) |
|---|---|
| ![Rating Metrics](artifacts/experiments/20261109-224136/figures/rating_metrics.png) | ![Before After Optimization](artifacts/experiments/20261109-224136/figures/before_after_optimization.png) |

---

## 🏗️ Cấu trúc Thư mục Dự án

```text
movie-recommender/
├── backend/                  # FastAPI REST API + SQLAlchemy 2.0 + Alembic Migration
│   ├── alembic/              # Quản lý phiên bản schema CSDL (14 bảng)
│   ├── app/
│   │   ├── routers/          # REST API: auth, movies, ratings, recommendations, admin
│   │   ├── services/         # Nghiệp vụ: recommender (3 nhánh), training, importer (SHA-256)
│   │   ├── scripts/seed.py   # Khởi tạo dữ liệu mẫu, tài khoản demo & huấn luyện mô hình
│   │   ├── models.py         # 14 bảng CSDL chia theo 6 nhóm nghiệp vụ
│   │   ├── schemas.py        # Pydantic v2 validation schemas
│   │   └── security.py       # JWT & Bcrypt
│   └── tests/                # Bộ kiểm thử tự động pytest (18/18 passed)
├── frontend/                 # Giao diện người dùng & trang quản trị ReactJS (Vite)
│   └── src/
│       ├── components/       # MovieCard, StarInput (0.5–5.0), TrailerModal, BarChart, Guards
│       └── pages/            # Home, Movies, Leaderboard, MovieDetail, Recommendations, Profile, Admin/*
├── recsys/                   # Thư viện lõi AI dùng chung cho thực nghiệm offline và phục vụ web
│   ├── algorithms.py         # PopularityRecommender, ItemKNNRecommender, SVDRecommender
│   ├── data.py               # Làm sạch dữ liệu, SHA-256, chia tập theo thời gian từng người
│   └── metrics.py            # RMSE, MAE, Precision@10, Recall@10, Catalog Coverage
├── ml/                       # Pipeline thực nghiệm AI độc lập (tái lập được)
│   ├── config.json           # Lưới siêu tham số (Grid Search) và tiêu chí chọn mô hình
│   ├── download_data.py      # Tải MovieLens ml-latest-small & tạo manifest SHA-256
│   ├── prepare_data.py       # Làm sạch, thống kê EDA, vẽ biểu đồ, xuất train/val/test
│   └── train_evaluate.py     # Huấn luyện, chọn tham số trên Val, đo Test 1 lần, vẽ biểu đồ
├── docs/                     # Hồ sơ thiết kế UML, CSDL (CDM/LDM/PDM), kịch bản Demo & Hỏi đáp
└── scripts/                  # Script thiết lập tự động, cập nhật poster & backup/restore PostgreSQL
```

---

## 🚀 Hướng dẫn Cài đặt & Khởi chạy Nhanh (Quick Start)

### Cách 1: Chạy tự động trên Windows
```powershell
# 1. Cài đặt thư viện Python & tự động tải dữ liệu MovieLens, chạy thực nghiệm, khởi tạo CSDL
pip install -r backend/requirements.txt
python scripts/setup_and_seed.py
python scripts/update_posters.py

# 2. Cài đặt gói giao diện ReactJS
cd frontend
npm install
cd ..

# 3. Nhấp đúp vào file run_web.bat (hoặc chạy từ terminal) để bật Backend + Frontend
.\run_web.bat
```

### Cách 2: Chạy từng thành phần qua Terminal
- **Terminal 1 (Backend FastAPI — Cổng 8000):**
  ```powershell
  cd backend
  uvicorn app.main:app --reload --port 8000
  ```
- **Terminal 2 (Frontend ReactJS — Cổng 5173):**
  ```powershell
  cd frontend
  npm run dev -- --port 5173
  ```
- Truy cập giao diện Web tại **http://localhost:5173** và tài liệu API Swagger tại **http://localhost:8000/docs**.

---

## 🔑 Tài khoản Demo Dựng sẵn

| Vai trò | Tên đăng nhập / Email | Mật khẩu | Kịch bản Minh họa |
|---|---|---|---|
| **Quản trị viên** | `admin` / `admin@movierec.local` | `Admin@123` | Thống kê hệ thống, xuất báo cáo CSV, quản lý phim/người dùng (Form Chính–Chi tiết), chạy job huấn luyện & Rollback mô hình |
| **Người dùng Gu A** | `demo_action` | `Demo@123` | Đã chấm điểm cao phim *Action / Sci-Fi* $\rightarrow$ Nhận gợi ý từ mô hình **SVD** |
| **Người dùng Gu B** | `demo_romance` | `Demo@123` | Đã chấm điểm cao phim *Romance / Drama* $\rightarrow$ Danh sách Top-10 khác biệt hoàn toàn với Gu A |
| **Người dùng mới** | `demo_new` | `Demo@123` | Chưa có đánh giá $\rightarrow$ Minh họa **Cold-start Fallback** sang Phổ biến, và tự động chuyển sang **Item-based KNN** ngay khi chấm điểm |

---

## 🧪 Kiểm thử Tự động & Hồ sơ Thiết kế

```powershell
cd backend
pytest -v
```
- **Tài liệu Phân tích Thiết kế Hệ thống & CSDL (UML, ERD, 1NF–3NF):** [docs/SYSTEM_DESIGN_UML_AND_DB.md](docs/SYSTEM_DESIGN_UML_AND_DB.md)
- **Kịch bản Demo Bảo vệ & Bộ Câu hỏi Phản biện:** [docs/DEMO_AND_DEFENSE_QA.md](docs/DEMO_AND_DEFENSE_QA.md)
- **Nhật ký Tiến độ Đồ án:** [PROGRESS.md](PROGRESS.md)
