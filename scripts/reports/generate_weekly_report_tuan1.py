"""Sinh file Word Báo cáo Tiến độ Tuần 1 (Giai đoạn 1: G1.1, G1.2, G1.3)
chỉ bao gồm đúng 3 đầu việc của Tuần 1 trên sheet 08_235019_Duy:
- G1.1: Xác định bài toán, biến mục tiêu, chỉ số đánh giá & Đề cương (Chương 1)
- G1.2: Nghiên cứu lý thuyết thuật toán trọng số Bayes, User-KNN, Item-KNN, Biased SVD (Chương 2)
- G1.3: Khảo sát nguồn dữ liệu MovieLens, dựng môi trường Python/Jupyter & kho GitHub."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
OUT_DOCX = ROOT / "docs" / "weekly" / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx"


def _p(text: str, bold: bool = False, italic: bool = False, size_half_pt: int = 26,
       align: str = "both", color: str = "000000", space_after: int = 120, keep_next: bool = False,
       new_page: bool = False) -> str:
    keep = "<w:keepNext/>" if keep_next else ""
    if new_page:
        keep += "<w:pageBreakBefore/>"
    b_tag = "<w:b/>" if bold else ""
    i_tag = "<w:i/>" if italic else ""
    return (
        f'<w:p><w:pPr>{keep}<w:jc w:val="{align}"/><w:spacing w:after="{space_after}" w:line="360" w:lineRule="auto"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>{b_tag}{i_tag}'
        f'<w:color w:val="{color}"/><w:sz w:val="{size_half_pt}"/><w:szCs w:val="{size_half_pt}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'
    )


def _h1(text: str, new_page: bool = False) -> str:
    return _p(text, bold=True, keep_next=True, size_half_pt=30, align="left", color="1E3A8A", space_after=160, new_page=new_page)


def _h2(text: str) -> str:
    return _p(text, bold=True, keep_next=True, size_half_pt=28, align="left", color="0F172A", space_after=130)


def _bullet(text: str) -> str:
    return _p(f"•  {text}", bold=False, size_half_pt=26, align="both", space_after=90)


def _table(headers: list[str], rows: list[list[str]]) -> str:
    xml = [
        '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders></w:tblPr>'
    ]
    xml.append("<w:tr>")
    for h in headers:
        xml.append(
            '<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="E2E8F0"/></w:tcPr>'
            + _p(h, bold=True, size_half_pt=24, align="center", space_after=60)
            + "</w:tc>"
        )
    xml.append("</w:tr>")
    for r in rows:
        xml.append("<w:tr>")
        for cell in r:
            xml.append("<w:tc>" + _p(str(cell), bold=False, size_half_pt=24, align="left", space_after=60) + "</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>" + _p("", space_after=80))
    return "".join(xml)


def build_tuan1_report() -> Path:
    body: list[str] = []

    body.append(_p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, size_half_pt=26, align="center", space_after=40))
    body.append(_p("TRƯỜNG ĐẠI HỌC NAM CẦN THƠ — KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size_half_pt=26, align="center", space_after=180))
    body.append(_p("BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 — TUẦN 1 (GIAI ĐOẠN 1: KHỞI ĐỘNG & TỔNG QUAN)", bold=True, size_half_pt=30, align="center", color="1E3A8A", space_after=120))
    body.append(_p("Thời gian thực hiện: Tuần 1 (20/11/2026 – 26/11/2026)", bold=False, italic=True, size_half_pt=26, align="center", space_after=180))

    body.append(_p("Tên đề tài: Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng.", bold=True, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Giảng viên hướng dẫn: ThS. Võ Văn Phúc", bold=True, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Sinh viên thực hiện: Phan Quốc Duy  —  MSSV: 235019  —  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Kho mã nguồn GitHub: https://github.com/Phanquocduy-23/movierec-ai-recommender", bold=False, size_half_pt=26, align="left", color="1D4ED8", space_after=180))

    # Bảng tiến độ 3 mục Tuần 1 (G1.1, G1.2, G1.3)
    body.append(_h1("1. TỔNG HỢP 3 ĐẦU VIỆC TUẦN 1 TRÊN SỔ THEO DÕI (08_235019_Duy)"))
    body.append(_table(
        ["Mã CV", "Tuần & Hạn chót", "Nội dung công việc chi tiết (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G1.1", "Tuần 1 (23/11/2026)", "Xác định bài toán dự đoán điểm và xếp hạng phim, chọn chỉ số đánh giá và lập đề cương", "Bản Đề cương đề tài & Chương 1 (Giới thiệu)", "Hoàn thành (100%)"],
            ["G1.2", "Tuần 1 (25/11/2026)", "Tìm hiểu trọng số Bayes, User-KNN, Item-KNN và Biased SVD", "Tài liệu tổng quan thuật toán (Chương 2)", "Hoàn thành (100%)"],
            ["G1.3", "Tuần 1 (26/11/2026)", "Khảo sát nguồn dữ liệu, dựng môi trường Python/Jupyter và kho mã nguồn Git", "Môi trường chạy + Link GitHub: github.com/Phanquocduy-23/movierec-ai-recommender", "Hoàn thành (100%)"],
        ],
    ))

    # Nội dung G1.1 -> Chương 1
    body.append(_h1("2. NỘI DUNG G1.1: XÁC ĐỊNH BÀI TOÁN, MỤC TIÊU, PHẠM VI & CHỈ SỐ ĐÁNH GIÁ (CHƯƠNG 1)"))
    body.append(_h2("2.1. Đặt vấn đề và nhu cầu thực tiễn"))
    body.append(_p("Khi chưa biết tên phim, người dùng thường lọc theo thể loại hoặc xem danh sách phim phổ biến. Hai người có sở thích khác nhau vẫn có thể nhận cùng một danh sách. Đề tài sử dụng điểm từ 0,5 đến 5,0 sao mà từng người đã chấm để dự đoán mức độ yêu thích và xếp hạng các phim họ chưa đánh giá."))

    body.append(_h2("2.2. Xác định bài toán, biến mục tiêu và chỉ số đánh giá"))
    body.append(_bullet("Dữ liệu đầu vào: Tập các bộ ba đánh giá (userId, movieId, rating) kèm dấu thời gian (timestamp) và danh mục phim (title, genres, imdbId)."))
    body.append(_bullet("Mục tiêu thứ nhất là dự đoán số sao người dùng sẽ chấm cho một phim, trong khoảng từ 0,5 đến 5,0. Mục tiêu thứ hai là xếp hạng 10 phim phù hợp nhất trong số các phim người đó chưa chấm."))
    body.append(_bullet("Chỉ số đánh giá dự đoán điểm: RMSE (Root Mean Squared Error) và MAE (Mean Absolute Error)."))
    body.append(_bullet("Đánh giá danh sách 10 phim đầu bằng Precision@10, Recall@10 và độ phủ danh mục. Phim phù hợp là phim được người dùng chấm từ 4,0 sao trở lên."))

    body.append(_h2("2.3. Mục tiêu và phạm vi nghiên cứu"))
    body.append(_bullet("Mục tiêu tổng quát: Xây dựng website gợi ý phim cá nhân hóa dựa trên đánh giá người dùng."))
    body.append(_bullet("Bộ dữ liệu MovieLens ml-latest-small của GroupLens (2018) có 9.742 phim trong danh mục. Trong đó, 9.724 phim có ít nhất một lượt chấm. Tổng cộng có 100.836 lượt đánh giá của 610 người dùng."))
    body.append(_bullet("Phạm vi ứng dụng: Website phục vụ 3 nhóm tác nhân gồm khách truy cập, người dùng đã đăng nhập và quản trị viên; tách biệt định danh người dùng trong MovieLens với tài khoản đăng ký trên website."))

    # Nội dung G1.2 -> Chương 2
    body.append(_h1("3. NỘI DUNG G1.2: TÀI LIỆU TỔNG QUAN LÝ THUYẾT THUẬT TOÁN (CHƯƠNG 2)"))
    body.append(_h2("3.1. Tổng quan các công trình nghiên cứu liên quan"))
    body.append(_bullet("Sarwar và cộng sự (2001) đề xuất cách dự đoán điểm từ các phim tương tự mà người dùng đã chấm. Độ tương đồng cosin hiệu chỉnh xét chênh lệch giữa từng điểm và điểm trung bình của người chấm."))
    body.append(_bullet("Koren, Bell và Volinsky (2009) trình bày cách phân rã ma trận đánh giá để biểu diễn người dùng và phim bằng các vectơ nhân tố ẩn."))
    body.append(_bullet("Harper và Konstan (2015) mô tả quá trình thu thập đánh giá và đặc điểm của các bộ dữ liệu MovieLens."))

    body.append(_h2("3.2. Phương pháp gợi ý theo độ phổ biến (Popularity Baseline)"))
    body.append(_p("Điểm xếp hạng của phim là WR = (v × R + m × C) / (v + m), với v là số lượt chấm, R là điểm trung bình của phim và C là điểm trung bình trên tập huấn luyện. Trọng số m giúp hạn chế ảnh hưởng của các điểm cực đoan khi phim có ít lượt chấm. MovieRec dùng WR cho người chưa chấm phim."))

    body.append(_h2("3.3. Lọc cộng tác theo người dùng và theo phim"))
    body.append(_p("User-KNN dự đoán điểm từ những người có cách chấm tương tự. Item-KNN dùng điểm của các phim tương tự mà người dùng đã chấm. Cả hai đều trừ điểm trung bình của mỗi người trước khi tính độ tương đồng cosin. User-KNN dùng để đối chứng trong thực nghiệm."))

    body.append(_h2("3.4. Phân rã ma trận SVD (Matrix Factorization)"))
    body.append(_p("Biased SVD dự đoán điểm theo công thức r̂(u, i) = μ + bᵤ + bᵢ + pᵤᵀqᵢ. Trong đó, μ là điểm trung bình chung, bᵤ và bᵢ là độ lệch của người dùng và phim. Tích vô hướng của hai vectơ pᵤ và qᵢ biểu thị mức độ phù hợp. Tôi dùng hàm svds của SciPy để phân rã ma trận phần dư sau khi ước lượng các độ lệch."))

    # Nội dung G1.3 -> Khảo sát nguồn dữ liệu, môi trường & GitHub
    body.append(_h1("4. NỘI DUNG G1.3: KHẢO SÁT NGUỒN DỮ LIỆU, DỰNG MÔI TRƯỜNG & KHO GITHUB"))
    body.append(_h2("4.1. Khảo sát sơ bộ nguồn dữ liệu MovieLens latest-small"))
    body.append(_table(
        ["Tên tệp dữ liệu", "Số lượng bản ghi", "Các trường dữ liệu chính", "Vai trò trong đề tài"],
        [
            ["movies.csv", "9.742 bộ phim", "movieId, title, genres", "Tách năm phát hành và nhận diện 19 thể loại. Có 34 phim chưa phân loại."],
            ["ratings.csv", "100.836 đánh giá", "userId, movieId, rating (0,5–5,0), timestamp", "Dữ liệu tương tác của 610 người dùng phục vụ chia tập Train/Val/Test và huấn luyện KNN, SVD"],
            ["links.csv", "9.742 dòng", "movieId, imdbId, tmdbId", "Đối chiếu mã phim với IMDb và TMDB. Có 8 dòng thiếu mã TMDB."],
            ["tags.csv", "3.683 lượt gắn nhãn", "userId, movieId, tag, timestamp", "Thông tin từ khóa bổ trợ mô tả phim"],
        ],
    ))

    body.append(_h2("4.2. Thiết lập môi trường phát triển và kho mã nguồn Git/GitHub"))
    body.append(_bullet("Môi trường Python & Thực nghiệm AI: Đã cài đặt và cấu hình Python, Pandas, NumPy, SciPy, Scikit-learn, Matplotlib và Jupyter Notebook."))
    body.append(_bullet("Môi trường Web & Cơ sở dữ liệu: Đã khởi tạo cấu trúc dự án gồm Backend (FastAPI, SQLAlchemy, Alembic, PostgreSQL 17.11, JWT/Bcrypt) và Frontend (ReactJS, HTML, CSS, JavaScript)."))
    body.append(_bullet("Kho mã nguồn Git/GitHub: Đã khởi tạo repository quản lý phiên bản tại địa chỉ https://github.com/Phanquocduy-23/movierec-ai-recommender"))

    body.append(_h1("TÀI LIỆU THAM KHẢO", new_page=True))
    body.append(_bullet("[1] Sarwar, B., Karypis, G., Konstan, J., & Riedl, J. (2001). Item-based collaborative filtering recommendation algorithms. Proceedings of WWW '01, 285–295."))
    body.append(_bullet("[2] Koren, Y., Bell, R., & Volinsky, C. (2009). Matrix factorization techniques for recommender systems. IEEE Computer, 42(8), 30–37."))
    body.append(_bullet("[3] Harper, F. M., & Konstan, J. A. (2015). The MovieLens datasets: History and context. ACM Transactions on Interactive Intelligent Systems (TiiS), 5(4), 1–19."))
    body.append(_bullet("[4] GroupLens (2018). MovieLens Latest Small Dataset. University of Minnesota, bản phát hành ngày 26/09/2018."))
    body.append(_bullet("[5] SciPy (không năm). scipy.sparse.linalg.svds. Tài liệu tham khảo của SciPy, docs.scipy.org."))

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        "<w:body>"
        + "".join(body)
        + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1418" w:right="1134" w:bottom="1418" w:left="1701"/></w:sectPr>'
        "</w:body></w:document>"
    )

    content_types_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        "</Types>"
    )

    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        "</Relationships>"
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)

    return OUT_DOCX


if __name__ == "__main__":
    out = build_tuan1_report()
    print(f"[OK] Đã xuất Báo cáo Tiến độ riêng cho Tuần 1 (G1.1, G1.2, G1.3) tại: {out}")
