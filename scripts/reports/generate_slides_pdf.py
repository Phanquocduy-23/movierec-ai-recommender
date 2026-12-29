"""14 trang thuyết trình và hai trang phụ lục về tiến độ và SQL."""
from pathlib import Path

from matplotlib import get_data_path
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from report_data import DOCS, ROOT, RUN, chapter5, js_score, test_rows, tuning_rows

OUT_PDF = DOCS / "Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf"
INK, QUIET, PAPER = "#142A35", "#415A63", "#FAF9F4"
TEAL, GOLD, LINE = "#00695F", "#F4B449", "#D4DCD8"
W, H = 960, 540
SLIDE_COUNT = 16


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
        self.text(910, 40, f"{self.page:02}   /   {SLIDE_COUNT:02}", 11, QUIET, True, right=True)
        if pdfmetrics.stringWidth(title, "Bold", 29) > 860:
            raise ValueError(f"Tiêu đề quá dài ở trang {self.page}")
        self.text(50, 101, title, 29, INK, True)
        self.text(50, 143, intro, 16, QUIET)
        self.box(50, 490, 860, 1, LINE)
        self.text(50, 514, "Phan Quốc Duy     /     235019     /     DH23TIN05", 11, QUIET)
        self.text(910, 514, "Trường Đại học Nam Cần Thơ", 11, QUIET, right=True)

    def image(self, name, x, y, w, h):
        path = ROOT / "data/processed/figures" / (name + ".png")
        self.canvas.drawImage(ImageReader(str(path)), x, H-y-h, w, h,
                              preserveAspectRatio=True, anchor="c", mask="auto")

    def credit(self, text):
        self.text(50, 479, text, 10.5, QUIET)

    def rows(self, rows):
        for n, (label, body) in enumerate(rows):
            y = 190 + n*94
            self.box(50, y, 860, 1, LINE)
            self.text(50, y+34, label, 18, TEAL, True, 267)
            self.text(335, y+33, body, 16, INK, False, 570)

    def table(self, header, rows, edges, note):
        height = 220 / (1 + len(rows))
        for i, row in enumerate([header] + rows):
            y = 180 + height*i
            self.box(50, y, 860, height, INK if not i else ("#E7F0ED" if i % 2 == 0 else "#F2F3EF"))
            previous = 50
            for j, val in enumerate(row):
                color = PAPER if not i else (TEAL if j == 0 else INK)
                size, bold = 14 if not i else 16, not i or not j
                width = pdfmetrics.stringWidth(val, "Bold" if bold else "Book", size)
                if j and edges[j] - width < previous + 10:
                    raise ValueError(f"Ô quá rộng ở trang {self.page}: {val}")
                previous = edges[j] if j else edges[j] + width
                self.text(edges[j], y+height/2+6, val, size, color, bold, right=j>0)
        self.text(50, 428, note, 15, QUIET)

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

        self.slide("Người dùng nên xem phim nào tiếp theo?",
                   "Lịch sử chấm điểm giúp phân biệt sở thích của hai người cùng mê phim trinh thám.")
        self.rows([
            ("Dữ liệu đầu vào", "Mỗi lượt đánh giá ghi mã người dùng, mã phim, thời điểm và số sao từ 0,5 đến 5,0 với bước 0,5."),
            ("Dự đoán điểm", "Người dùng có thể chấm phim này bao nhiêu sao? RMSE và MAE đo sai số so với điểm thực tế."),
            ("Xếp hạng", "Trong 10 phim gợi ý, có bao nhiêu phim người xem thích? Tôi dùng ngưỡng 4,0 sao để xác định một phim phù hợp."),
        ])
        self.slide("Từ thao tác chấm điểm đến danh sách gợi ý",
                   "React gửi hai yêu cầu qua REST API của FastAPI và nhận kết quả ở dạng JSON.")
        self.image("architecture_diagram", 50, 151, 531, 315)
        self.text(608, 192, "1. Lưu điểm", 19, TEAL, True)
        self.text(608, 223, "FastAPI xác thực bằng JWT và kiểm tra số sao. SQLAlchemy lưu điểm vào bảng ratings của PostgreSQL.", 16.5, INK, width=302)
        self.text(608, 336, "2. Lấy gợi ý", 19, TEAL, True)
        self.text(608, 367, "Bộ điều phối đọc hồ sơ mới nhất, chọn mô hình rồi loại các phim đã chấm.", 16.5, INK, width=302)
        self.credit("Hình 4.5 mô tả các thành phần. Hình 4.10 cho thấy thao tác lưu điểm hoàn tất trước khi người xem yêu cầu gợi ý.")
        self.slide("Dữ liệu MovieLens và cách chia tập",
                   "610 người chấm 9.724 trong số 9.742 phim. Tôi giữ 18 phim chưa có điểm trong danh mục tra cứu.")
        self.text(50, 205, "100.836 lượt chấm theo thứ tự thời gian của từng người", 18, INK, True)
        counts = RUN["split"]["counts"]
        for x, w, color, name, key in [(50, 600, TEAL, "Huấn luyện", "train"),
                                      (654, 126, "#317581", "Xác thực", "val"),
                                      (784, 126, INK, "Kiểm tra", "test")]:
            self.box(x, 237, w, 88, color)
            self.text(x+13, 268, name, 14, PAPER)
            self.text(x+13, 304, f"{counts[key]:,}".replace(",", "."), 20, PAPER, True)
        self.text(50, 372, "Tôi dùng 26 trường để mô tả phim. Mô hình học từ mã người dùng, mã phim và số sao. Thời điểm chấm quyết định lượt đánh giá thuộc tập nào.", 17, INK)
        self.text(50, 439, "Sau khi chọn tham số, tôi khớp lại mô hình trên 85.725 lượt của hai tập đầu.", 15.5, QUIET)
        self.credit("GroupLens (2018), MovieLens Latest Small. Bảng 2.1 và Bảng 3.3 trong báo cáo")
        self.slide("Ba phương pháp đối chứng",
                   "Tôi so sánh Biased SVD với cách xếp hạng theo độ phổ biến và hai mô hình láng giềng.")
        self.rows([
            ("Trọng số Bayes", "Khi một phim có ít lượt chấm, điểm xếp hạng gần với mức trung bình chung. Tôi chọn m = 5 theo RMSE xác thực."),
            ("User-KNN", "Mô hình tìm những người có cách chấm tương tự để ước lượng điểm. Cấu hình đã chọn dùng 40 láng giềng."),
            ("Item-KNN", "Mô hình dùng các phim tương tự mà người xem đã chấm. Cấu hình đã chọn dùng 60 láng giềng. Cả hai mô hình KNN có hệ số co bằng 2."),
        ])
        self.slide("Biased SVD dự đoán điểm như thế nào?",
                   "Tôi khảo sát vectơ 25 chiều. Mô hình được chọn theo RMSE xác thực dùng 15 nhân tố.")
        self.rows([
            ("Ước lượng độ lệch", "Với n_epochs = 20, chương trình cập nhật luân phiên độ lệch của phim và người dùng trong 10 vòng. Hệ số điều chuẩn là 0,02."),
            ("Phân rã phần dư", "Sau khi trừ trung bình chung và hai độ lệch, tôi dùng hàm svds của SciPy để phân rã ma trận phần dư. Giới hạn là 60 lần lặp."),
            ("Dự đoán", "Tôi cộng trung bình chung, hai độ lệch và tích vô hướng của hai vectơ. Điểm dự đoán nằm trong khoảng 0,5 đến 5,0 sao."),
        ])
        self.slide("Biased SVD có sai số dự đoán thấp nhất",
                   "User-KNN dẫn đầu về Precision@10 và Recall@10. Item-KNN gợi ý được nhiều phim khác nhau nhất.")
        self.table(["Phương pháp", "RMSE", "MAE", "Precision@10", "Recall@10", "Độ phủ"], test_rows(),
                   [66, 342, 446, 615, 760, 890],
                   "Tôi đo sai số trên 13.875 lượt chấm và đo hiệu quả xếp hạng cho 582 người có ít nhất một phim đạt từ 4,0 sao trong tập kiểm tra.")
        self.credit("Bảng 5.1 trong báo cáo, lần chạy ngày 28/11/2026")
        self.slide("Item-KNN giảm RMSE nhiều nhất sau tối ưu",
                   "Tôi so sánh 18 cấu hình. Kiểm định chéo chia ngẫu nhiên, còn tập kiểm tra chia theo thời gian")
        self.table(["Phương pháp", "RMSE trước", "RMSE sau", "Mức giảm", "RMSE kiểm định chéo"], tuning_rows(),
                   [66, 367, 514, 664, 894],
                   "Với Biased SVD, RMSE giảm 0,23% nhưng Precision@10 cũng giảm từ 2,94% xuống 2,84%. Dự đoán số sao sát hơn vẫn có thể đi kèm tỷ lệ phim phù hợp thấp hơn trong Top 10.")
        self.credit("Bảng 5.2 và Bảng 5.3 trong báo cáo. Cột cuối ghi trung bình và độ lệch chuẩn của ba lượt kiểm định")
        tables, updated = chapter5()
        self.slide("SVD thường dự đoán quá cao ở nhóm điểm thấp",
                   "Trong 438 lượt sai trên 2 sao, có 374 lượt thuộc nhóm người xem chấm từ 0,5 đến 2 sao (85,39%).")
        groups = [[score, n, bias, mae, misses, rate + "%"]
                  for score, n, bias, mae, _, misses, rate in tables[13][1:]]
        self.table(["Điểm thật (sao)", "Số lượt", "Độ lệch TB (sao)", "MAE (sao)", "Sai trên 1 sao", "Tỷ lệ"],
                   groups, [66, 313, 500, 627, 784, 894],
                   "Trên toàn tập, SVD dự đoán lệch tối đa 1 sao ở 10.799 trong 13.875 lượt (77,83%). Riêng nhóm điểm thấp, 67,25% số lượt có sai số trên 1 sao.")
        self.credit("Bảng 5.12–5.13, MovieLens. Tỷ lệ tính trong từng nhóm. Độ lệch bằng điểm dự đoán trừ điểm thật.")
        self.slide("Đúng 5 sao nhưng phim chỉ đứng thứ 43",
                   "Người dùng 43 chấm Bonnie and Clyde đúng 5 sao như SVD dự đoán. Vì sao phim vẫn trượt Top 10?")
        examples = [[title, uid, actual, predicted, error, rank]
                    for uid, title, actual, predicted, error, rank in tables[15][1:]]
        self.table(["Phim", "Mã người dùng", "Điểm thật", "Dự đoán", "Sai số", "Hạng"],
                   examples, [66, 466, 590, 703, 811, 894],
                   "Sau khi giới hạn điểm ở 5 sao, 333 phim cùng đạt mức này. Thuật toán giữ thứ tự ban đầu của các phim bằng điểm nên Bonnie and Clyde nằm ngoài 10 vị trí đầu.")
        self.credit("Bảng 5.15, MovieLens. Đơn vị điểm và sai số là sao. Danh sách xếp hạng đã loại các phim người dùng từng chấm.")
        self.slide("Một thành viên có thể chấm một phim mấy lần?",
                   "PostgreSQL giữ một bản ghi cho mỗi cặp thành viên và phim, kể cả khi người dùng sửa điểm")
        self.image("erd_database_diagram", 50, 153, 399, 310)
        self.text(482, 202, "users, ratings và movies", 20, TEAL, True)
        self.text(482, 237, "Hai khóa ngoại của ratings xác định người chấm và phim. Ràng buộc UNIQUE trên cặp (user_id, movie_id) ngăn việc lưu trùng.", 16.5, INK, width=423)
        self.text(482, 351, "15 bảng trên PostgreSQL 17.11", 18, TEAL, True)
        self.text(482, 382, "Lược đồ có 105 cột, 15 khóa ngoại và 37 chỉ mục. Trong 30 giá trị mặc định, 11 giá trị ghi thời gian theo UTC.", 16.5, INK, width=423)
        self.credit("Hình 4.15 trình bày nhóm tương tác. Hình 4.16 mô tả nhóm huấn luyện. Hình 4.17 và Phụ lục A–C trình bày lược đồ đầy đủ.")
        self.slide("Khi nào website thay đổi gợi ý?",
                   "Chế độ tự động xét lịch sử chấm điểm và phiên bản mô hình đang phục vụ.")
        self.image("cold_start_flow", 50, 151, 313, 315)
        for i, (label, detail) in enumerate([
            ("Phim phổ biến", "Dùng cho khách, tài khoản chưa chấm phim hoặc khi chưa có mô hình khả dụng."),
            ("Item-KNN", "Khi người dùng vừa chấm hoặc sửa điểm, hệ thống dùng hồ sơ hiện tại để tìm phim tương tự."),
            ("Biased SVD", "Khi mô hình đã học hồ sơ hiện tại, SVD dự đoán điểm. Nếu thiếu phim, hệ thống bổ sung phim phổ biến."),
        ]):
            y = 186 + i * 98
            self.text(402, y, label, 18.5, TEAL, True, 508)
            self.text(402, y+27, detail, 16, INK, False, 508)
        self.credit("Hình 4.2 trong báo cáo, sơ đồ hoạt động chọn phương pháp gợi ý")
        self.slide("Kiểm thử chấm điểm, gợi ý và sao lưu",
                   f"Ngày {updated}, MovieRec đạt {tables[5][-1][-1]} ca pytest trên PostgreSQL 17.11 và {js_score()} ca JavaScript.")
        self.rows([
            ("TC07   Sửa điểm", "Tôi đổi điểm từ 4,0 xuống 2,5 sao. Hệ thống chỉ giữ một đánh giá 2,5 sao và từ chối cả ba mức sai 0,0, 3,3 và 5,5 sao."),
            ("TC10   Đổi mô hình", "Item-KNN loại phim đã chấm. Sau khi huấn luyện lại, hệ thống dùng SVD. Khi tôi sửa một điểm, hệ thống quay về Item-KNN."),
            ("JS01   Khôi phục", "Ca thử đọc đủ 3 trang và khôi phục 401 đánh giá cùng 101 phim muốn xem. Bình luận và ghi chú đều khớp với bản sao."),
        ])
        self.credit("Bảng 5.5–5.11 và G.1. Mục 5.2 ghi nhận 142.519 dòng khi chuyển dữ liệu và 142.436 dòng ở bản G4.3 cài mới.")
        self.slide("Kết luận và hướng phát triển",
                   "SVD dự đoán số sao sát nhất. User-KNN tìm lại nhiều phim phù hợp hơn trong 10 vị trí đầu.")
        self.rows([
            ("Giới hạn với phim mới", "Có 1.236 lượt kiểm tra thuộc các phim chưa có trong hai tập đầu. Tôi loại các lượt này khi tính RMSE và MAE."),
            ("Gợi ý cho phim mới", "Tôi sẽ kết hợp thể loại và mô tả phim với lọc cộng tác, rồi đánh giá riêng nhóm phim chưa có lượt chấm."),
            ("Phim bằng điểm", "Tôi sẽ thử phân hạng phụ bằng điểm gốc trước khi giới hạn ở 5 sao và so sánh Precision@10, Recall@10 trên cùng tập kiểm tra."),
        ])
        self.slide("Tiến độ và lịch nộp báo cáo",
                   "Chương 1–4 trình bày thiết kế. Chương 5 báo cáo kết quả và đánh giá.")
        self.rows([
            ("Giai đoạn 2", "Chương 1–3 trình bày bài toán, phương pháp và dữ liệu. Chương 4 có sơ đồ UML, ERD và thiết kế 15 bảng trên PostgreSQL."),
            ("Giai đoạn 3", "Nộp kết quả và đánh giá ngày 31/12/2026. Chương 5 gồm 39 ca kiểm thử và phân tích sai số trên 13.875 lượt chấm."),
            ("Tháng 01/2027", "Nộp báo cáo ngày 04/01/2027. Giảng viên chấm và hướng dẫn chỉnh sửa từ ngày 04/01/2027 đến ngày 11/01/2027."),
        ])
        self.credit("Theo thông báo của ThS. Võ Văn Phúc và mục 1.3.2 trong báo cáo")
        self.slide("Đối chiếu thống kê bằng PostgreSQL",
                   "Từ 100.836 lượt chấm MovieLens và 38 lượt chấm web, SQL và API cho cùng 56 vị trí ở 19 thể loại.")
        self.table(["Top 3 phim thể loại Action", "Năm", "Lượt chấm", "Điểm / 5"], [
            ["1.  Fight Club", "1999", "220", "4,277"],
            ["2.  The Dark Knight", "2008", "149", "4,238"],
            ["3.  The Princess Bride", "1987", "143", "4,238"],
        ], [65, 573, 740, 890],
            "Mẫu SQL ngày 24/12 ghi nhận 1/4 lượt dự phòng (25%). Video ngày 27/12 ghi nhận 17/35 lượt (48,57%). Hai phiên có số yêu cầu và lịch sử đánh giá khác nhau.")
        self.credit("Phụ lục F và video G4.3 (06:33–06:51). Bảng xếp hạng chỉ xét phim đang hiển thị có từ 50 lượt chấm.")
        if self.page != SLIDE_COUNT:
            raise ValueError("Kiểm tra lại số trang slide.")
        self.canvas.save()
        return OUT_PDF


if __name__ == "__main__":
    print(Slides().build())
