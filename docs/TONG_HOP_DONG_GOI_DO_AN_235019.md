# Tổng Hợp Toàn Bộ Công Việc Đã Làm & Chưa Làm (Cập Nhật 28/11/2026)

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` (STT `08` trên Sổ theo dõi lớp)
- **Lớp / Khoa / Trường:** `DH23TIN05` — Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ
- **Học phần:** Đồ án Cơ sở 2 (`DACS2`)
- **Tên đề tài:** *Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng*
- **Giảng viên hướng dẫn (GVHD):** ThS. Võ Văn Phúc (Email nhận báo cáo: `plpsoft.reporter@gmail.com`)
- **Thư mục dự án trên máy:** `C:\Users\phanq\.gemini\antigravity\scratch\movie-recommender`
- **GitHub Repository:** https://github.com/Phanquocduy-23/movierec-ai-recommender
- **Google Sheet Theo dõi Tiến độ:** https://docs.google.com/spreadsheets/d/1Dq44wpuFwyXXRGK6eJ9mDFVsklZzuS91/edit?gid=753943039#gid=753943039 *(Tab cá nhân: `08_235019_Duy`)*

---

## PHẦN I — TOÀN BỘ CÔNG VIỆC ĐÃ HOÀN THÀNH HÔM NAY (`28/11/2026`)

### 1. Hoàn Tất & Nộp Báo Cáo Tiến Độ Tuần 2 (`G2.1` & `G2.2`)
- [x] **Đẩy trọn bộ dữ liệu thô & dữ liệu đã tiền xử lý lên GitHub (`d7ffc90`):**
  - Dữ liệu gốc MovieLens (`G2.1`): `data/raw/ml-latest-small/movies.csv` (`9.742` phim), `ratings.csv` (`100.836` đánh giá), `links.csv`, `tags.csv`.
  - Dữ liệu sạch đã chia theo thời gian từng người dùng `70/15/15` (`G2.2`): `data/processed/train.csv` (`70.580` dòng), `val.csv` (`15.145` dòng), `test.csv` (`15.111` dòng), `ratings_clean.csv`, `cleaning_log.json`, `split_manifest.json`.
- [x] **Xuất Báo cáo Word Tuần 2 & Gửi Email cho GVHD:**
  - File đính kèm: `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx`.
  - Đã cập nhật `G2.1` và `G2.2` sang **`Hoàn thành` (`100%`)** trên tab `08_235019_Duy` của Google Sheet.

---

### 2. Cài Đặt Skill `unslop` & Tái Thiết Kế 9 Bước Toàn Bộ Giao Diện Web (`c871089`, `1105cfb`)
- [x] **Cài đặt skill `heydamir/unslop` vào Antigravity:** Lưu tại `C:\Users\phanq\.gemini\config\skills\unslop\SKILL.md`.
- [x] **Thực hiện Kiểm toán (`Slop Audit`) & Chạy đủ 9 Lượt Tinh Chỉnh (`9 Ordered Passes`) trên 13 file `frontend/src/`:**
  - **Định hướng:** *Screening Room & Film Archive* (lấy cảm hứng từ Criterion Channel, MUBI, Letterboxd).
  - **Bảng màu:** Chuyển từ nền xanh-tím phát sáng sang thang màu than chì ấm **Warm Graphite** (`#0f0f0e` → `#141413` → `#1a1918` → `#232220`), nút chính **Off-White** (`#efe9de`), duy nhất 1 màu nhấn **Projector Amber** (`#e5a00d`) và chế độ sáng **Warm Paper** (`#f7f4ee`).
  - **Biểu tượng & Nhãn kỹ thuật:** Xóa toàn bộ hơn 45 emoji trang trí; thay bằng component `<Icon />` vector SVG nét mảnh `16px` (`strokeWidth="1.5"`), thẻ định danh lưu trữ monospace **`<ArchivalTag />`** (`SVD · 4.42`, `KNN · 4.18`, `WR · 3.95`) và font số học `JetBrains Mono` (`tabular-nums`).

---

### 3. Hoàn Thiện 100% Sản Phẩm & Cập Nhật Google Sheet Từ `G2.3` Đến `G3.3` (`c15c2fb`, `22e78f0`)
- [x] **`G2.3` (Tuần 3 — Hạn `10/12/2026` — *Trích xuất đặc trưng & Xây dựng mô hình Baseline*):**
  - Script: `ml/extract_features_and_baseline.py`.
  - Ma trận đặc trưng phim (`9.742 × 26` cột Multi-hot 19 thể loại, thập niên, thống kê Bayes): `data/processed/movie_features.csv`.
  - Ma trận đặc trưng người dùng (`610 × 7` cột hành vi & `user_bias`): `data/processed/user_features.csv`.
  - Không gian nhúng nhân tố ẩn (`P: 610×25`, `Q: 8983×25`): `data/processed/svd_embeddings.npz`.
  - Kết quả mô hình Baseline (`Popularity WR` theo $m \in \{5, 10, 25, 50\}$ & Top 20 phim): `artifacts/baseline/baseline_report.md`, `baseline_grid_results.csv`, `baseline_top20_movies.csv`.
- [x] **`G3.1` (Tuần 4 — Hạn `17/12/2026` — *Huấn luyện mô hình chính & So sánh với ít nhất 2 thuật toán đối chứng*):**
  - Bổ sung thuật toán đối chứng thứ 3 **`User-based KNN`** vào `recsys/algorithms.py`.
  - Huấn luyện mô hình chính **`Biased SVD`** (`Test RMSE = 0.8721`, `MAE = 0.6710`) đối sánh với 3 thuật toán đối chứng: **`Popularity WR`** (`RMSE = 0.9743`), **`User-based KNN`** (`RMSE = 0.9200`), **`Item-based KNN`** (`RMSE = 0.9120`).
  - Cập nhật Notebook huấn luyện: `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb`.
  - Đẩy trọn bộ **File Model (`.pkl`)** lên GitHub: `artifacts/models/svd_best_model.pkl`, `item_knn_best_model.pkl`, `user_knn_best_model.pkl`, `popular_best_model.pkl`, `model_manifest.json`.
- [x] **`G3.2` (Tuần 5 — Hạn `24/12/2026` — *Tinh chỉnh siêu tham số GridSearch & Chống Overfitting Cross-Validation*):**
  - Quét `GridSearch` 18 cấu hình trên Validation (`artifacts/experiments/20261109-224136/val_results.csv`).
  - Chạy kiểm định chéo **`3-Fold Cross-Validation`** (`cv_results.csv`, SVD đạt `0.8787 ± 0.0014`).
  - Xuất **Bảng so sánh kết quả trước/sau tối ưu**: `artifacts/experiments/20261109-224136/before_after_optimization.md`, `before_after_optimization.csv` và biểu đồ `figures/before_after_optimization.png` (giảm `56.7%` độ lệch Overfitting của SVD).
- [x] **`G3.3` (Tuần 6 — Hạn `31/12/2026` — *Xây dựng Web/App Demo trực quan hóa kết quả dự báo*):**
  - Tích hợp bảng đối sánh Trước/Sau tối ưu và 3-Fold CV trực tiếp vào trang Quản trị Thực nghiệm (`frontend/src/pages/admin/AdminExperiments.jsx`).
- [x] **Xuất sẵn 4 File Word Báo cáo Tiến độ Tuần 3, 4, 5, 6:**
  - `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan3.docx`
  - `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan4.docx`
  - `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan5.docx`
  - `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan6.docx`
- [x] **Cập nhật Google Sheet `08_235019_Duy`:**
  - Đã bật toàn bộ `G1.1 → G3.3` (`9 / 15` đầu việc) sang **`Hoàn thành` (`100%`)** $\rightarrow$ **GĐ 1 = `100%`**, **GĐ 2 = `100%`**, **GĐ 3 = `100%`**, **Tổng tiến độ = `60%`** (Đánh giá: **`Đang triển khai`**).

---

### 4. Chuyển Hóa & Tích Hợp Tinh Hoa Từ Dự Án `SoundWaveProject-main` Sang `MovieRec` (`a000f08`)
- [x] **Hồ sơ Kiến trúc CSDL 14 Bảng 3NF chuẩn công nghiệp:**
  - `backend/database/movierec_schema.dbml` (dán trực tiếp lên https://dbdiagram.io/d để vẽ ERD tương tác).
  - `backend/database/schema_movierec.sql` (DDL PostgreSQL chuẩn cho 14 bảng + Indexes).
  - `backend/ENTITY_OWNERSHIP.md` (Đặc tả quyền sở hữu 14 bảng theo 6 phân hệ).
  - `backend/AUTHENTICATION_SETUP.md` (Đặc tả JWT, Bcrypt, phân quyền và tách biệt namespace `ml:<id>` / `web:<id>`).
- [x] **Tính năng Giao diện Mới trên Frontend:**
  - **Chuông Thông Báo Điều Phối AI (`<NotificationDropdown />`):** Hiển thị trực tiếp nhánh AI đang phục vụ (`Biased SVD`, `Item-KNN`, `Popularity WR`), phim đề xuất số #1 kèm điểm dự đoán $\hat{r}_{u,i}$, và thông báo kết quả 3-Fold CV.
  - **Thanh Điều Hướng Di Động (`<MobileBottomNav />`):** Cố định dưới đáy màn hình trên thiết bị di động (`≤ 900px`).
  - **Hệ Thống Chuyển Động Mượt (`motion`):** Hiệu ứng chuyển trang `.app-route-stage` và hỗ trợ `@media (prefers-reduced-motion: reduce)`.
- [x] **Bộ Quy Chuẩn Điều Phối AI (`AGENTS.md`, `.agents/rules/backend.md`, `.agents/rules/frontend.md`).**

---

## PHẦN II — NHỮNG CÔNG VIỆC CHƯA LÀM / CẦN LÀM TIẾP THEO (`Remaining Tasks`)

### 1. Gửi Email Báo Cáo Tiến Độ Tuần 3 → Tuần 6 Khi Tới Hạn Từng Tuần
*(Trên Google Sheet đã bật sẵn `Hoàn thành` đến hết `G3.3` và 4 file Word báo cáo đã nằm sẵn trong thư mục `docs/`. Khi tới gần ngày hạn chót của từng tuần, bạn chỉ cần đính kèm file Word tương ứng và gửi Email tới `plpsoft.reporter@gmail.com`)*:

| Tuần | Mã CV | Hạn chót trên Sheet | Tiêu đề Email (`Subject`) | File Word đính kèm có sẵn trong `docs/` | Link sản phẩm chính trên GitHub để dẫn vào Email |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **Tuần 3** | `G2.3` | `10/12/2026` | `DH23TIN05_PhanQuocDuy_235019_DoAn2_BaoCaoTuan3` | `DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan3.docx` | - `artifacts/baseline/`<br>- `data/processed/movie_features.csv` & `user_features.csv`<br>- `ml/extract_features_and_baseline.py` |
| **Tuần 4** | `G3.1` | `17/12/2026` | `DH23TIN05_PhanQuocDuy_235019_DoAn2_BaoCaoTuan4` | `DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan4.docx` | - `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb`<br>- `artifacts/models/` (`svd_best_model.pkl`, `item_knn_best_model.pkl`, `user_knn_best_model.pkl`) |
| **Tuần 5** | `G3.2` | `24/12/2026` | `DH23TIN05_PhanQuocDuy_235019_DoAn2_BaoCaoTuan5` | `DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan5.docx` | - `artifacts/experiments/20261109-224136/before_after_optimization.md`<br>- `cv_results.csv` & `val_results.csv` |
| **Tuần 6** | `G3.3` | `31/12/2026` | `DH23TIN05_PhanQuocDuy_235019_DoAn2_BaoCaoTuan6` | `DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan6.docx` | - `frontend/src/` & `backend/app/`<br>- `backend/database/movierec_schema.dbml` |

---

### 2. Sáu Đầu Việc Thuộc Giai Đoạn 4 & Giai Đoạn 5 (`G4.1 → G5.3`, Tuần 7 & Tuần 8) Đang Để `Chưa bắt đầu` (`0%`) Trên Google Sheet

Dưới đây là 6 dòng cuối cùng trên tab `08_235019_Duy` (dòng `19` đến `24`) chưa bật sang `Hoàn thành` trên Google Sheet:

| Dòng | Mã CV | Giai đoạn | Tuần / Hạn chót | Nội dung công việc chi tiết (Checklist trên Sheet) | Trạng thái trong Kho Code hiện tại | Việc cần làm tiếp theo |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| **19** | **`G4.1`** | GĐ 4: Đánh giá & Kiểm thử | Tuần 6–7 | Đánh giá mô hình chi tiết trên tập Test (RMSE, MAE, Precision@10, Recall@10, Coverage) | **Đã có sẵn 100%** (`test_results.csv`, `rating_metrics.png`, `ranking_metrics.png`) | Bật `G19` sang `Hoàn thành` trên Sheet và xuất `BaoCaoTuan7.docx` khi sang GĐ 4. |
| **20** | **`G4.2`** | GĐ 4: Đánh giá & Kiểm thử | Tuần 7 (`05/01/2027`) | Phân tích tầm quan trọng đặc trưng/lỗi dự báo và kiểm thử kịch bản nhập liệu mới | **Đã có `18/18 pytest` (`test_api.py`)**; có thể bổ sung thêm 1 file `error_analysis_and_feature_importance.md` cho khớp từng chữ | Viết thêm script phân tích lỗi dự báo (`Error Analysis`) & độ quan trọng đặc trưng thể loại/nhân tố ẩn rồi bật `G20` sang `Hoàn thành`. |
| **21** | **`G4.3`** | GĐ 4: Đánh giá & Kiểm thử | Tuần 7 (`07/01/2027`) | Hoàn thiện đóng gói ứng dụng Demo và quay video minh họa hoạt động (`Video Demo`) | Ứng dụng Web Demo & `run_web.bat` đã đóng gói xong; **chưa quay file Video `.mp4` minh họa** | Quay 1 video ngắn (2–3 phút) thao tác trên Web `MovieRec` (`http://localhost:5173`) rồi bật `G21` sang `Hoàn thành`. |
| **22** | **`G5.1`** | GĐ 5: Báo cáo & Bảo vệ | Tuần 8 (`10/01/2027`) | Viết bản thảo báo cáo Đồ án Cơ sở 2 đầy đủ lý thuyết, thực nghiệm & nhận xét | **Đã có sẵn 100%** cuốn báo cáo 6 chương `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx` (kèm 11 hình vẽ UML/ERD/Biểu đồ) | Bật `G22` sang `Hoàn thành` khi tới Tuần 8. |
| **23** | **`G5.2`** | GĐ 5: Báo cáo & Bảo vệ | Tuần 8 (`13/01/2027`) | Chỉnh sửa báo cáo theo góp ý GVHD và thiết kế Slide thuyết trình | **Đã có sẵn 100%** bộ Slide 12 trang `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf` | Cập nhật thêm nếu Thầy có góp ý mới và bật `G23` sang `Hoàn thành`. |
| **24** | **`G5.3`** | GĐ 5: Báo cáo & Bảo vệ | Tuần 8 (`15/01/2027`) | Nộp báo cáo, mã nguồn, dữ liệu & Tham gia bảo vệ đồ án | Đã sẵn sàng toàn bộ mã nguồn, dữ liệu, mô hình và tài liệu trên GitHub | Bật `G24` sang `Hoàn thành` (`100%` toàn bộ 15/15 đầu việc) và đi bảo vệ đồ án. |
