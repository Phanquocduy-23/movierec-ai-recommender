# TỔNG HỢP TOÀN DIỆN ĐỒ ÁN CƠ SỞ 2 (`MovieRec`) & HƯỚNG DẪN CẬP NHẬT SỔ THEO DÕI TIẾN ĐỘ
**Cập nhật mới nhất: Ngày 22/11/2026**

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` — **Giới tính:** Nam — **Ngày sinh:** `23/02/2005` — **Lớp:** `DH23TIN05`
- **Giảng viên hướng dẫn:** Thầy Võ Văn Phúc
- **Đơn vị:** Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ
- **Kho lưu trữ GitHub (Đã Push 100%):** https://github.com/Phanquocduy-23/movierec-ai-recommender
- **Sổ theo dõi Google Sheets (Tab cá nhân `08_235019_Duy`):** https://docs.google.com/spreadsheets/d/1Dq44wpuFwyXXRGK6eJ9mDFVsklZzuS91/edit#gid=753943039
- **Báo cáo Word 6 Chương (`.docx`) nhúng 11 sơ đồ & biểu đồ:** `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx`
- **Slide Thuyết trình 12 trang Widescreen 16:9 (`.pdf`):** `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf`
- **Đặc tả 10 tiêu chí đề tài (`.md`):** `docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md`
- **Jupyter Notebooks (`.ipynb`):** `notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb`, `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb`

---

## I. 2 VIỆC THỦ CÔNG CẦN LÀM TRÊN EMAIL & GOOGLE SHEETS (22/11/2026)

1. **Gửi email Đề cương Mẫu C1 cho Thầy Võ Văn Phúc (nếu chưa gửi):**
   - Gửi file `Edit V2_Mẫu C1...docx` tới email: **`plpsoft.reporter@gmail.com`**
2. **Tick chọn trạng thái trên Google Sheets (Tab `08_235019_Duy`):**
   - Mở link: https://docs.google.com/spreadsheets/d/1Dq44wpuFwyXXRGK6eJ9mDFVsklZzuS91/edit#gid=753943039
   - Ở **Cột `G` (`Trạng thái`)**:
     - Chọn **`Hoàn thành`** cho 3 ô Giai đoạn 1: **`G10` (`G1.1`)**, **`G11` (`G1.2`)**, **`G12` (`G1.3`)**.
     - Chọn **`Hoàn thành`** (hoặc `Đang thực hiện`) cho 3 ô Giai đoạn 2: **`G13` (`G2.1`)**, **`G14` (`G2.2`)**, **`G15` (`G2.3`)**.
     - Các ô **`G16` đến `G24`** (Giai đoạn 3, 4, 5): bật dần sang `Đang thực hiện` / `Hoàn thành` theo từng tuần kế tiếp.

---

## II. BẢNG ÁNH XẠ 15 ĐẦU VIỆC (`G1.1` – `G5.3`) VỚI SẢN PHẨM TRONG DỰ ÁN

- **`G1.1` (Ô `G10` — Bản Đề cương đề tài):** Đề cương Mẫu C1 & `docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md`
- **`G1.2` (Ô `G11` — Tài liệu tổng quan thuật toán):** Chương 1 & Chương 2 trong `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx`
- **`G1.3` (Ô `G12` — Môi trường chạy + Link GitHub):** https://github.com/Phanquocduy-23/movierec-ai-recommender
- **`G2.1` (Ô `G13` — Notebook EDA + Biểu đồ phân phối):** `notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb` & `data/processed/figures/`
- **`G2.2` (Ô `G14` — Pipeline tiền xử lý + Dataset sạch):** `recsys/data.py`, `ml/prepare_data.py` & `data/processed/*.csv`
- **`G2.3` (Ô `G15` — Kết quả mô hình Baseline):** `PopularityRecommender` trong `recsys/algorithms.py`
- **`G3.1` (Ô `G16` — Notebook huấn luyện + File model):** `notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb` & `ml/train_evaluate.py`
- **`G3.2` (Ô `G17` — Bảng so sánh kết quả trước/sau tối ưu):** `ml/config.json` & `validation_grid.png`
- **`G3.3` (Ô `G18` — Giao diện Demo chạy thực tế):** Ứng dụng Web `ReactJS 18 + FastAPI` (`frontend/`, `backend/`)
- **`G4.1` (Ô `G19` — Báo cáo chỉ số đánh giá & Biểu đồ):** `RMSE`, `MAE`, `Precision@10`, `Recall@10`, `Coverage` & `rating_metrics.png`, `ranking_metrics.png`
- **`G4.2` (Ô `G20` — Phân tích kết quả + Log kiểm thử):** Chương 5 Báo cáo Word & **18/18 bài test `pytest` PASSED** (`backend/tests/test_api.py`)
- **`G4.3` (Ô `G21` — Video Demo + Hướng dẫn cài đặt):** `README.md`, `docs/DEMO_AND_DEFENSE_QA.md`, `start_dev.bat`
- **`G5.1` (Ô `G22` — File Báo cáo bản thảo v1):** `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx`
- **`G5.2` (Ô `G23` — Báo cáo hoàn chỉnh + Slide):** `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf`
- **`G5.3` (Ô `G24` — Gói nộp hoàn chỉnh & Điểm bảo vệ):** Toàn bộ mã nguồn, CSDL 14 bảng, mô hình AI, Báo cáo Word 6 chương & Slide PDF 12 trang.
