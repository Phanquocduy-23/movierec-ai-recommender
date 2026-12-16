"""Báo cáo tuần 3–6, lấy kết quả từ cùng lần chạy với Chương 5."""
from report_data import baseline_rows, postgres_table, test_rows, tuning_rows
from weekly_format import figure, finish, heading, line, start, table


def features(doc):
    heading(doc, "1. Đặc trưng phim và mô hình cơ sở (G2.3)")
    line(doc, "Tôi tạo 26 trường mô tả cho mỗi phim trong danh mục 9.742 phim, gồm 4 trường thông tin danh mục, 3 thống kê điểm và 19 chỉ báo thể loại. Mã phim chỉ dùng để liên kết dữ liệu.")
    line(doc, "Ví dụ, Toy Story (1995) có 209 lượt chấm trên hai tập đầu. Điểm trung bình là 3,9211 sao. Với m = 10, điểm có trọng số là 3,9023 sao. Tôi giữ m = 10 trong tệp đặc trưng để khảo sát như ở Bảng 3.3.")
    line(doc, "Tôi trích vectơ 25 chiều cho 610 người và 8.604 phim để khảo sát đặc trưng ẩn. Mô hình Biased SVD được chọn qua thực nghiệm ở Chương 5 dùng 15 nhân tố.")
    heading(doc, "2. Chọn trọng số Bayes")
    line(doc, "Tôi thử m bằng 5, 10, 25 và 50. Khi m tăng, điểm của phim ít lượt chấm tiến gần hơn đến trung bình chung. Bảng 3.1 so sánh hai cấu hình có RMSE xác thực thấp nhất.")
    table(doc, "Bảng 3.1 Kết quả của mô hình cơ sở với m = 5 và m = 10",
          ["Tập dữ liệu", "m", "RMSE", "MAE", "Precision@10", "Recall@10"],
          baseline_rows(), [2.8, 1.1, 2.5, 2.4, 3.5, 3.2], range(1, 6),
          "Nguồn: Kết quả thử bốn trọng số Bayes trên MovieLens Latest Small.")
    line(doc, "Tôi chọn m = 5 vì RMSE xác thực thấp nhất, đạt 0,9688. Với m = 10, Precision@10 và Recall@10 cao hơn. Sự khác biệt này cho thấy cấu hình dự đoán điểm sát nhất chưa chắc tìm được nhiều phim phù hợp nhất.")
    heading(doc, "3. Kết quả giai đoạn 2 trong Chương 1–4", new_page=True)
    line(doc, "Mốc G2.3 theo lịch lớp là ngày 10/12/2026. Trong bản cập nhật ngày 16/12/2026, Chương 1 xác định bài toán và phạm vi, Chương 2 nêu cơ sở lý luận và cách cài đặt. Chương 3 trình bày cách xử lý dữ liệu, Chương 4 mô tả thiết kế hệ thống.")
    heading(doc, "3.1 Ca sử dụng nhận gợi ý")
    line(doc, "Tôi mô tả 11 ca sử dụng cho khách, thành viên và quản trị viên. Trong UC06, hệ thống chọn phương pháp gợi ý, loại phim đã chấm và giải thích từng đề xuất. Nếu thiếu láng giềng, hệ thống có thể bổ sung phim phổ biến.")
    figure(doc, "use_case_recommendations", "Hình 3.1 Ca sử dụng nhận gợi ý phim (UC06)",
           "Nguồn: Hình 4.5 trong báo cáo sáu chương.", 13.8)
    heading(doc, "3.2 Thiết kế cơ sở dữ liệu")
    line(doc, "Hai sơ đồ ERD ở Hình 4.12 và 4.13 dùng chung bảng users và movies. PostgreSQL 17.11 có 15 bảng, 105 cột và 15 khóa ngoại. Bảng 4.3 tổng hợp các khóa, còn các bảng từ 4.4 đến 4.18 mô tả từng cột.")
    line(doc, "Ví dụ, cặp mã tài khoản và mã phim là duy nhất trong ratings. Khi thành viên sửa điểm, hệ thống cập nhật dòng hiện có. Bảng dataset_ratings lưu riêng các lượt chấm từ MovieLens.")


def training(doc):
    heading(doc, "1. Huấn luyện bốn phương pháp gợi ý (G3.1)")
    line(doc, "Tôi dùng 70.580 lượt chấm để huấn luyện và 15.145 lượt để chọn tham số. Sau đó, tôi gộp hai tập này để huấn luyện lại bốn mô hình trên 85.725 lượt của 610 người dùng và 8.604 phim.")
    heading(doc, "2. Kết quả trên tập kiểm tra")
    table(doc, "Bảng 4.1 Sai số dự đoán và hiệu quả xếp hạng trên MovieLens",
          ["Phương pháp", "RMSE", "MAE", "Precision@10", "Recall@10", "Độ phủ"],
          test_rows(), [3.1, 2.0, 2.0, 3.35, 2.85, 2.2], range(1, 6),
          "Nguồn: Bảng 5.1 trong báo cáo sáu chương, lần chạy 20261128-225013.")
    line(doc, "Trong 15.111 lượt kiểm tra, 1.236 lượt thuộc các phim chưa xuất hiện ở hai tập đầu. Tôi tính RMSE và MAE trên 13.875 lượt còn lại. Biased SVD có sai số thấp nhất với RMSE 0,8721 và MAE 0,6710.")
    line(doc, "Tôi đánh giá 10 vị trí đầu cho 582 người có ít nhất một phim đạt từ 4,0 sao trong tập kiểm tra. User-KNN đạt Precision@10 và Recall@10 cao nhất. Item-KNN có độ phủ lớn nhất, đạt 21,77% trên 8.604 phim.")
    heading(doc, "3. Kiểm tra cấu hình")
    line(doc, "Notebook 02 lưu bốn mô hình cùng tham số đã chọn. Ở G3.2, tôi dùng kiểm định chéo để xem sai số thay đổi thế nào khi chia lại dữ liệu.")


def tuning(doc):
    heading(doc, "1. Tinh chỉnh tham số và kiểm định chéo (G3.2)")
    line(doc, "Tôi so sánh 18 cấu hình theo RMSE xác thực. Trọng số Bayes có m = 5. User-KNN dùng 40 láng giềng và Item-KNN dùng 60. Cả hai cùng dùng hệ số co bằng 2.")
    line(doc, "Biased SVD dùng 15 nhân tố ẩn và hệ số điều chuẩn 0,02. Với n_epochs = 20, chương trình cập nhật độ lệch trong 10 vòng rồi phân rã ma trận phần dư bằng hàm svds của SciPy với giới hạn 60 lần lặp (mục 2.2.4).")
    heading(doc, "2. So sánh sai số trước và sau tối ưu")
    table(doc, "Bảng 5.1 RMSE trên tập kiểm tra và kết quả kiểm định chéo",
          ["Phương pháp", "RMSE trước", "RMSE sau", "Mức giảm", "RMSE kiểm định chéo"],
          tuning_rows(), [3.1, 2.45, 2.35, 2.4, 5.2], range(1, 5),
          "Nguồn: Bảng 5.2 và Bảng 5.3 trong báo cáo sáu chương.")
    line(doc, "Hai cột đầu sau tên mô hình ghi RMSE trên tập kiểm tra. Tôi chia 85.725 lượt chấm của hai tập đầu thành ba phần để kiểm định chéo. Cột cuối ghi trung bình và độ lệch chuẩn qua ba lượt kiểm định.")
    line(doc, "Item-KNN giảm RMSE nhiều nhất theo tỷ lệ, đạt 6,08%. Với Biased SVD, RMSE giảm 0,23% nhưng chênh lệch giữa sai số kiểm tra và huấn luyện giảm từ 0,3992 xuống 0,1729, tương ứng 56,7%.")


def integration(doc):
    heading(doc, "1. Tích hợp mô hình vào website (G3.3)")
    line(doc, "React gửi điểm đến FastAPI. Máy chủ dùng SQLAlchemy để lưu điểm vào PostgreSQL 17.11. Bảng ratings lưu điểm của thành viên, còn dataset_ratings lưu điểm MovieLens. Hình 6.1 mô tả cách máy chủ nạp mô hình.")
    figure(doc, "architecture_diagram", "Hình 6.1 Kiến trúc website và kho mô hình",
           "Nguồn: Hình 4.9 trong báo cáo sáu chương.", 13.3)
    heading(doc, "2. Kiểm tra cách chọn gợi ý tự động")
    table(doc, "Bảng 6.1 Phương pháp gợi ý theo trạng thái hồ sơ",
          ["Tình huống", "Phương pháp", "Lý do"], [
              ["Chưa chấm phim", "Phổ biến", "Chưa có dữ liệu về sở thích."],
              ["Vừa chấm lần đầu", "Item-KNN", "Hồ sơ mới chưa có trong SVD."],
              ["Đã huấn luyện lại", "Biased SVD", "Phiên bản đang chạy đã học hồ sơ."],
              ["Sửa một điểm", "Item-KNN", "Hồ sơ thay đổi sau lần huấn luyện."],
          ], [4.3, 3.0, 8.2], credit="Nguồn: Hình 4.6 và Hình 4.7 trong báo cáo sáu chương.")
    line(doc, "Nếu chưa có mô hình hoạt động, website trả phim phổ biến. Khi có đủ dữ liệu, Item-KNN nêu tối đa hai phim tương tự mà thành viên đã chấm từ 3,5 sao. Phim bổ sung theo độ phổ biến có lời giải thích riêng.")
    heading(doc, "3. Kết quả kiểm thử ngày 16/12/2026", new_page=True)
    results = postgres_table().rows
    line(doc, f"MovieRec đạt {results[-1].cells[-1].text} ca pytest trên PostgreSQL 17.11 (Bảng 5.5). Bộ kiểm thử sao lưu và khôi phục trên giao diện đạt 5/5 ca JavaScript, tính riêng với pytest.")
    table(doc, "Bảng 6.2 Kết quả kiểm thử tự động theo nhóm",
          [cell.text for cell in results[0].cells],
          [[cell.text for cell in row.cells] for row in results[1:]],
          [3.5, 9.6, 2.4], (2,), "Nguồn: Bảng 5.5 trong báo cáo sáu chương.")
    line(doc, "Trang quản trị trình bày ba bảng kết quả và bốn biểu đồ. Tôi đối chiếu số liệu với lần chạy đầy đủ 20261128-225013 trong Chương 5.")
    line(doc, "Sau khi chuyển dữ liệu và sau khi phục hồi bản sao lưu, cả 142.519 dòng trong 15 bảng đều khớp với nguồn. Trong đó có 100.836 lượt chấm MovieLens và 38 lượt trên web, gồm 20 lượt kèm bình luận.")
    line(doc, "Trên Chrome, tôi nhập và xuất lại 201 đánh giá, 101 phim muốn xem và một phim vừa xem. Hệ thống báo một mã phim không tồn tại, bỏ qua một mục trùng và một mục sai.")
    heading(doc, "4. Kế hoạch nộp và chỉnh sửa")
    line(doc, "Giai đoạn 2 yêu cầu hoàn thành Chương 1–4. Hạn hoàn thành giai đoạn 3 và nộp phần kết quả, đánh giá ở Chương 5 là ngày 31/12/2026.")
    line(doc, "Theo lịch điều chỉnh, hạn nộp báo cáo là ngày 04/01/2027. Thời gian chấm và chỉnh sửa từ ngày 04/01/2027 đến ngày 11/01/2027. Trước khi nộp, tôi sẽ rà lại sổ tiến độ của lớp từ giai đoạn 1.")


def build(week):
    doc = start(week)
    {3: features, 4: training, 5: tuning, 6: integration}[week](doc)
    return finish(doc, week)


if __name__ == "__main__":
    for number in range(3, 7):
        print(build(number))
