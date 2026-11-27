# Hồ Sơ Đóng Gói Toàn Bộ Đồ Án Cơ Sở 2 — Phan Quốc Duy (`235019`)

> **Mục đích tài liệu:** Đóng gói toàn bộ lịch sử triển khai, danh mục các công việc **đã hoàn thành**, các công việc **chưa hoàn thành (theo lịch nộp từng tuần của GVHD)**, mẫu email nộp bài, đường dẫn file và lệnh khởi chạy hệ thống để sử dụng xuyên suốt đến ngày bảo vệ đồ án.

---

## 1. Thông Tin Định Danh & Liên Kết Quan Trọng

| Trường thông tin | Nội dung chi tiết |
| :--- | :--- |
| **Họ và tên sinh viên** | **Phan Quốc Duy** |
| **Mã số sinh viên (MSSV)** | `235019` (STT `08` trong sổ theo dõi lớp) |
| **Lớp / Khoa / Trường** | `DH23TIN05` — Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ |
| **Học phần** | Đồ án cơ sở 2 (`DACS2`) |
| **Tên đề tài chính thức** | *Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng* |
| **Giảng viên hướng dẫn (GVHD)** | **ThS. Võ Văn Phúc** |
| **Email nhận báo cáo tuần** | `plpsoft.reporter@gmail.com` |
| **Thư mục dự án trên máy** | `C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender` |
| **GitHub Repository (Public)** | https://github.com/Phanquocduy-23/movierec-ai-recommender |
| **Google Sheets Theo dõi Tiến độ** | https://docs.google.com/spreadsheets/d/1Dq44wpuFwyXXRGK6eJ9mDFVsklZzuS91/edit?gid=753943039#gid=753943039 *(Tab cá nhân: `08_235019_Duy`)* |

---

## 2. Tổng Hợp Các Công Việc ĐÃ HOÀN THÀNH (`Completed Tasks`)

Về mặt **mã nguồn, dữ liệu, mô hình AI, giao diện web và tài liệu học thuật**, toàn bộ **6/6 giai đoạn** của đồ án đã được xây dựng, kiểm thử và đẩy lên GitHub.

### 2.1. Giai đoạn 1 — Khởi động & Định hình Đề tài (`G1.1 → G1.3` — Đã hoàn thành & Đã nộp Tuần 1)
- [x] **`G1.1` — Tìm hiểu bài toán & khảo sát tài liệu liên quan:** Tổng hợp cơ sở lý thuyết về Hệ gợi ý (*Recommender Systems*), Lọc cộng tác dựa trên láng giềng (*Item-based KNN*), Phân rã ma trận (*SVD*) và chiến lược xử lý *Cold-start* (*IMDB Weighted Rating*).
- [x] **`G1.2` — Xác định phạm vi, mục tiêu & bộ dữ liệu:** Chốt bộ dữ liệu chuẩn **MovieLens (`ml-latest-small`)** của GroupLens Research (`9.742` bộ phim, `100.836` đánh giá, `610` người dùng).
- [x] **`G1.3` — Thiết lập môi trường & khởi tạo GitHub Repository:** Khởi tạo cấu trúc dự án chuẩn (`data/`, `ml/`, `backend/`, `frontend/`, `notebooks/`, `docs/`, `scripts/`) và đẩy lên GitHub.
- [x] **Đã nộp Báo cáo Tuần 1 qua Gmail (ngày 16/11):** File `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1.docx` và cập nhật `100%` Giai đoạn 1 trên Google Sheets.

### 2.2. Giai đoạn 2 — Thu thập, Tiền xử lý & Khám phá Dữ liệu (`G2.1 → G2.3` — Đã hoàn thành 100% trong Code)
- [x] **`G2.1` — Thu thập & lưu trữ dữ liệu thô (`ml/download_data.py`):**
  - Tải tự động bộ dữ liệu `ml-latest-small`, kiểm tra mã băm SHA-256 chống trùng lặp.
  - Đã đẩy trọn bộ 4 file CSV gốc (`movies.csv`, `ratings.csv`, `links.csv`, `tags.csv`) trong `data/raw/ml-latest-small/` lên GitHub.
- [x] **`G2.2` — Làm sạch, chuẩn hóa & chia tập dữ liệu (`ml/prepare_data.py`):**
  - Kiểm tra giá trị khuyết (`0` dòng lỗi), lọc điểm ngoài thang `[0.5, 5.0]`, khử trùng lặp `(userId, movieId)` giữ bản ghi mới nhất theo `timestamp`.
  - Tách năm phát hành `(YYYY)` khỏi tên phim và chuẩn hóa `19` thể loại.
  - Chia tập theo thời gian từng người dùng (**Per-user Temporal Split 70/15/15**):
    - `data/processed/train.csv`: **`70.382`** dòng (`70%`)
    - `data/processed/val.csv`: **`15.051`** dòng (`15%`)
    - `data/processed/test.csv`: **`15.403`** dòng (`15%`)
    - `data/processed/cleaning_report.json`: Báo cáo thống kê làm sạch tự động.
  - Đã đánh dấu `Hoàn thành` cho `G2.1` và `G2.2` trên tab `08_235019_Duy` của Google Sheets (Tiến độ GĐ 2 đạt `67%`, Tổng tiến độ `33%`).
- [x] **`G2.3` — Phân tích khám phá dữ liệu (EDA) & Notebook trực quan hóa:**
  - Hoàn thành Jupyter Notebook `notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb` và sinh bộ biểu đồ phân bố điểm số, tần suất thể loại, độ thưa ma trận (`98.30% sparsity`) và phân phối đuôi dài (*Long-tail distribution*).

### 2.3. Giai đoạn 3 — Huấn luyện & Đánh giá Mô hình Học máy (`G3.1 → G3.3` — Đã hoàn thành 100% trong Code)
- [x] **`G3.1` — Mô hình Baseline (`Popularity / IMDB Weighted Rating`):**
  - Công thức: $WR = \frac{v}{v+m}R + \frac{m}{v+m}C$ với $m = 10$, trung bình toàn cục $C = 3.5028$. Dùng làm chuẩn so sánh và giải quyết bài toán *Cold-start* cho tài khoản mới (`0` đánh giá).
- [x] **`G3.2` — Hai mô hình Lọc cộng tác chính (`Item-based KNN` & `SVD`):**
  - **Item-based KNN (Adjusted Cosine Similarity):** Trừ trung bình người dùng $\bar{r}_u$ trước khi tính độ tương đồng giữa các phim ($k = 40$, $\text{shrinkage} = 0$). Phục vụ người dùng ấm (`1–4` đánh giá) và tìm phim tương tự.
  - **Biased SVD (Matrix Factorization — SGD):** $\hat{r}_{u,i} = \mu + b_u + b_i + p_u^T q_i$ ($f = 50$ nhân tố ẩn, $25$ epochs, $\text{lr} = 0.01$, $\text{reg} = 0.05$). Phục vụ cá nhân hóa sâu khi người dùng có `≥ 5` đánh giá.
- [x] **`G3.3` — Thực nghiệm & Đo kiểm 5 chỉ số trên tập Test độc lập (`ml/train_evaluate.py` & `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb`):**

| Mô hình | Tham số tối ưu (chọn trên Val) | RMSE ↓ | MAE ↓ | Precision@10 ↑ | Recall@10 ↑ | Coverage ↑ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Popularity (Baseline)** | `m = 10` | `0.9772` | `0.7611` | `0.1006` | `0.0789` | `1.37%` |
| **Item-based KNN** | `k = 40, shrink = 0.0` | `0.9163` | `0.6990` | `0.0598` | `0.0493` | **`22.90%`** |
| **SVD (Matrix Factorization)** | `f = 50, ep = 25, lr = 0.01, reg = 0.05` | **`0.8806`** | **`0.6755`** | **`0.1456`** | **`0.1257`** | `8.74%` |

### 2.4. Giai đoạn 4 & 5 — Xây dựng Website Full-Stack, Tinh chỉnh Giao diện `unslop` & Kiểm thử (`G4.1 → G5.2` — Đã hoàn thành 100% trong Code)
- [x] **Backend RESTful API (`backend/app/`):**
  - FastAPI + SQLAlchemy + SQLite (`11` bảng chuẩn hóa 3NF), JWT Auth, phân quyền `user` / `admin`.
  - Tách biệt không gian định danh người dùng MovieLens (`ml:<id>`) và người dùng đăng ký trên Web (`web:<id>`).
  - Cơ chế huấn luyện lại mô hình chạy nền (`BackgroundTasks`), kiểm định tính hợp lệ trước khi kích hoạt và cho phép **Rollback** về phiên bản mô hình cũ.
- [x] **Kiểm thử tự động (`backend/tests/test_api.py`):** Đạt **`18/18` test cases (`100% passed`)** bao phủ toàn bộ luồng Đăng ký, Đăng nhập, Chuyển pha Cold-start → Item-KNN → SVD, Giải thích AI, So sánh phim, Bảng xếp hạng và Quản trị viên.
- [x] **Frontend React + Vite (`frontend/src/`) & Tái thiết kế 9 bước bằng skill `unslop`:**
  - Cài đặt skill `heydamir/unslop` vào Antigravity (`C:\Users\phanq\.gemini\config\skills\unslop\SKILL.md`).
  - Thực hiện đủ **9 lượt tinh chỉnh (`9 Ordered Passes`)** trên toàn bộ `13` file giao diện theo định hướng **Screening Room & Film Archive**:
    - Bảng màu **Warm Graphite** (`#141413`) + nút chính **Off-White** (`#efe9de`) + 1 màu nhấn **Projector Amber** (`#e5a00d`) + chế độ sáng **Warm Paper** (`#f7f4ee`).
    - Xóa toàn bộ gradient tím phát sáng và hơn 45 emoji trang trí; thay bằng component `<Icon />` vector SVG nét mảnh `16px`.
    - Bổ sung thẻ định danh lưu trữ monospace **`<ArchivalTag />`** (`SVD · 4.42`, `KNN · 4.18`, `WR · 3.95`) và font số học `JetBrains Mono` (`tabular-nums`).

### 2.5. Giai đoạn 6 — Báo cáo Học thuật & Slide Bảo vệ (`G6.1 → G6.2` — Đã soạn sẵn 100% trong `docs/`)
- [x] **Báo cáo tiến độ Tuần 2 (`docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx`):** Ngắn gọn 1 trang, đồng bộ 100% bố cục với mẫu Báo cáo Tuần 1 của bạn.
- [x] **Báo cáo tổng kết Đồ án 6 Chương (`docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx`):** Đầy đủ 6 chương theo chuẩn quy định của Thầy Võ Văn Phúc, nhúng sẵn **11 sơ đồ kiến trúc, Use Case, Activity Cold-start, Sequence, ERD và biểu đồ thực nghiệm**.
- [x] **Slide thuyết trình bảo vệ 12 trang (`docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf`):** Tóm tắt trực quan toàn bộ đề tài phục vụ chiếu hội đồng.
- [x] **Đặc tả 10 tiêu chí đề tài (`docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md`).**

---

## 3. Những Công Việc CHƯA HOÀN THÀNH / CẦN LÀM THEO LỊCH TUẦN (`Pending Weekly Milestones`)

> **Lưu ý quan trọng:** Toàn bộ code và file báo cáo đã được làm xong trước hạn, nhưng **quy định của GVHD là nộp báo cáo qua Email và đánh dấu Google Sheets theo đúng từng tuần** (không đánh dấu `Hoàn thành` trên Google Sheets cho các tuần chưa tới hạn). Dưới đây là checklist các bước thủ tục bạn cần thực hiện từ **Tuần 2 đến Tuần 7**:

### 3.1. Việc cần làm ngay trong Tuần 2 (Hạn chót: `29/11`)
- [ ] **Gửi Email nộp Báo cáo Tiến độ Tuần 2 cho Thầy Võ Văn Phúc** *(trên Google Sheets `08_235019_Duy` mình đã cập nhật sẵn `G2.1` và `G2.2` thành `Hoàn thành` cho bạn rồi)*.
  - **Người nhận (`To`):** `plpsoft.reporter@gmail.com`
  - **Tiêu đề Email (`Subject`):**
    ```text
    DH23TIN05_PhanQuocDuy_235019_DoAn2_BaoCaoTuan2
    ```
  - **File đính kèm (`Attachment`):**
    `C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender\docs\DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx`
  - **Nội dung Email mẫu (đồng bộ với Email Tuần 1 của bạn):**
    ```text
    Kính gửi Thầy Võ Văn Phúc,

    Em là Phan Quốc Duy, mã số sinh viên 235019, lớp DH23TIN05. Em thực hiện đề tài "Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng".

    Em xin gửi Thầy báo cáo tiến độ tuần 2. Trong tuần này, em đã thu thập bộ dữ liệu MovieLens (ml-latest-small), xây dựng pipeline làm sạch dữ liệu, chuẩn hóa cấu trúc và phân chia tập dữ liệu Train/Validation/Test (70%/15%/15%) theo thời gian từng người dùng.

    Link GitHub kho mã nguồn và dữ liệu của em: https://github.com/Phanquocduy-23/movierec-ai-recommender

    Kính mong Thầy xem xét và góp ý để em tiếp tục triển khai các giai đoạn tiếp theo của đồ án.

    Em xin cảm ơn Thầy.

    Trân trọng,
    Phan Quốc Duy
    ```

### 3.2. Lộ trình Cập nhật Google Sheets & Gửi Email từ Tuần 3 đến Tuần 7

| Tuần | Hạn nộp | Mã công việc trên Sheet `08_235019_Duy` cần đổi sang `Hoàn thành` | Sản phẩm minh chứng đã có sẵn trong Repo để đính kèm / dẫn link |
| :---: | :---: | :--- | :--- |
| **Tuần 3** | `06/12` | - **`G2.3`**: Kiểm tra chất lượng dữ liệu & Thống kê mô tả (EDA)<br>- **`G3.1`**: Xây dựng mô hình Baseline (Popularity Weighted Rating) | - `notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb`<br>- `data/processed/cleaning_report.json`<br>- `ml/train_evaluate.py` (nhánh `PopularityModel`) |
| **Tuần 4** | `13/12` | - **`G3.2`**: Phát triển mô hình chính (`Item-based KNN` & `SVD`)<br>- **`G3.3`**: Thực nghiệm, tinh chỉnh siêu tham số & đánh giá mô hình | - `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb`<br>- `artifacts/experiments/latest/summary.json` & các biểu đồ so sánh `RMSE`, `MAE`, `Precision@10`, `Recall@10` |
| **Tuần 5** | `20/12` | - **`G4.1`**: Phát triển Backend & Cơ sở dữ liệu (`FastAPI + SQLite`)<br>- **`G4.2`**: Phát triển Giao diện người dùng (`React + Vite`) | - `backend/app/` (`models.py`, `main.py`, `auth.py`)<br>- `frontend/src/` (Giao diện `MovieRec` đã tinh chỉnh bằng `unslop`) |
| **Tuần 6** | `27/12` | - **`G4.3`**: Tích hợp mô hình AI vào ứng dụng (`recommender.py`)<br>- **`G5.1`**: Kiểm thử chức năng & hiệu năng (`18/18 pytest`)<br>- **`G5.2`**: Đánh giá tổng thể & phân tích lỗi | - `backend/app/recommender.py`<br>- `backend/tests/test_api.py` (`18 passed`)<br>- Báo cáo phân tích ưu/nhược điểm SVD vs Item-KNN vs Popularity |
| **Tuần 7** | `03/01` | - **`G6.1`**: Viết báo cáo đồ án tổng kết<br>- **`G6.2`**: Chuẩn bị slide thuyết trình & demo bảo vệ | - `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx` (6 chương)<br>- `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf` (12 slide) |

---

## 4. Sổ Tay Khởi Chạy Nhanh & Tài Khoản Demo Bảo Vệ (`Quick-Start Cheat Sheet`)

### 4.1. Các lệnh khởi chạy hệ thống trên máy

- **1. Khởi động Backend API (`http://127.0.0.1:8000`):**
  ```powershell
  cd C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender\backend
  python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
  ```
- **2. Khởi động Frontend Web (`http://127.0.0.1:5173`):**
  ```powershell
  cd C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender\frontend
  npm run dev -- --host 127.0.0.1 --port 5173
  ```
- **3. Chạy bộ kiểm thử tự động `pytest` (`18/18 passed`):**
  ```powershell
  cd C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender\backend
  python -m pytest -v
  ```
- **4. Chạy lại Pipeline Tiền xử lý & Thực nghiệm Học máy (nếu cần minh họa trực tiếp):**
  ```powershell
  cd C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender
  python ml/download_data.py
  python ml/prepare_data.py
  python ml/train_evaluate.py
  ```

### 4.2. Bốn Tài Khoản Demo 1 Chạm (Tại trang `http://localhost:5173/login`)

| Vai trò kịch bản | Tài khoản / Mật khẩu | Kịch bản minh họa trước hội đồng bảo vệ |
| :--- | :--- | :--- |
| **Quản trị viên (Admin)** | `admin` / `Admin@123` | Toàn quyền xem Dashboard KPI, biểu đồ phân bố, quản lý phim, nhập dữ liệu MovieLens, huấn luyện & rollback phiên bản mô hình AI, xem nhật ký gợi ý thời gian thực. |
| **Fan Hành Động / Sci-Fi** | `demo_action` / `Demo@123` | Đã chấm `20` phim (`≥ 5` phim) → Hệ thống tự động kích hoạt nhánh **Phân rã ma trận SVD**, gợi ý các phim Sci-Fi/Action có điểm dự đoán $\hat{r}_{u,i}$ cao kèm hộp giải thích nhân tố ẩn. |
| **Fan Tình Cảm / Drama** | `demo_romance` / `Demo@123` | Đã chấm `18` phim thuộc nhóm Romance/Drama → Minh họa tính cá nhân hóa rõ rệt của **SVD** khi danh sách gợi ý thay đổi hoàn toàn theo gu người dùng. |
| **Tài khoản mới (Cold-start)** | `demo_new` / `Demo@123` | Chưa chấm điểm phim nào (`0` phim) → Minh họa cơ chế **Fallback tự động** sang nhánh **IMDB Weighted Rating (`Popularity WR`)** và quá trình chuyển pha ngay sau khi chấm thử 1–5 phim. |
