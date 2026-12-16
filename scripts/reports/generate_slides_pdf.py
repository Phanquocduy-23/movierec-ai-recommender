"""Bộ 12 slide từ số liệu đã kiểm chứng của Chương 5."""
from pathlib import Path

from matplotlib import get_data_path
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from report_data import DOCS, postgres_score, test_rows, tuning_rows

OUT_PDF = DOCS / "Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf"
INK, QUIET, PAPER = "#142A35", "#415A63", "#FAF9F4"
TEAL, GOLD, LINE = "#00695F", "#F4B449", "#D4DCD8"
W, H = 960, 540


def register_fonts():
    folder = Path(get_data_path()) / "fonts/ttf"
    for alias, suffix in (("Book", ""), ("Bold", "-Bold")):
        pdfmetrics.registerFont(TTFont(alias, str(folder / f"DejaVuSans{suffix}.ttf")))


class Slides:
    def __init__(self):
        register_fonts()
        self.canvas = Canvas(str(OUT_PDF), pagesize=(W, H), invariant=1)
        self.canvas.setTitle("MovieRec – Gợi ý phim cá nhân hóa")
        self.canvas.setAuthor("Phan Quốc Duy")
        self.page = 0

    def box(self, x, y, w, h, color):
        self.canvas.setFillColor(HexColor(color))
        self.canvas.rect(x, H-y-h, w, h, stroke=0, fill=1)

    def text(self, x, y, text, size, color=INK, bold=False, width=860, right=False):
        font = "Bold" if bold else "Book"
        lines = simpleSplit(text, font, size, width)
        self.canvas.setFont(font, size)
        self.canvas.setFillColor(HexColor(color))
        for s in lines:
            if y > 528:
                raise ValueError(s)
            draw = self.canvas.drawRightString if right else self.canvas.drawString
            draw(x, H-y, s)
            y += size*1.36
        return y

    def slide(self, title, intro):
        if self.page:
            self.canvas.showPage()
        self.page += 1
        self.box(0, 0, W, H, PAPER)
        self.box(50, 32, 20, 6, TEAL)
        self.text(80, 40, "MOVIEREC     /     ĐỒ ÁN CƠ SỞ 2", 11, TEAL, True)
        self.text(910, 40, f"{self.page:02}   /   12", 11, QUIET, True, right=True)
        self.text(50, 101, title, 29, INK, True)
        self.text(50, 143, intro, 16, QUIET)
        self.box(50, 490, 860, 1, LINE)
        self.text(50, 514, "Phan Quốc Duy     /     235019     /     DH23TIN05", 11, QUIET)
        self.text(910, 514, "Trường Đại học Nam Cần Thơ", 11, QUIET, right=True)

    def rows(self, rows):
        for n, (label, body) in enumerate(rows):
            y = 190 + n*94
            self.box(50, y, 860, 1, LINE)
            self.text(50, y+34, label, 18, TEAL, True, 267)
            self.text(335, y+33, body, 16, INK, False, 570)

    def table(self, header, rows, edges, note):
        for i, row in enumerate([header] + rows):
            y = 180 + 44*i
            self.box(50, y, 860, 44, INK if not i else ("#E7F0ED" if i % 2 == 0 else "#F2F3EF"))
            for j, val in enumerate(row):
                color = PAPER if not i else (TEAL if j == 0 else INK)
                self.text(edges[j], y+28, val, 14 if not i else 16, color, not i or not j, right=j>0)
        self.text(50, 438, note, 15, QUIET)

    def build(self):
        self.page = 1
        self.box(0, 0, W, H, INK)
        self.box(52, 49, 35, 7, GOLD)
        self.text(100, 58, "TRƯỜNG ĐẠI HỌC NAM CẦN THƠ     /     KHOA CÔNG NGHỆ THÔNG TIN", 12, PAPER, True)
        self.text(52, 132, "MOVIEREC     /     ĐỒ ÁN CƠ SỞ 2", 15, GOLD, True)
        for i, title in enumerate(("Xây dựng website gợi ý phim cá nhân hóa",
                                   "ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác",
                                   "dựa trên đánh giá người dùng")):
            self.text(50, 200 + i * 46, title, 31, PAPER, True, 885)
        self.text(52, 424, "Phan Quốc Duy     /     235019     /     DH23TIN05", 17, PAPER, True)
        self.text(52, 463, "Giảng viên hướng dẫn    ThS. Võ Văn Phúc", 16, PAPER)

        self.slide("Người dùng nên xem phim nào tiếp theo?", "Một danh sách phim phổ biến phù hợp để bắt đầu. Sau vài lượt chấm, sở thích riêng trở nên hữu ích.")
        self.rows([
            ("Dữ liệu đầu vào", "Mỗi lượt đánh giá cho biết người dùng, phim, điểm từ 0,5 đến 5 sao và thời điểm chấm."),
            ("Dự đoán điểm", "Ước lượng mức điểm người dùng có thể dành cho một phim chưa chấm. Đo sai số bằng RMSE và MAE."),
            ("Xếp hạng", "Chọn 10 phim chưa được chấm. Đo tỷ lệ phim phù hợp, khả năng tìm lại phim yêu thích và độ phủ danh mục."),
        ])
        self.slide("Từ giao diện tới dữ liệu", "Người dùng chấm điểm trên website. Máy chủ chọn phương pháp gợi ý dựa trên trạng thái hồ sơ.")
        self.rows([
            ("01   React", "Hiển thị danh mục, trang chi tiết phim, danh sách yêu thích và các gợi ý cá nhân hóa."),
            ("02   FastAPI", "Nhận điểm mới, loại phim đã chấm và trả danh sách đề xuất. Lưu phương pháp thực tế đã sử dụng."),
            ("03   PostgreSQL 17.11", "MovieRec dùng SQLAlchemy để truy cập 15 bảng. Điểm trên website và điểm từ MovieLens được lưu riêng."),
        ])
        self.slide("Dữ liệu MovieLens và cách chia tập", "GroupLens, MovieLens Latest Small. Tổng cộng 100.836 lượt đánh giá từ 610 người dùng và 9.742 phim.")
        self.text(50, 213, "Các lượt đánh giá của từng người dùng được sắp xếp từ sớm đến muộn.", 17, INK, True)
        for x, w, color, name, count in [(50,600,TEAL,"Huấn luyện","70.580"),(654,126,"#317581","Xác thực","15.145"),(784,126,INK,"Kiểm tra","15.111")]:
            self.box(x, 245, w, 88, color)
            self.text(x+13, 276, name, 14, PAPER)
            self.text(x+13, 312, count, 20, PAPER, True)
        self.text(50, 392, "Không có cặp người dùng và phim nào xuất hiện trong hai tập. Sau khi chọn tham số, mô hình học lại trên 85.725 lượt của hai tập đầu.", 18, QUIET)

        self.slide("Ba phương pháp đối chứng", "So sánh một mốc phổ biến chung với hai cách lọc cộng tác theo láng giềng.")
        self.rows([
            ("Trọng số Bayes", "Điểm của phim có ít đánh giá được kéo về trung bình chung. Cấu hình được chọn có m = 5."),
            ("User-KNN", "Tìm những người có cách chấm tương tự rồi dùng điểm của họ để dự đoán. Cấu hình có 40 láng giềng."),
            ("Item-KNN", "Dùng các phim đã chấm để tìm phim tương tự. Cấu hình có 60 láng giềng. Cả hai mô hình KNN dùng hệ số co 2."),
        ])
        self.slide("Mô hình chính Biased SVD", "Mô hình tách xu hướng cho điểm của từng người và mức điểm phổ biến của từng phim.")
        self.rows([
            ("Ước lượng độ lệch", "Từ trung bình chung, ước lượng độ lệch của từng người dùng và phim trên các điểm đã biết."),
            ("Phân rã phần dư", "Dùng hàm svds của SciPy để tìm các nhân tố ẩn. Tập xác thực chọn 15 nhân tố, tham số lặp 20 và hệ số điều chuẩn 0,02."),
            ("Dự đoán", "Cộng trung bình chung, hai độ lệch và tích vô hướng của hai vectơ. Giới hạn kết quả trong thang điểm 0,5 đến 5."),
        ])
        self.slide("Mỗi phương pháp có một thế mạnh", "SVD có sai số thấp nhất. User-KNN dẫn đầu cả hai chỉ số xếp hạng. Item-KNN có độ phủ cao nhất.")
        self.table(["Phương pháp","RMSE","MAE","Precision@10","Recall@10","Độ phủ"], test_rows(),
                   [66,342,446,615,760,890],
                   "Đo sai số trên 13.875 cặp hợp lệ. Xếp hạng cho 582 người có ít nhất một phim được chấm từ 4 sao. Nguồn số liệu từ Bảng 5.1, lần chạy ngày 28/11/2026.")
        self.slide("Thay đổi sau khi tối ưu tham số", "Chọn theo RMSE xác thực trong 18 cấu hình, sau đó kiểm định chéo ba phần.")
        self.table(["Phương pháp","RMSE trước","RMSE sau","Mức giảm","RMSE kiểm định chéo"], tuning_rows(),
                   [66,367,514,664,894],
                   "Item-KNN giảm sai số nhiều nhất theo tỷ lệ. Chênh lệch RMSE huấn luyện và kiểm tra của SVD giảm từ 0,3992 còn 0,1729. Nguồn số liệu từ Bảng 5.2 và 5.3.")
        self.slide("15 bảng dữ liệu của MovieRec", "Bảng nối movie_genres cho phép một bộ phim thuộc nhiều thể loại.")
        self.rows([
            ("Tài khoản và phim", "roles, users, genres, movies, movie_genres và movie_links quản lý tài khoản, thể loại, danh mục và liên kết phim."),
            ("Tương tác và nhập liệu", "ratings và watchlist_items lưu dữ liệu web. dataset_versions, dataset_ratings và import_jobs quản lý dữ liệu nhập."),
            ("Mô hình và đánh giá", "training_runs, model_versions, evaluation_results và recommendation_events lưu phiên bản, chỉ số và lịch sử gợi ý."),
        ])
        self.slide("Khi nào website thay đổi gợi ý?", "Trong chế độ tự động, thời điểm cập nhật hồ sơ quyết định phương pháp được dùng.")
        self.rows([
            ("Chưa chấm điểm", "Khách hoặc tài khoản mới nhận danh sách phổ biến. Danh sách này cũng được dùng khi chưa có mô hình hoạt động."),
            ("Vừa chấm hoặc sửa", "Item-KNN phản hồi từ điểm hiện tại khi tài khoản chưa có trong SVD hoặc khi điểm thay đổi sau lần huấn luyện."),
            ("Hồ sơ đã được học", "SVD cá nhân hóa khi hồ sơ có trong mô hình và còn phù hợp. Chấm đủ năm phim không tự động kích hoạt SVD."),
        ])
        self.slide("Kiểm tra website khi trình diễn", f"MovieRec vượt qua {postgres_score()} ca kiểm thử tự động trên PostgreSQL 17.11 (Bảng 5.5).")
        self.rows([
            ("Người xem", "So sánh hai hồ sơ có sở thích khác nhau. Kiểm tra thứ tự gợi ý và xác nhận phim đã chấm không xuất hiện lại."),
            ("Quản trị", "Mở trang thực nghiệm, chọn lần chạy đầy đủ và kiểm tra ba bảng số liệu cùng bốn biểu đồ."),
            ("Sau khi sửa điểm", "Đổi một đánh giá rồi tải lại gợi ý. Huấn luyện lại và kiểm tra phiên bản mô hình đang phục vụ."),
        ])
        self.slide("Kết luận và hướng phát triển", "Lựa chọn thuật toán phụ thuộc vào mục tiêu dự đoán điểm, xếp hạng hay mở rộng danh mục.")
        self.rows([
            ("Kết quả", "Biased SVD cho sai số dự đoán điểm thấp nhất. User-KNN tìm được nhiều phim phù hợp hơn trong nhóm 10 phim đầu."),
            ("Giới hạn", "Có 1.236 lượt kiểm tra liên quan tới phim chưa xuất hiện trong hai tập đầu. Chưa thể đánh giá sai số trên các lượt này."),
            ("Bước tiếp theo", "Kết hợp thể loại và mô tả phim cho phim mới. Đánh giá thêm trên từng nhóm người dùng theo mức độ tương tác."),
        ])
        self.canvas.save()
        return OUT_PDF


if __name__ == "__main__":
    print(Slides().build())
