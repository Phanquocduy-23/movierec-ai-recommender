# Kế hoạch đồ án và sản phẩm theo tuần

**Phan Quốc Duy, MSSV 235019, lớp DH23TIN05**
Lịch học phần từ ngày 20/11/2026 đến ngày 15/01/2027. Mục 1.3.2 của báo cáo sử dụng thời gian nghiên cứu theo đề cương. Các liên kết dưới đây chỉ dẫn đến sản phẩm hiện có. Việc nộp và nhận xét của giảng viên được theo dõi riêng trên phiếu của lớp.

| Mốc | Hạn theo lịch lớp | Sản phẩm hoặc công việc |
|---|---|---|
| G1.1 | 23/11/2026 | [Bài toán và phạm vi](docs/design/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md) |
| G1.2 | 25/11/2026 | [Tổng quan thuật toán](docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx) |
| G1.3 | 26/11/2026 | [Môi trường chạy](README.md) |
| G2.1 | 01/12/2026 | [Khảo sát dữ liệu và biểu đồ](notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb) |
| G2.2 | 05/12/2026 | [Làm sạch và chia tập](ml/prepare_data.py) |
| G2.3 | 10/12/2026 | [Đặc trưng và mô hình cơ sở](artifacts/baseline/baseline_grid_results.csv) |
| G3.1 | 17/12/2026 | [Huấn luyện bốn mô hình](notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) |
| G3.2 | 24/12/2026 | [Tinh chỉnh tham số và kiểm định chéo](artifacts/experiments/20261109-224136/before_after_optimization.csv) |
| G3.3 | 31/12/2026 | [Trình diễn trên website](docs/defense/DEMO_AND_DEFENSE_QA.md) |
| G4.1 | 03/01/2027 | [Đánh giá trên tập kiểm tra](artifacts/experiments/20261109-224136/test_results.csv) |
| G4.2 | 05/01/2027 | [Kiểm thử và phân tích lỗi](backend/tests/) |
| G4.3 | 07/01/2027 | [Hướng dẫn cài đặt, chuẩn bị video demo](README.md) |
| G5.1 | 10/01/2027 | [Bản thảo sáu chương](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) |
| G5.2 | 13/01/2027 | [Slide và chỉnh sửa theo góp ý](docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) |
| G5.3 | 15/01/2027 | [Đóng gói, nộp và bảo vệ](docs/defense/TONG_HOP_DONG_GOI_DO_AN_235019.md) |

## Báo cáo theo tuần

[Tuần 1](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx) · [Tuần 2](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx) · [Tuần 3](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan3.docx) · [Tuần 4](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan4.docx) · [Tuần 5](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan5.docx) · [Tuần 6](docs/weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan6.docx)

## Cách đối chiếu

- [Số liệu tham chiếu](artifacts/experiments/20261109-224136/run_info.json) của lần chạy `20261128-225013` dùng cho Bảng 5.1–5.3.
- [Bộ kiểm thử](backend/tests/) đạt 26/26 ca trên PostgreSQL 17.11 ngày 16/12/2026 (Bảng 5.5). Bộ kiểm thử sao lưu trên giao diện đạt 5/5 ca JavaScript, tính riêng với pytest.
- [Mô hình gốc](artifacts/models/model_manifest.json) và các lần huấn luyện lại được lưu riêng.
- [Notebook và kiểm thử](README.md) hướng dẫn cách chạy lại và so sánh kết quả.
