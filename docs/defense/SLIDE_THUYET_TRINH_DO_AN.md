# Ghi chú thuyết trình MovieRec

[Slide PDF](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) gồm 12 trang trình bày và một trang phụ lục về tiến độ. Các số mục, bảng và hình dưới đây dẫn đến [báo cáo sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx).

| Trang | Nội dung gợi ý khi trình bày | Đối chiếu |
|---|---|---|
| 1–2 | Hai người cùng tìm phim trinh thám nhưng có lịch sử chấm khác nhau. Phân biệt dự đoán số sao với việc chọn 10 phim. Một lượt chấm từ 4,0 sao trở lên trong tập kiểm tra xác định phim phù hợp. | Mục 1.1 và 2.1.5 |
| 3 | Từ thao tác chấm phim, chỉ ra nơi FastAPI lưu điểm qua SQLAlchemy trên PostgreSQL 17.11. Bảng `ratings` lưu điểm của thành viên, còn `dataset_ratings` lưu điểm MovieLens. Đối chiếu UC04 và UC06. | [Sơ đồ thành phần](../../data/processed/figures/architecture_diagram.png) ở Hình 4.5, thao tác ở Hình 4.3 và trình tự ở Hình 4.10 |
| 4 | Có 9.742 phim trong danh mục, trong đó 9.724 phim có điểm. Chia theo thời gian của từng người, giữ riêng 15.111 lượt kiểm tra. Ví dụ Toy Story có 209 lượt chấm ở hai tập đầu. Điểm có trọng số dùng m = 10 trong tệp đặc trưng. | Bảng 2.1, 3.2 và 3.3 |
| 5 | Mô hình đối chứng Bayes dùng m = 5 do RMSE xác thực thấp nhất. User-KNN so sánh người dùng và chỉ dùng cho thực nghiệm. Item-KNN so sánh phim và có thể dùng điểm vừa thay đổi. | Mục 2.1.2–2.1.3 và 3.3.1 |
| 6 | Phân biệt 26 trường mô tả phim, vectơ khảo sát 25 chiều và 15 nhân tố của Biased SVD. Với `n_epochs = 20`, mã nguồn cập nhật độ lệch 10 vòng và đặt giới hạn 60 lần lặp cho `svds`. | Mục 2.2.4 và 3.3.2 |
| 7 | RMSE 0,8721 và MAE 0,6710 của SVD tính trên 13.875 lượt. Trong 582 người đủ điều kiện xếp hạng, User-KNN đạt Precision@10 5,52% và Recall@10 6,89%. Item-KNN phủ 21,77% trong 8.604 phim có điểm ở hai tập đầu. | Bảng 5.1 |
| 8 | Phân biệt RMSE kiểm định chéo của SVD 0,8585 ± 0,0027 với RMSE kiểm tra 0,8721. Item-KNN giảm RMSE 6,08%. Khoảng cách giữa RMSE huấn luyện và kiểm tra của SVD giảm 56,7%. | Bảng 5.2 và 5.3 |
| 9 | Hai ERD dùng chung `users` và `movies`. Khi đếm mỗi bảng một lần, có 15 bảng, 105 cột, 15 khóa ngoại. `movie_genres` nối phim với thể loại. Nhật ký `recommendation_events` phân biệt phương pháp yêu cầu và phương pháp thực tế. | [Hình 4.15, ERD tài khoản và phim](../../data/processed/figures/erd_database_diagram.png), [Hình 4.16, ERD huấn luyện](../../data/processed/figures/erd_training_diagram.png), [Hình 4.17, sơ đồ PostgreSQL](../../data/processed/figures/postgresql_database_diagram.png), Phụ lục A–B |
| 10 | Minh họa tài khoản chưa chấm phim, sau đó chấm một phim. Dùng mô hình đã học hồ sơ để xem SVD rồi sửa điểm. Khi hồ sơ thay đổi, Item-KNN dùng điểm mới. Nếu chưa nạp được mô hình, hệ thống dùng độ phổ biến. | [Sơ đồ hoạt động](../../data/processed/figures/cold_start_flow.png), Hình 4.2 và 4.10 |
| 11 | Tách 26/26 ca pytest trên PostgreSQL 17.11 khỏi 5/5 ca JavaScript. Cả 142.519 dòng khớp khi chuyển và phục hồi dữ liệu. Phân biệt 38 lượt chấm web trong lần đối chiếu với 201 đánh giá của tài khoản thử sao lưu trên Chrome. Khi trình diễn, mở ba bảng và bốn biểu đồ của lần chạy đầy đủ 20261128-225013. | Mục 5.2 và Bảng 5.5 |
| 12 | Loại 1.236 lượt liên quan tới phim mới khi tính sai số. Các phim mới phù hợp vẫn nằm trong mẫu số Recall@10. Hai hướng phát triển là kết hợp nội dung phim và cập nhật riêng vectơ người dùng. | Mục 3.3.2 và 6.2–6.3 |
| 13 | Khi cần báo cáo tiến độ, nêu yêu cầu hoàn thành Chương 1–4 ở giai đoạn 2. Hạn nộp kết quả và đánh giá giai đoạn 3 là 31/12/2026. Nộp báo cáo ngày 04/01/2027, chấm và sửa từ 04/01/2027 đến 11/01/2027. | Mục 1.3.2 và [tiến độ](../../PROGRESS.md) |

[Trình tự demo](DEMO_AND_DEFENSE_QA.md) · [Tạo slide](../../scripts/reports/generate_slides_pdf.py)
