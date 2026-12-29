"""Tuần 1, khởi động đề tài và khảo sát tài liệu."""
from copy import deepcopy

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm

from report_data import FULL
from weekly_format import Align, REPO, finish, heading, line, start, table


def add_references(doc):
    """Dùng các mục đã trích ở tuần 1, giữ liên kết và chữ nghiêng của bản đầy đủ."""
    book = Document(FULL)
    authors = ("GroupLens (2018),", "Harper F. M.", "Koren Y.", "Sarwar B.", "SciPy (không năm),")
    refs = book.paragraphs
    start = next(i for i, p in enumerate(refs) if p.text == "TÀI LIỆU THAM KHẢO")
    for author in authors:
        ref, = (p for p in refs[start + 1:] if p.text.startswith(author))
        target = line(doc, "", align=Align.LEFT, single=True)
        target.paragraph_format.left_indent = Cm(1)
        target.paragraph_format.first_line_indent = Cm(-1)
        for part in ref._p.xpath("./w:r | ./w:hyperlink"):
            element = deepcopy(part)
            if element.get(qn("r:id")):
                rel = book.part.rels[element.get(qn("r:id"))]
                link = doc.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
                element.set(qn("r:id"), link)
            target._p.append(element)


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
    line(doc, "Sarwar và cộng sự (2001) dự đoán sở thích từ những phim tương tự. Koren và cộng sự (2009) biểu diễn người dùng và phim bằng vectơ nhân tố ẩn. Hai hướng này khai thác cùng một lịch sử đánh giá nhưng tính điểm theo hai cách khác nhau.")
    heading(doc, "2.1 Xếp hạng theo độ phổ biến")
    line(doc, "Tôi dùng điểm xếp hạng có trọng số (WR) theo phương pháp Bayes để làm mốc so sánh và gợi ý cho người chưa chấm phim. Công thức (2.2) trong báo cáo cho biết cách tính điểm này.")
    line(doc, "WR = (v × R + m × C) / (v + m)", align=Align.CENTER)
    line(doc, "Trong đó v là số lượt chấm, R là điểm trung bình của phim, C là điểm trung bình chung của tập huấn luyện và m là trọng số của C. Khi v nhỏ, WR gần với C hơn. Cách tính này hạn chế việc một phim đứng đầu chỉ nhờ vài lượt chấm cao.")
    heading(doc, "2.2 Lọc cộng tác theo người dùng và theo phim")
    line(doc, "User-KNN tìm những người có cách chấm tương tự. Item-KNN tìm những phim gần với phim cần dự đoán trong lịch sử của chính người đang xem. Cả hai trừ điểm trung bình của người chấm trước khi tính độ tương đồng cosin.")
    line(doc, "Tôi dùng User-KNN để đối chứng trong thực nghiệm. Trên website, Item-KNN có thể sử dụng điểm vừa thay đổi của thành viên trong khi mô hình phân rã ma trận vẫn dùng hồ sơ cũ.")
    heading(doc, "2.3 Phân rã ma trận có xét độ lệch")
    line(doc, "Biased SVD cộng điểm trung bình chung, độ lệch của người dùng, độ lệch của phim và tích vô hướng của hai vectơ nhân tố ẩn. Công thức (2.7) trong báo cáo trình bày bốn thành phần của điểm dự đoán.")
    line(doc, "Tôi phân rã ma trận phần dư bằng hàm svds (SciPy, không năm). Mục 2.2.4 của bản sáu chương giải thích cách cài đặt và giới hạn số vòng lặp.")
    heading(doc, "3. Nguồn dữ liệu và môi trường phát triển")
    line(doc, "Harper và Konstan (2015) mô tả quá trình thu thập dữ liệu MovieLens. Tôi chọn bản Latest Small vì có lịch sử chấm điểm của từng người. Trong 9.742 phim, 9.724 phim có ít nhất một đánh giá. Tôi giữ 18 phim còn lại trong danh mục tra cứu.")
    heading(doc, "3.1 Dữ liệu đầu vào", new_page=True)
    table(doc, "Bảng 1.2 Bốn tệp của MovieLens Latest Small", ["Tệp", "Số dòng", "Dữ liệu và mục đích sử dụng"], [
        ["movies.csv", "9.742", "Mã phim, tên và thể loại. Có 19 thể loại và 34 phim chưa phân loại."],
        ["ratings.csv", "100.836", "Mã của 610 người dùng, mã phim, điểm và thời điểm chấm để chia tập và huấn luyện."],
        ["links.csv", "9.742", "Mã liên kết IMDb và TMDB. Có 8 dòng thiếu mã TMDB."],
        ["tags.csv", "3.683", "Nhãn phim do người dùng gắn. Mô hình học từ điểm đánh giá."],
    ], [2.8, 2.3, 10.4], (1,), "Nguồn: GroupLens (2018), MovieLens Latest Small.")
    heading(doc, "3.2 Môi trường thực nghiệm và website")
    line(doc, "Tôi dùng Python, Pandas, NumPy, SciPy và scikit-learn để xử lý dữ liệu và huấn luyện. Hai notebook Jupyter lưu quy trình thực nghiệm, Matplotlib vẽ biểu đồ.")
    line(doc, "React gửi yêu cầu đến REST API của FastAPI và nhận dữ liệu JSON. Máy chủ xác thực bằng JWT và phân quyền theo vai trò. SQLAlchemy truy cập PostgreSQL 17.11, còn Alembic quản lý lược đồ.")
    line(doc, REPO, align=Align.LEFT, single=True)
    heading(doc, "TÀI LIỆU THAM KHẢO")
    add_references(doc)
    return finish(doc, 1)


if __name__ == "__main__":
    print(build_tuan1_report())
