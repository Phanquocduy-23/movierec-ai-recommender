# Kiểm tra gói nộp MovieRec

1. Kiểm tra bìa, mục lục, danh sách bảng và hình trong [bản Word sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) và [bản PDF](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf). Đối chiếu [15 slide](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) với [ghi chú thuyết trình](SLIDE_THUYET_TRINH_DO_AN.md).
2. Đối chiếu các kết quả trong Chương 5 theo số trang in trên báo cáo.

   | Nội dung | Tài liệu cần đối chiếu | Cách kiểm tra |
   |---|---|---|
   | So sánh bốn phương pháp | Bảng 5.1–5.3 | Kiểm tra mã lần chạy `20261128-225013` trong [tệp tham chiếu](../../artifacts/experiments/20261109-224136/run_info.json). |
   | Kiểm thử ngày 24/12/2026 | [Trang 49–55](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=61), [Phụ lục E](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=102) và slide 13 | Chạy pytest với PostgreSQL 17.11 theo hướng dẫn ở bước 3 và chạy `npm --prefix frontend test`. Đối chiếu riêng 26/26 ca pytest và 5/5 ca JavaScript. |
   | Phân tích sai số | [Trang 62–65](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74) và slide 9–10 | Chạy `python scripts/reports/prediction_errors.py --check-report` để đối chiếu Bảng 5.12–5.15 trên 13.875 lượt đánh giá. |

   Chạy `python scripts/reports/generate_qd309_reports.py` để kiểm tra các bản Word và các bảng trích lại ở tuần 4–6. Riêng tuần 6, đối chiếu TC07, TC10, TC18 và JS01 với Bảng 5.7, 5.9 và 5.11.

3. Làm theo [hướng dẫn](../../README.md) trên thư mục mới. Kiểm tra web, notebook và các mô hình. Gói dữ liệu phải đi kèm [tài liệu MovieLens](../../data/raw/ml-latest-small/README.txt).
4. Quay video minh họa với tài khoản mẫu và kiểm tra liên kết xem video. Bổ sung nhận xét của giảng viên khi có.
5. Chỉ lấy các tệp đã theo dõi trong Git để đóng gói mã nguồn. Giữ riêng tệp cấu hình cá nhân, cơ sở dữ liệu đang sử dụng, bản sao lưu và nội dung trao đổi.
