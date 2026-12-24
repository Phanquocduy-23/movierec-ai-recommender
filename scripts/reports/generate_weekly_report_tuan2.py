"""Tuần 2, phân tích dữ liệu và chuẩn bị cho thiết kế."""
from weekly_format import Align, REPO, figure, finish, heading, line, start, table


def build_weekly_report():
    doc = start(2)
    heading(doc, "1. Lựa chọn và khảo sát dữ liệu (G2.1)")
    line(doc, "Để dự đoán sở thích, tôi cần biết mỗi người đã chấm phim nào, bao nhiêu sao và vào thời điểm nào. Điểm tổng hợp của IMDb chỉ cho biết mức đánh giá chung. Tôi chọn MovieLens Latest Small của GroupLens (2018) để thử đủ các cấu hình trên máy cá nhân. Bảng 3.1 trong báo cáo so sánh nguồn này với MovieLens 1M và IMDb.")
    table(doc, "Bảng 2.1 Miền giá trị quan sát trong các tệp gốc", ["Tệp", "Số dòng", "Trường dữ liệu và kết quả kiểm tra"], [
        ["movies.csv", "9.742", "Mã phim từ 1 đến 193.609. Tên dài từ 6 đến 158 ký tự. Năm phát hành từ 1902 đến 2018. Có 19 thể loại và 34 phim chưa phân loại."],
        ["ratings.csv", "100.836", "610 người chấm 9.724 phim. Mỗi người chấm từ 20 đến 2.698 phim. Điểm trung bình là 3,5016 sao."],
        ["links.csv", "9.742", "Mã phim liên kết với IMDb và TMDB. Có 9.734 mã TMDB và 8 dòng thiếu mã."],
        ["tags.csv", "3.683", "Mã người dùng, mã phim, từ khóa và thời điểm gắn nhãn."],
    ], [2.8, 2.3, 10.4], (1,), "Nguồn: GroupLens (2018), thống kê của tác giả ở Bảng 3.2.")
    heading(doc, "1.1 Phân biệt điểm chưa biết và điểm thấp")
    line(doc, "Trong 5.942.620 cặp người dùng và phim, 98,30% ô chưa có điểm. Tôi giữ các ô này ở trạng thái chưa biết. Nếu gán 0 sao, cả điểm trung bình lẫn độ tương đồng đều bị ảnh hưởng.")
    heading(doc, "1.2 Chọn phương pháp gợi ý")
    line(doc, "Trọng số Bayes giúp xếp hạng phim khi thành viên chưa có lịch sử. User-KNN so sánh người dùng, còn Item-KNN so sánh các phim. Biased SVD dùng SciPy để tìm các nhân tố ẩn sau khi trừ trung bình và độ lệch của từng người dùng và từng phim.")
    heading(doc, "2. Phân bố điểm và mức độ tương tác", new_page=True)
    line(doc, "GroupLens ghi nhận các lượt chấm từ 29/03/1996 đến 24/09/2018. Điểm nằm trong khoảng 0,5 đến 5,0 sao, bước 0,5 sao. Hình 2.1 cho thấy người dùng chấm 4,0 sao nhiều nhất.")
    figure(doc, "rating_distribution", "Hình 2.1 Phân bố 100.836 lượt đánh giá theo mức điểm",
           "Nguồn: Kết quả phân tích MovieLens, Hình 5.1 trong báo cáo.", 13.3)
    line(doc, "Hình 2.2 cho thấy một số phim nhận nhiều lượt chấm, trong khi phần lớn phim có ít lượt chấm. Tôi dùng trọng số Bayes để hạn chế ảnh hưởng của những điểm cao ở các phim có ít đánh giá.")
    figure(doc, "long_tail", "Hình 2.2 Số lượt đánh giá theo người dùng và theo phim",
           "Nguồn: Kết quả phân tích MovieLens, Hình 5.2 trong báo cáo.")
    heading(doc, "3. Làm sạch và chia dữ liệu (G2.2)", new_page=True)
    line(doc, "Tôi kiểm tra trường bắt buộc, thang điểm, mã phim, cặp người dùng và phim trùng lặp, cùng thời điểm chấm. Cả 100.836 lượt đều hợp lệ. Tôi giữ 18 phim chưa có lượt chấm trong danh mục.")
    line(doc, "Tôi sắp xếp các lượt chấm của từng người theo thời gian tăng dần. Nếu hai lượt cùng thời điểm, phim có mã nhỏ hơn đứng trước. Ba tập không trùng cặp người dùng và phim.")
    table(doc, "Bảng 2.2 Phân chia dữ liệu theo thời gian", ["Tập", "Số lượt", "Vai trò"], [
        ["Huấn luyện", "70.580", "Học các tham số của mô hình."],
        ["Xác thực", "15.145", "Chọn cấu hình theo RMSE."],
        ["Kiểm tra", "15.111", "Đánh giá sau khi đã chọn cấu hình."],
    ], [3.1, 2.6, 9.8], (1,), "Nguồn: Bảng 2.1 của báo cáo sáu chương.")
    line(doc, "Sau khi chọn cấu hình, tôi gộp hai tập đầu để huấn luyện lại. Tôi đo RMSE và MAE cho các cặp có thể dự đoán. Khi đánh giá 10 phim đầu, tôi dùng ngưỡng 4,0 sao cho Precision@10 và Recall@10. Độ phủ tính trên 8.604 phim có điểm ở hai tập đầu.")
    heading(doc, "4. Sản phẩm của giai đoạn 2")
    table(doc, "Bảng 2.3 Các mốc theo sổ theo dõi của lớp", ["Mã", "Hạn", "Sản phẩm đối chiếu"], [
        ["G2.1", "01/12/2026", "Khảo sát dữ liệu và hai biểu đồ trong Notebook 01."],
        ["G2.2", "05/12/2026", "Nhật ký làm sạch và ba tập dữ liệu theo thời gian."],
        ["G2.3", "10/12/2026", "Đặc trưng phim và mô hình cơ sở ở tuần 3."],
    ], [1.7, 3.0, 10.8])
    line(doc, "Giai đoạn 2 yêu cầu hoàn thành Chương 1–4. Chương 4 trình bày UML và ERD. Phụ lục A mô tả 15 bảng nghiệp vụ trên PostgreSQL 17.11. Phụ lục B liệt kê 37 chỉ mục của các bảng này. Khi huấn luyện, tôi dùng tiền tố ml: và web: để phân biệt người dùng MovieLens với tài khoản website.")
    line(doc, REPO, align=Align.LEFT, single=True)
    return finish(doc, 2)


if __name__ == "__main__":
    print(build_weekly_report())
