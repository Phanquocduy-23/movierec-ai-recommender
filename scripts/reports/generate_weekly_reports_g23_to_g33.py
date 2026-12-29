"""Báo cáo tuần 3–6, lấy kết quả từ cùng lần chạy với Chương 5."""
from report_data import baseline_rows, chapter5, js_score, test_rows, tuning_rows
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
    line(doc, "Hạn G2.3 là ngày 10/12/2026. Chương 1–3 trình bày bài toán, phương pháp và dữ liệu. Chương 4 mô tả các tác nhân, ca sử dụng, kiến trúc và thiết kế cơ sở dữ liệu.")
    heading(doc, "3.1 Ca sử dụng nhận gợi ý")
    line(doc, "Tôi mô tả 11 ca sử dụng cho khách, thành viên và quản trị viên. Trong UC06, hệ thống chọn phương pháp gợi ý, loại phim đã chấm và giải thích từng đề xuất. Nếu thiếu láng giềng, hệ thống có thể bổ sung phim phổ biến.")
    figure(doc, "use_case_recommendations", "Hình 3.1 Ca sử dụng nhận gợi ý phim (UC06)",
           "Nguồn: Hình D.4 trong báo cáo sáu chương.", 13.8)
    heading(doc, "3.2 Thiết kế cơ sở dữ liệu")
    line(doc, "Hai ERD ở Hình 4.15 và 4.16 dùng chung users và movies. Hình 4.17 thể hiện 15 bảng nghiệp vụ trên PostgreSQL 17.11 với 105 cột và 15 khóa ngoại.")
    line(doc, "PostgreSQL tạo 23 chỉ mục cho 15 khóa chính và 8 ràng buộc UNIQUE. Trong 14 chỉ mục khai báo riêng, 3 chỉ mục bảo đảm email, tên đăng nhập và mã MovieLens của phim là duy nhất.")
    line(doc, "Tệp SQL ở Phụ lục C, SQLAlchemy và Alembic đều tạo 37 chỉ mục và 30 giá trị mặc định tường minh. Trong đó, 11 giá trị mặc định ghi thời gian theo UTC. Mục 4.3.3 minh họa quá trình chuẩn hóa từ 1NF đến 3NF.")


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
    tables, _ = chapter5()
    heading(doc, "4. Phân bố sai số của bốn phương pháp", new_page=True)
    line(doc, "Ngày 24/12/2026, tôi đối chiếu lại kết quả của tuần 4 với Bảng 5.12 trong báo cáo sáu chương. Tôi giữ nguyên ba tập dữ liệu và các tham số của lần chạy 20261128-225013. RMSE và MAE tính lại cho cả bốn phương pháp đều khớp Bảng 4.1 đến bốn chữ số thập phân.")
    line(doc, "Tôi lấy điểm dự đoán trừ điểm người dùng đã chấm. Độ lệch trung bình dương cho biết mô hình dự đoán cao hơn thực tế khi xét trên toàn tập. Để đếm số lượt sai ở từng mức, tôi dùng giá trị tuyệt đối của chênh lệch này.")
    table(doc, "Bảng 4.2 Số lượt theo mức sai số trên 13.875 cặp người dùng và phim",
          tables[12][0], tables[12][1:], [3.2, 2.4, 2.4, 2.9, 2.3, 2.3], range(1, 6),
          "Nguồn: Bảng 5.12 trong báo cáo sáu chương, dữ liệu MovieLens Latest Small.")
    line(doc, "Ba cột từ “Tối đa 0,5 sao” đến “Trên 1 sao” cộng lại bằng 13.875 lượt ở mỗi dòng. Cột cuối cho biết trong nhóm sai trên 1 sao có bao nhiêu lượt sai trên 2 sao.")
    heading(doc, "5. Mức cải thiện so với phương pháp phổ biến")
    line(doc, "Biased SVD dự đoán lệch không quá 1 sao ở 10.799 lượt, chiếm 77,83%. So với cách tính theo trọng số Bayes, số lượt sai trên 1 sao giảm từ 3.867 xuống 3.076, tức giảm 791 lượt. Số lượt sai trên 2 sao giảm từ 694 xuống 438.")
    line(doc, "Độ lệch trung bình của SVD chỉ là −0,0001 sao, trong khi MAE là 0,6710 sao. Khi lấy trung bình có dấu, các dự đoán quá cao và quá thấp có thể bù trừ cho nhau. Vì vậy, tôi phân tích riêng các nhóm điểm thực tế trong báo cáo tuần 5.")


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
    tables, _ = chapter5()
    heading(doc, "3. Phân tích sai số của Biased SVD theo điểm thực tế", new_page=True)
    line(doc, "Tôi chia 13.875 lượt kiểm tra đủ điều kiện thành ba nhóm theo điểm người xem đã chấm. Cột cuối của Bảng 5.2 tính tỷ lệ sai trên 1 sao trong từng nhóm.")
    table(doc, "Bảng 5.2 Sai số của Biased SVD theo điểm người xem đã chấm",
          tables[13][0], tables[13][1:], [2.4, 1.7, 2.35, 1.95, 1.95, 3.25, 1.9], range(1, 7),
          "Nguồn: Bảng 5.13 trong báo cáo sáu chương, tập kiểm tra MovieLens.")
    line(doc, "Ở nhóm 0,5–2,0 sao, SVD dự đoán cao hơn điểm thật trung bình 1,3901 sao. Nhóm này chiếm 13,89% số lượt kiểm tra đủ điều kiện nhưng có tới 374 trong 438 lượt sai trên 2 sao (85,39%). Ở nhóm 4,0–5,0 sao, SVD dự đoán thấp hơn trung bình 0,5979 sao.")
    line(doc, "Theo Bảng 5.14 của báo cáo sáu chương, MAE không giảm đều theo số lượt chấm của phim trong hai tập đầu. MAE lần lượt là 0,6841 sao ở nhóm 1–9 lượt, 0,6626 sao ở nhóm 10–49 lượt và 0,6699 sao ở nhóm từ 50 lượt trở lên.")
    heading(doc, "4. Vì sao dự đoán đúng điểm vẫn có thể bỏ sót phim?")
    table(doc, "Bảng 5.3 Ba dự đoán của SVD và thứ hạng sau khi loại phim đã chấm",
          tables[15][0], tables[15][1:], [2.2, 5.0, 2.1, 2.25, 2.25, 1.7], (0, 2, 3, 4, 5),
          "Nguồn: Bảng 5.15 trong báo cáo sáu chương, lần chạy 20261128-225013.")
    line(doc, "Với người dùng 43, SVD dự đoán đúng 5,0 sao cho Bonnie and Clyde. Sau khi giới hạn điểm tối đa ở 5,0, có 333 phim bằng điểm. Thuật toán giữ thứ tự ban đầu giữa các phim này nên phim đứng thứ 43, ngoài 10 vị trí đầu.")
    line(doc, "Trong 2.897 lượt đạt từ 4 sao mà SVD dự đoán lệch tối đa 0,5 sao, có 2.793 lượt nằm ngoài 10 vị trí đầu. Tôi dự kiến so sánh Recall@10 trước và sau khi dùng điểm gốc để phân hạng các phim bằng điểm.")


def integration(doc):
    heading(doc, "1. Tích hợp mô hình vào website (G3.3)")
    line(doc, "React gửi điểm qua REST API của FastAPI và nhận phản hồi JSON. Máy chủ dùng SQLAlchemy để lưu điểm vào bảng ratings trên PostgreSQL 17.11. Bảng dataset_ratings lưu riêng điểm MovieLens (Hình 6.1).")
    figure(doc, "architecture_diagram", "Hình 6.1 Sơ đồ thành phần của MovieRec",
           "Nguồn: Hình 4.5 trong báo cáo sáu chương.", 13.3)
    heading(doc, "2. Kiểm tra cách chọn gợi ý tự động")
    table(doc, "Bảng 6.1 Phương pháp gợi ý theo trạng thái hồ sơ",
          ["Tình huống", "Phương pháp", "Lý do"], [
              ["Chưa chấm phim", "Phổ biến", "Chưa có dữ liệu về sở thích."],
              ["Vừa chấm lần đầu", "Item-KNN", "Hồ sơ mới chưa có trong SVD."],
              ["Đã huấn luyện lại", "Biased SVD", "Phiên bản đang chạy đã học hồ sơ."],
              ["Sửa một điểm", "Item-KNN", "Hồ sơ thay đổi sau lần huấn luyện."],
          ], [4.3, 3.0, 8.2], credit="Nguồn: Hình 4.2 và Hình 4.10 trong báo cáo sáu chương.")
    tables, updated = chapter5()
    results = tables[5]
    heading(doc, "3. Kiểm thử các chức năng đã tích hợp", new_page=True)
    line(doc, f"Ngày {updated}, MovieRec đạt {results[-1][-1]} ca pytest trên PostgreSQL 17.11 và {js_score()} ca JavaScript về sao lưu và khôi phục hồ sơ. Bảng 6.2 tổng hợp các ca Python trong tổng số 39 ca tự động.")
    table(doc, "Bảng 6.2 Kết quả kiểm thử tự động theo nhóm",
          results[0], results[1:],
          [3.5, 9.6, 2.4], (2,), "Nguồn: Bảng 5.5 trong báo cáo sáu chương.")
    line(doc, "TC01–TC16 kiểm tra API, TC17 kiểm tra chuyển dữ liệu, TC18–TC22 kiểm tra thuật toán và TC23–TC26 kiểm tra cấu hình, báo cáo. TC27–TC34 kiểm tra phiên và tệp ZIP (Bảng G.1). JS01–JS05 kiểm tra hồ sơ trên trình duyệt.")
    line(doc, "TC09 kiểm tra trường hợp chưa có mô hình hoạt động. Tài khoản mới nhận 10 phim phổ biến. Khi có đủ dữ liệu, Item-KNN có thể nêu hai phim tương tự mà thành viên đã chấm từ 3,5 sao. TC16 kiểm tra việc ẩn phim và ghi đúng nguồn của các gợi ý bổ sung.")
    heading(doc, "4. Đối chiếu dữ liệu và kết quả trên website")
    line(doc, "Tôi đối chiếu ba bảng kết quả và bốn biểu đồ trên trang quản trị với lần chạy 20261128-225013. Phần phân tích lỗi ở mục 5.4 của báo cáo sáu chương dùng 13.875 lượt chấm MovieLens đủ điều kiện. Các điểm nhập trực tiếp trên website chỉ phục vụ thử nghiệm tích hợp.")
    line(doc, "Lần chuyển dữ liệu ban đầu có 142.519 dòng. Bản G4.3 cài mới có 142.436 dòng trên 15 bảng trước khi dùng web. Mỗi bản phục hồi đều khớp với nguồn tương ứng (mục 5.2.2 và Phụ lục G).")
    line(doc, "Trên Chrome, tôi nhập và xuất lại 201 đánh giá, 101 phim muốn xem và một phim vừa xem. Hệ thống báo một mã phim không tồn tại, bỏ qua một mục trùng và một mục sai.")
    heading(doc, "5. Các ca kiểm thử tiêu biểu", new_page=True)
    line(doc, "Bảng 6.3 minh họa cách kiểm tra việc sửa điểm, chọn mô hình, tính sai số và khôi phục hồ sơ. Mã từng ca trùng với mã trong Chương 5.")
    cases = {row[0]: row for n in range(6, 12) for row in tables[n][1:]}
    table(doc, "Bảng 6.3 Dữ liệu thử và kết quả đối chiếu trên MovieRec",
          tables[7][0], [cases[k] for k in ("TC07", "TC10", "TC18", "JS01")],
          [1.54, 4.36, 3.65, 4.45, 1.5], credit="Nguồn: Bảng 5.7, 5.9 và 5.11 trong báo cáo sáu chương.")
    line(doc, "JS01 dùng 401 đánh giá để kiểm tra việc đọc sang trang thứ ba. Lần thử trực tiếp trên Chrome dùng 201 đánh giá và được thống kê riêng.")
    line(doc, "TC07 kiểm tra việc sửa điểm từ 4,0 xuống 2,5 sao. Trong lần thử riêng trên Inception, tôi chấm 4,0 rồi 2,5 và 5,0 sao trước khi xóa điểm. Sáu truy vấn SQL ngày 24/12/2026 xác nhận 37 chỉ mục và đối chiếu số lượt, tổng điểm sau mỗi thao tác (Phụ lục F.1–F.4).")
    heading(doc, "6. Top 3 phim theo thể loại trên trang Thống kê", new_page=True)
    line(doc, "Phim đang hiển thị cần ít nhất 50 lượt chấm từ MovieLens và web để được xếp hạng. SQL và API cho cùng 56 vị trí thuộc 19 thể loại. Riêng nhóm phim tài liệu (Documentary) chỉ có hai phim đủ điều kiện.")
    table(doc, "Bảng 6.4 Ba phim hành động có điểm trung bình cao nhất trên MovieRec",
          ["Hạng", "Tên phim", "Số lượt chấm", "Điểm trung bình"], [
              ["1", "Fight Club", "220", "4,277"],
              ["2", "The Dark Knight", "149", "4,238"],
              ["3", "The Princess Bride", "143", "4,238"],
          ], [1.6, 7.0, 3.2, 3.7], (0, 2, 3),
          "Nguồn: Phụ lục F.6 của báo cáo sáu chương, thể loại Action, ngày 24/12/2026.")
    line(doc, "Hệ thống xếp theo điểm trung bình trước khi làm tròn. Nếu bằng điểm, phim có nhiều lượt chấm hơn đứng trước, tiếp theo là phim có mã nhỏ hơn.")
    heading(doc, "7. Tỷ lệ dự phòng AI")
    line(doc, "Tôi chia số lượt có cờ fallback = true cho tổng số yêu cầu gợi ý, kể cả của khách. Khi nhật ký trống, trang hiển thị “Chưa có dữ liệu”.")
    table(doc, "Bảng 6.5 Kết quả phục vụ bốn yêu cầu gợi ý trên MovieRec",
          ["Tài khoản", "Yêu cầu", "Phương pháp phục vụ", "Dự phòng"], [
              ["demo_new", "Tự động", "Phổ biến", "Có"],
              ["demo_action", "Tự động", "Biased SVD", "Không"],
              ["demo_romance", "Biased SVD", "Biased SVD", "Không"],
              ["demo_action", "Phổ biến", "Phổ biến", "Không"],
          ], [3.8, 3.5, 5.4, 2.8], credit="Nguồn: Nhật ký MovieRec ngày 24/12/2026, đối chiếu Phụ lục F.5 của báo cáo sáu chương.")
    line(doc, "Ngày 24/12, chỉ demo_new cần dự phòng (1/4 lượt, 25%). Video G4.3 ngày 27/12 ghi nhận 17/35 lượt (48,57%). Hai phiên có số yêu cầu và lịch sử chấm khác nhau. Mục 5.4 đánh giá riêng sai số dự đoán.")
    heading(doc, "8. Kế hoạch nộp và chỉnh sửa")
    line(doc, "Giai đoạn 2 yêu cầu hoàn thành Chương 1–4. Hạn nộp kết quả và đánh giá ở Chương 5 là 31/12/2026. Hạn nộp báo cáo là 04/01/2027. Đợt chấm và chỉnh sửa diễn ra từ 04/01/2027 đến 11/01/2027.")


def build(week):
    doc = start(week)
    {3: features, 4: training, 5: tuning, 6: integration}[week](doc)
    return finish(doc, week)


if __name__ == "__main__":
    for number in range(3, 7):
        print(build(number))
