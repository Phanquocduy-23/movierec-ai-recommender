"""Tuần 1, khởi động đề tài và khảo sát tài liệu."""
from weekly_format import Align, REPO, finish, heading, line, start, table


def build_tuan1_report():
    doc = start(1)
    heading(doc, "1. Công việc giai đoạn 1")
    table(doc, "Bảng 1.1 Công việc và sản phẩm tuần 1", ["Mã", "Hạn", "Công việc", "Sản phẩm đã hoàn thành"], [
        ["G1.1", "23/11", "Xác định bài toán và phạm vi", "Đề cương và mục tiêu ở Chương 1"],
        ["G1.2", "25/11", "So sánh cách gợi ý phim", "Cơ sở lý luận ở Chương 2"],
        ["G1.3", "26/11", "Khảo sát dữ liệu, thiết lập môi trường", "Danh mục tệp và kho mã nguồn"],
    ], [1.6, 1.8, 5.9, 6.2])
    heading(doc, "1.1 Bài toán gợi ý phim")
    line(doc, "Hai người cùng tìm phim trinh thám có thể thích những bộ phim khác nhau. Nếu chỉ xếp theo độ phổ biến, cả hai nhận cùng một danh sách. Tôi dùng lịch sử chấm điểm để tìm những phim mỗi người có thể thích và chưa đánh giá.")
    line(doc, "Mỗi lượt chấm gồm mã người dùng, mã phim, số sao và thời điểm. Mức điểm hợp lệ từ 0,5 đến 5,0 sao, cách nhau 0,5 sao. Một phim chưa có điểm vẫn là ứng viên để gợi ý.")
    heading(doc, "1.2 Mục tiêu và cách đánh giá")
    line(doc, "Tôi dùng RMSE và MAE để đo chênh lệch giữa điểm dự đoán và điểm thực tế. Với danh sách 10 phim đầu, tôi dùng Precision@10, Recall@10 và độ phủ danh mục. Phim phù hợp là phim người dùng chấm từ 4,0 sao trở lên trong tập kiểm tra.")
    heading(doc, "1.3 Phạm vi website")
    line(doc, "Khách tra cứu phim và xem gợi ý phổ biến. Thành viên chấm điểm, viết bình luận, lưu phim muốn xem và nhận gợi ý theo hồ sơ. Quản trị viên quản lý danh mục, nhập dữ liệu và theo dõi huấn luyện. Bản cập nhật ngày 24/12/2026 bổ sung Top 3 phim theo thể loại và tỷ lệ dự phòng AI trên trang Thống kê.")
    heading(doc, "2. Cơ sở lý luận và các phương pháp so sánh", new_page=True)
    line(doc, "Sarwar và cộng sự (2001) dự đoán sở thích từ những phim tương tự. Koren, Bell và Volinsky (2009) biểu diễn người dùng và phim bằng vectơ nhân tố ẩn. Hai hướng này khai thác cùng một lịch sử đánh giá nhưng tính điểm theo hai cách khác nhau.")
    heading(doc, "2.1 Xếp hạng theo độ phổ biến")
    line(doc, "Tôi dùng trung bình có trọng số Bayes làm mốc so sánh và làm gợi ý cho người chưa chấm phim. Điểm xếp hạng của một phim được tính theo công thức (2.2) trong báo cáo.")
    line(doc, "WR = (v × R + m × C) / (v + m)", align=Align.CENTER)
    line(doc, "Trong đó v là số lượt chấm, R là điểm trung bình của phim, C là điểm trung bình chung của tập huấn luyện và m là trọng số của C. Khi v nhỏ, WR gần với C hơn. Cách tính này hạn chế việc một phim đứng đầu chỉ nhờ vài lượt chấm cao.")
    heading(doc, "2.2 Lọc cộng tác theo người dùng và theo phim")
    line(doc, "User-KNN tìm những người có cách chấm tương tự. Item-KNN tìm những phim gần với phim cần dự đoán trong lịch sử của chính người đang xem. Cả hai trừ điểm trung bình của người chấm trước khi tính độ tương đồng cosin.")
    line(doc, "Tôi dùng User-KNN để đối chứng trong thực nghiệm. Trên website, Item-KNN có thể sử dụng điểm vừa thay đổi của thành viên trong khi mô hình phân rã ma trận vẫn dùng hồ sơ cũ.")
    heading(doc, "2.3 Phân rã ma trận có xét độ lệch")
    line(doc, "Biased SVD cộng điểm trung bình chung, độ lệch của người dùng, độ lệch của phim và tích vô hướng của hai vectơ nhân tố ẩn. Công thức (2.7) trong báo cáo trình bày bốn thành phần của điểm dự đoán.")
    line(doc, "Tôi dùng hàm svds của SciPy để phân rã ma trận phần dư sau khi trừ trung bình và hai độ lệch. Mục 2.2.4 của bản sáu chương giải thích cách cài đặt và giới hạn số vòng lặp.")
    heading(doc, "3. Nguồn dữ liệu và môi trường phát triển", new_page=True)
    line(doc, "Harper và Konstan (2015) mô tả quá trình thu thập dữ liệu MovieLens. Tôi chọn bản Latest Small vì có lịch sử chấm điểm của từng người. Trong 9.742 phim, 9.724 phim có ít nhất một đánh giá. Tôi giữ 18 phim còn lại trong danh mục tra cứu.")
    table(doc, "Bảng 1.2 Bốn tệp của MovieLens Latest Small", ["Tệp", "Số dòng", "Dữ liệu và mục đích sử dụng"], [
        ["movies.csv", "9.742", "Mã phim, tên và thể loại. Có 19 thể loại và 34 phim chưa phân loại."],
        ["ratings.csv", "100.836", "Mã của 610 người dùng, mã phim, điểm và thời điểm chấm để chia tập và huấn luyện."],
        ["links.csv", "9.742", "Mã liên kết IMDb và TMDB. Có 8 dòng thiếu mã TMDB."],
        ["tags.csv", "3.683", "Nhãn phim do người dùng gắn. Mô hình học từ điểm đánh giá."],
    ], [2.8, 2.3, 10.4], (1,), "Nguồn: GroupLens (2018), MovieLens Latest Small.")
    heading(doc, "3.1 Môi trường thực nghiệm và website")
    line(doc, "Tôi dùng Python, Pandas, NumPy, SciPy và scikit-learn để xử lý dữ liệu và huấn luyện. Hai notebook Jupyter lưu quy trình thực nghiệm, Matplotlib vẽ biểu đồ.")
    line(doc, "Cấu hình hiện tại của MovieRec gồm React, FastAPI và PostgreSQL 17.11. SQLAlchemy truy cập dữ liệu, Alembic quản lý lược đồ. Máy chủ xác thực bằng JWT và phân quyền theo vai trò.")
    line(doc, REPO, align=Align.LEFT, single=True)
    heading(doc, "TÀI LIỆU THAM KHẢO")
    for ref in (
        "GroupLens (2018), MovieLens Latest Small Dataset, University of Minnesota, bản phát hành ngày 26/09/2018.",
        "Harper F. M. and Konstan J. A. (2015), “The MovieLens datasets: History and context”, ACM Transactions on Interactive Intelligent Systems, 5(4), pp. 1–19.",
        "Koren Y., Bell R. and Volinsky C. (2009), “Matrix factorization techniques for recommender systems”, Computer, 42(8), pp. 30–37.",
        "Sarwar B., Karypis G., Konstan J. and Riedl J. (2001), “Item-based collaborative filtering recommendation algorithms”, Proceedings of WWW ’01, pp. 285–295.",
        "SciPy (không năm), scipy.sparse.linalg.svds, docs.scipy.org.",
    ):
        line(doc, ref, align=Align.LEFT, single=True)
    return finish(doc, 1)


if __name__ == "__main__":
    print(build_tuan1_report())
