"""Sinh file Word Báo cáo Tiến độ Tuần 1 (Giai đoạn 1: G1.1, G1.2, G1.3)
chỉ bao gồm đúng 3 đầu việc của Tuần 1 trên sheet 08_235019_Duy:
- G1.1: Xác định bài toán, biến mục tiêu, chỉ số đánh giá & Đề cương (Chương 1)
- G1.2: Nghiên cứu lý thuyết thuật toán Lọc cộng tác CF, KNN theo phim, SVD (Chương 2)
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

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "docs" / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1_GD1.docx"


def _p(text: str, bold: bool = False, italic: bool = False, size_half_pt: int = 26,
       align: str = "both", color: str = "000000", space_after: int = 120) -> str:
    b_tag = "<w:b/>" if bold else ""
    i_tag = "<w:i/>" if italic else ""
    return (
        f'<w:p><w:pPr><w:jc w:val="{align}"/><w:spacing w:after="{space_after}" w:line="360" w:lineRule="auto"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>{b_tag}{i_tag}'
        f'<w:color w:val="{color}"/><w:sz w:val="{size_half_pt}"/><w:szCs w:val="{size_half_pt}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'
    )


def _h1(text: str) -> str:
    return _p(text, bold=True, size_half_pt=30, align="left", color="1E3A8A", space_after=160)


def _h2(text: str) -> str:
    return _p(text, bold=True, size_half_pt=28, align="left", color="0F172A", space_after=130)


def _h3(text: str) -> str:
    return _p(text, bold=True, italic=True, size_half_pt=26, align="left", color="1E293B", space_after=100)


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
    body.append(_p("Giảng viên hướng dẫn: Thầy Võ Văn Phúc", bold=True, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Sinh viên thực hiện: Phan Quốc Duy  —  MSSV: 235019  —  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Kho mã nguồn GitHub: https://github.com/Phanquocduy-23/movierec-ai-recommender", bold=False, size_half_pt=26, align="left", color="1D4ED8", space_after=180))

    # Bảng tiến độ 3 mục Tuần 1 (G1.1, G1.2, G1.3)
    body.append(_h1("1. TỔNG HỢP 3 ĐẦU VIỆC TUẦN 1 TRÊN SỔ THEO DÕI (08_235019_Duy)"))
    body.append(_table(
        ["Mã CV", "Tuần & Hạn chót", "Nội dung công việc chi tiết (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G1.1", "Tuần 1 (23/11/2026)", "Xác định bài toán ML/NLP/Dự báo, biến mục tiêu, chỉ số đánh giá và lập đề cương", "Bản Đề cương đề tài & Chương 1 (Giới thiệu)", "Hoàn thành (100%)"],
            ["G1.2", "Tuần 1 (25/11/2026)", "Nghiên cứu lý thuyết thuật toán (Lọc cộng tác CF, KNN theo phim, SVD, Popularity)", "Tài liệu tổng quan thuật toán (Chương 2)", "Hoàn thành (100%)"],
            ["G1.3", "Tuần 1 (26/11/2026)", "Khảo sát nguồn dữ liệu, dựng môi trường Python/Jupyter và kho mã nguồn Git", "Môi trường chạy + Link GitHub: github.com/Phanquocduy-23/movierec-ai-recommender", "Hoàn thành (100%)"],
        ],
    ))

    # Nội dung G1.1 -> Chương 1
    body.append(_h1("2. NỘI DUNG G1.1: XÁC ĐỊNH BÀI TOÁN, MỤC TIÊU, PHẠM VI & CHỈ SỐ ĐÁNH GIÁ (CHƯƠNG 1)"))
    body.append(_h2("2.1. Đặt vấn đề và nhu cầu thực tiễn"))
    body.append(_p("Khi tìm kiếm phim trên các nền tảng trực tuyến, người dùng thường tìm theo tên phim, lọc theo thể loại hoặc xem danh sách phim phổ biến. Tuy nhiên, danh sách phim phổ biến là giống nhau cho mọi người dùng nên chưa phản ánh được sở thích riêng của từng cá nhân. Đề tài xây dựng website cho phép người dùng chấm điểm các bộ phim đã xem trên thang 0.5 – 5.0 sao, từ đó áp dụng các thuật toán Lọc cộng tác để dự đoán điểm và xếp hạng danh sách phim gợi ý phù hợp với từng người dùng."))

    body.append(_h2("2.2. Xác định bài toán, biến mục tiêu và chỉ số đánh giá"))
    body.append(_bullet("Dữ liệu đầu vào: Tập các bộ ba đánh giá (userId, movieId, rating) kèm dấu thời gian (timestamp) và danh mục phim (title, genres, imdbId)."))
    body.append(_bullet("Biến mục tiêu (Target): (1) Dự đoán điểm số r_hat(u, i) thuộc khoảng [0.5, 5.0] mà người dùng u sẽ chấm cho bộ phim i chưa xem; (2) Xếp hạng danh sách Top-10 bộ phim có mức độ phù hợp cao nhất cho người dùng u."))
    body.append(_bullet("Chỉ số đánh giá dự đoán điểm: RMSE (Root Mean Squared Error) và MAE (Mean Absolute Error)."))
    body.append(_bullet("Chỉ số đánh giá danh sách gợi ý Top-10: Precision@10 và Recall@10 (với ngưỡng phim phù hợp là người dùng chấm từ 4.0/5.0 sao trở lên trong tập kiểm tra)."))

    body.append(_h2("2.3. Mục tiêu và phạm vi nghiên cứu"))
    body.append(_bullet("Mục tiêu tổng quát: Xây dựng website gợi ý phim cá nhân hóa dựa trên đánh giá người dùng."))
    body.append(_bullet("Phạm vi dữ liệu: Bộ dữ liệu MovieLens latest-small do GroupLens Research cung cấp gồm 100.836 lượt đánh giá của 610 người dùng cho 9.742 bộ phim."))
    body.append(_bullet("Phạm vi ứng dụng: Website phục vụ 3 nhóm tác nhân gồm khách truy cập, người dùng đã đăng nhập và quản trị viên; tách biệt định danh người dùng trong MovieLens với tài khoản đăng ký trên website."))

    # Nội dung G1.2 -> Chương 2
    body.append(_h1("3. NỘI DUNG G1.2: TÀI LIỆU TỔNG QUAN LÝ THUYẾT THUẬT TOÁN (CHƯƠNG 2)"))
    body.append(_h2("3.1. Tổng quan các công trình nghiên cứu liên quan"))
    body.append(_bullet("Sarwar và cộng sự (2001) — Item-based Collaborative Filtering Recommendation Algorithms: Xác định mức độ tương đồng giữa các mục (bộ phim) dựa trên đánh giá của người dùng đã trừ trung bình cá nhân (Adjusted Cosine) và ước lượng điểm của phim mới từ các phim tương đồng mà người dùng đã chấm."))
    body.append(_bullet("Koren, Bell và Volinsky (2009) — Matrix Factorization Techniques for Recommender Systems: Biểu diễn người dùng và bộ phim trong không gian nhân tố tiềm ẩn (Latent Factors) học từ ma trận đánh giá thông qua mô hình SVD."))
    body.append(_bullet("Harper và Konstan (2015) — The MovieLens Datasets: Giới thiệu cấu trúc, quy trình thu thập và đặc điểm của bộ dữ liệu chuẩn MovieLens."))

    body.append(_h2("3.2. Phương pháp gợi ý theo độ phổ biến (Popularity Baseline)"))
    body.append(_p("Điểm xếp hạng theo độ phổ biến có trọng số (Weighted Rating) của phim i được tính theo công thức: WR_i = (v_i / (v_i + m)) * R_i + (m / (v_i + m)) * C, trong đó v_i là số lượt đánh giá của phim i, R_i là điểm trung bình của phim i, C là điểm trung bình toàn cục trên tập huấn luyện và m là ngưỡng số lượt đánh giá tối thiểu. Phương pháp này được dùng làm mốc so sánh (Baseline) và phục vụ người dùng mới chưa có lịch sử đánh giá."))

    body.append(_h2("3.3. Lọc cộng tác dựa trên phim bằng KNN (Item-based Collaborative Filtering)"))
    body.append(_p("Mỗi đánh giá r(u, i) được chuẩn hóa bằng cách trừ đi điểm trung bình mu_u của người dùng u: r_tilde(u, i) = r(u, i) - mu_u nhằm loại bỏ sự chênh lệch thang chấm dễ hoặc khó giữa các người dùng. Độ tương đồng Adjusted Cosine s_ij giữa hai phim i và j được tính trên tập người dùng cùng chấm cả hai phim. Mô hình chọn k phim láng giềng có độ tương đồng lớn nhất N_k(i) và dự đoán điểm theo công thức: r_hat(u, i) = mu_u + [sum_{j in N_k(i)} s_ij * (r_uj - mu_u)] / [sum_{j in N_k(i)} |s_ij| + shrink]."))

    body.append(_h2("3.4. Phân rã ma trận SVD (Matrix Factorization)"))
    body.append(_p("Mô hình SVD trong Scikit-surprise xấp xỉ điểm đánh giá bằng công thức: r_hat(u, i) = mu + b_u + b_i + p_u^T * q_i, trong đó mu là trung bình toàn cục, b_u là độ lệch của người dùng u, b_i là độ lệch của phim i, và p_u, q_i thuộc R^f là hai vector nhân tố tiềm ẩn biểu diễn sở thích ẩn của người dùng và đặc trưng ẩn của bộ phim. Các tham số được học bằng thuật toán Stochastic Gradient Descent (SGD) có điều chuẩn L2."))

    # Nội dung G1.3 -> Khảo sát nguồn dữ liệu, môi trường & GitHub
    body.append(_h1("4. NỘI DUNG G1.3: KHẢO SÁT NGUỒN DỮ LIỆU, DỰNG MÔI TRƯỜNG & KHO GITHUB"))
    body.append(_h2("4.1. Khảo sát sơ bộ nguồn dữ liệu MovieLens latest-small"))
    body.append(_table(
        ["Tên tệp dữ liệu", "Số lượng bản ghi", "Các trường dữ liệu chính", "Vai trò trong đề tài"],
        [
            ["movies.csv", "9.742 bộ phim", "movieId, title, genres", "Lưu danh mục phim, tách năm phát hành và chuẩn hóa 20 thể loại phim"],
            ["ratings.csv", "100.836 đánh giá", "userId, movieId, rating (0.5–5.0), timestamp", "Dữ liệu tương tác của 610 người dùng phục vụ chia tập Train/Val/Test và huấn luyện KNN, SVD"],
            ["links.csv", "9.742 liên kết", "movieId, imdbId, tmdbId", "Ánh xạ mã phim sang IMDb (ttXXXXXXX) và TMDB để hiển thị thông tin phim trên website"],
            ["tags.csv", "3.683 nhãn", "userId, movieId, tag, timestamp", "Thông tin từ khóa bổ trợ mô tả phim"],
        ],
    ))

    body.append(_h2("4.2. Thiết lập môi trường phát triển và kho mã nguồn Git/GitHub"))
    body.append(_bullet("Môi trường Python & Thực nghiệm AI: Đã cài đặt và cấu hình Python, Pandas, NumPy, SciPy, Scikit-learn, Scikit-surprise, Matplotlib và Jupyter Notebook."))
    body.append(_bullet("Môi trường Web & Cơ sở dữ liệu: Đã khởi tạo cấu trúc dự án gồm Backend (FastAPI, SQLAlchemy, Alembic, PostgreSQL, JWT/Bcrypt) và Frontend (ReactJS, HTML, CSS, JavaScript)."))
    body.append(_bullet("Kho mã nguồn Git/GitHub: Đã khởi tạo repository quản lý phiên bản tại địa chỉ https://github.com/Phanquocduy-23/movierec-ai-recommender"))

    body.append(_h1("TÀI LIỆU THAM KHẢO"))
    body.append(_bullet("[1] Sarwar, B., Karypis, G., Konstan, J., & Riedl, J. (2001). Item-based collaborative filtering recommendation algorithms. Proceedings of WWW '01, 285–295."))
    body.append(_bullet("[2] Koren, Y., Bell, R., & Volinsky, C. (2009). Matrix factorization techniques for recommender systems. IEEE Computer, 42(8), 30–37."))
    body.append(_bullet("[3] Harper, F. M., & Konstan, J. A. (2015). The MovieLens datasets: History and context. ACM Transactions on Interactive Intelligent Systems (TiiS), 5(4), 1–19."))
    body.append(_bullet("[4] Hug, N. (2020). Surprise: A Python library for recommender systems. Journal of Open Source Software, 5(52), 2174."))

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
