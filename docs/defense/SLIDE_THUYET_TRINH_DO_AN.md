# Ghi chú thuyết trình MovieRec

[Slide PDF](../Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) dùng cùng nguồn số liệu với [báo cáo sáu chương](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx).

| Trang | Nội dung và điểm cần giải thích |
|---|---|
| 1–2 | Phân biệt dự đoán số sao với việc chọn mười phim phù hợp. |
| 3–4 | Mô tả React, FastAPI và dữ liệu. Chia theo thời gian riêng của từng người dùng để đánh giá trên các lượt chấm sau. |
| 5–6 | So sánh mốc Bayes, User-KNN và Item-KNN. Giải thích cách loại độ lệch và phân rã ma trận phần dư bằng SciPy. |
| 7 | SVD đạt RMSE 0,8721 và MAE 0,6710. User-KNN đạt Precision@10 5,52% và Recall@10 6,89%. Độ phủ cao nhất là 21,77% của Item-KNN. |
| 8 | SVD đạt RMSE kiểm định chéo 0,8585 ± 0,0027. Phân biệt kết quả này với RMSE trên tập kiểm tra. |
| 9 | Giải thích 15 bảng và vai trò của movie_genres. |
| 10–11 | Minh họa danh sách phổ biến, chấm điểm, huấn luyện lại rồi sửa điểm. Mở cả ba bảng kết quả và bốn biểu đồ trên trang quản trị. |
| 12 | Nêu giới hạn ở các phim mới và hướng bổ sung thông tin nội dung. |

[Trình tự demo](DEMO_AND_DEFENSE_QA.md) · [Tạo slide](../../scripts/reports/generate_slides_pdf.py)
