# Kế hoạch đồ án và sản phẩm theo tuần

**Phan Quốc Duy, MSSV 235019, lớp DH23TIN05**

## Mốc theo thông báo của giảng viên hướng dẫn

| Giai đoạn | Yêu cầu | Sản phẩm để đối chiếu |
|---|---|---|
| Giai đoạn 2 | Hoàn thành Chương 1–4. | [Bản sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) có phần phân tích dữ liệu, UML, hai ERD và [sơ đồ từ pgAdmin](../../data/processed/figures/postgresql_database_diagram.png) ở Hình 4.17. Phụ lục A–C gồm từ điển 15 bảng, ràng buộc, chỉ mục và SQL. |
| Giai đoạn 3 | Hoàn thành và nộp kết quả, đánh giá ngày **31/12/2026**. | [Thực nghiệm](../../artifacts/experiments/20261109-224136/test_results.csv), [39 ca kiểm thử](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=61) và [phân tích lỗi dự đoán](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74) ở Chương 5. |
| Nộp báo cáo | **04/01/2027** | Báo cáo sáu chương ([Word](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx), [PDF](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf)) |
| Chấm và chỉnh sửa | **04/01/2027 đến 11/01/2027** | [Slide](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) và [ghi chú thuyết trình](../defense/SLIDE_THUYET_TRINH_DO_AN.md) |

Các mốc trên theo thông báo điều chỉnh của ThS. Võ Văn Phúc và mục 1.3.2 của báo cáo. Khi cập nhật phiếu lớp, rà từ giai đoạn 1 và ghi riêng ngày nộp thực tế, nhận xét của giảng viên. Các liên kết chỉ xác nhận sản phẩm hiện có.

## Công việc tuần 1–6 theo sổ lớp

| Mốc | Hạn theo lịch lớp | Sản phẩm hoặc công việc |
|---|---|---|
| G1.1 | 23/11/2026 | [Bài toán và phạm vi](../design/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md) |
| G1.2 | 25/11/2026 | [Tổng quan thuật toán](DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx) |
| G1.3 | 26/11/2026 | [Môi trường chạy](../../README.md) |
| G2.1 | 01/12/2026 | [Khảo sát dữ liệu và biểu đồ](../../notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb) |
| G2.2 | 05/12/2026 | [Làm sạch và chia tập](../../ml/prepare_data.py) |
| G2.3 | 10/12/2026 | [Đặc trưng và mô hình cơ sở](../../artifacts/baseline/baseline_grid_results.csv) |
| G3.1 | 17/12/2026 | [Huấn luyện bốn mô hình](../../notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) |
| G3.2 | 24/12/2026 | [Tinh chỉnh tham số và kiểm định chéo](../../artifacts/experiments/20261109-224136/before_after_optimization.csv), [phân tích sai số trong Notebook 02](../../notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) |
| G3.3 | 31/12/2026 | [Trình diễn trên website](../defense/DEMO_AND_DEFENSE_QA.md) |

## Mã công việc giai đoạn 4–5

Giữ mã theo sổ lớp để tra cứu. Hạn nộp và tuần chấm áp dụng theo lịch điều chỉnh ở trên.

| Mã | Sản phẩm hoặc công việc |
|---|---|
| G4.1 | [Đánh giá trên tập kiểm tra](../../artifacts/experiments/20261109-224136/test_results.csv) |
| G4.2 | [Kiểm thử Python](../../backend/tests/), [kiểm thử JavaScript](../../frontend/tests/profileBackup.test.js) và [phân tích sai số dự đoán](../../scripts/reports/prediction_errors.py) |
| G4.3 | [Bộ cài Windows](../../CAI_DAT_DEMO.bat), [hướng dẫn cài đặt](../defense/g43/HUONG_DAN_CAI_DAT.pdf) và [kịch bản video 10 phút](../defense/g43/KICH_BAN_QUAY_DEMO.pdf). Đã kiểm tra bản ghi có lời thuyết minh ngày 27/12/2026. Video lưu riêng ngoài kho. Chưa xác nhận nộp video và hướng dẫn cho giảng viên. |
| G5.1 | [Bản thảo sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) |
| G5.2 | [Slide và chỉnh sửa theo góp ý](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) |
| G5.3 | [Đóng gói, nộp và bảo vệ](../defense/TONG_HOP_DONG_GOI_DO_AN_235019.md) |

## Báo cáo theo tuần

[Tuần 1](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx) · [Tuần 2](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx) · [Tuần 3](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan3.docx) · [Tuần 4](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan4.docx) · [Tuần 5](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan5.docx) · [Tuần 6](../weekly/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan6.docx)

## Cách đối chiếu

- [Số liệu tham chiếu](../../artifacts/experiments/20261109-224136/run_info.json) của lần chạy `20261128-225013` dùng cho Bảng 5.1–5.3.
- Ngày 24/12/2026, đối chiếu 37 chỉ mục và sáu truy vấn trên PostgreSQL 17.11. Trang Thống kê có Top 3 theo thể loại và tỷ lệ dự phòng AI. [Phụ lục F](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=104) và [slide 16](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=16) mô tả lần thử.
- Ngày 26/12/2026, [bộ kiểm thử Python](../../backend/tests/) đạt 34/34 ca trên PostgreSQL 17.11 và [bộ kiểm thử sao lưu](../../frontend/tests/profileBackup.test.js) đạt 5/5 ca JavaScript. Bảng 5.5–5.11 và Phụ lục E, G ghi kết quả từng ca. Báo cáo tuần 6 nêu bốn ví dụ ở Bảng 6.3.
- Báo cáo tuần 4 đối chiếu phân bố sai số trên 13.875 lượt đủ điều kiện. Tuần 5 phân tích các nhóm điểm và ví dụ xếp hạng ở Bảng 5.13–5.15 của báo cáo sáu chương. Xem [ghi chú slide 9, 10 và 13](../defense/SLIDE_THUYET_TRINH_DO_AN.md).
- [Mô hình gốc](../../artifacts/models/model_manifest.json) và các lần huấn luyện lại được lưu riêng.
- [Notebook và kiểm thử](../../README.md) hướng dẫn cách chạy lại và so sánh kết quả.
