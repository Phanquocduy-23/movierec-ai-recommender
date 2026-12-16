# Ghi chú thuyết trình MovieRec

[Slide PDF](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) dùng cùng nguồn số liệu với [báo cáo sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx).

| Trang | Nội dung và điểm cần giải thích |
|---|---|
| 1–2 | Phân biệt dự đoán số sao với việc chọn mười phim phù hợp. |
| 3 | Giao diện React gửi điểm đến FastAPI. Máy chủ dùng SQLAlchemy để lưu điểm vào PostgreSQL 17.11. Bảng `ratings` lưu điểm của thành viên, còn `dataset_ratings` lưu điểm từ MovieLens. |
| 4 | Chia dữ liệu theo thời gian của từng người dùng để đánh giá trên các lượt chấm sau. |
| 5–6 | So sánh mốc Bayes, User-KNN và Item-KNN. Giải thích cách loại độ lệch và phân rã ma trận phần dư bằng SciPy. |
| 7 | SVD đạt RMSE 0,8721 và MAE 0,6710. User-KNN đạt Precision@10 5,52% và Recall@10 6,89%. Độ phủ cao nhất là 21,77% của Item-KNN. |
| 8 | So sánh 18 cấu hình trên tập xác thực. SVD đạt RMSE kiểm định chéo 0,8585 ± 0,0027. Phân biệt kết quả này với RMSE trên tập kiểm tra. |
| 9 | Trong 15 bảng, `movie_genres` liên kết phim với thể loại. Tôi đối chiếu dữ liệu hai lần, sau khi chuyển sang PostgreSQL và sau khi phục hồi bản sao lưu. Cả hai lần, toàn bộ 142.519 dòng đều khớp với dữ liệu nguồn. |
| 10 | Minh họa danh sách phổ biến, chấm điểm, huấn luyện lại rồi sửa điểm. |
| 11 | Theo Bảng 5.5, MovieRec vượt qua 26/26 ca kiểm thử trên PostgreSQL, gồm 16 ca về API, 5 ca về thuật toán gợi ý, 4 ca về cấu hình và báo cáo, 1 ca về chuyển dữ liệu. Ngoài Bảng 5.5, cả 5 ca JavaScript về sao lưu và khôi phục đều đạt. Khi trình diễn, mở ba bảng kết quả và bốn biểu đồ trên trang quản trị. |
| 12 | Nêu giới hạn ở các phim mới và hướng bổ sung thông tin nội dung. |

[Trình tự demo](DEMO_AND_DEFENSE_QA.md) · [Tạo slide](../../scripts/reports/generate_slides_pdf.py)
