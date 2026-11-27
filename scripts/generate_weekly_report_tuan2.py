"""Sinh file Word Báo cáo Tiến độ Tuần 2 đồng bộ 100% văn phong, quốc hiệu và bố cục với file Tuần 1 của Phan Quốc Duy."""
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
OUT_DOCX = ROOT / "docs" / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx"
EDA_FIG_DIR = ROOT / "data" / "processed" / "figures"


def _p(text: str, bold: bool = False, italic: bool = False, size_half_pt: int = 26,
       align: str = "both", color: str = "000000", space_after: int = 110) -> str:
    b_tag = "<w:b/>" if bold else ""
    i_tag = "<w:i/>" if italic else ""
    return (
        f'<w:p><w:pPr><w:jc w:val="{align}"/><w:spacing w:after="{space_after}" w:line="320" w:lineRule="auto"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>{b_tag}{i_tag}'
        f'<w:color w:val="{color}"/><w:sz w:val="{size_half_pt}"/><w:szCs w:val="{size_half_pt}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'
    )


def _h1(text: str) -> str:
    return _p(text, bold=True, size_half_pt=28, align="left", color="000000", space_after=120)


def _h2(text: str) -> str:
    return _p(text, bold=True, size_half_pt=26, align="left", color="000000", space_after=100)


def _bullet(text: str) -> str:
    return _p(f"- {text}", bold=False, size_half_pt=26, align="both", space_after=80)


def _img(rel_id: str, doc_pr_id: int, caption: str, cx: int = 4900000, cy: int = 2500000) -> str:
    drawing = (
        '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="60"/></w:pPr><w:r><w:drawing>'
        f'<wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{doc_pr_id}" name="Picture {doc_pr_id}"/>'
        '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:nvPicPr><pic:cNvPr id="{doc_pr_id}" name="fig_{doc_pr_id}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rel_id}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
    )
    cap = _p(caption, italic=True, size_half_pt=24, align="center", color="000000", space_after=140)
    return drawing + cap


def _table(headers: list[str], rows: list[list[str]], border: bool = True) -> str:
    if border:
        borders = (
            '<w:tblBorders>'
            '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
            '</w:tblBorders>'
        )
    else:
        borders = '<w:tblBorders/>'

    xml = [f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>{borders}</w:tblPr>']
    if headers:
        xml.append("<w:tr>")
        for h in headers:
            xml.append(
                "<w:tc>"
                + _p(h, bold=True, size_half_pt=24, align="center", space_after=60)
                + "</w:tc>"
            )
        xml.append("</w:tr>")
    for r in rows:
        xml.append("<w:tr>")
        for cell in r:
            xml.append("<w:tc>" + _p(str(cell), bold=False, size_half_pt=24, align="left", space_after=60) + "</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>" + _p("", space_after=60))
    return "".join(xml)


def _header_quoc_hieu() -> str:
    left_cell = (
        "<w:tc>"
        + _p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=False, size_half_pt=24, align="center", space_after=20)
        + _p("TRƯỜNG ĐẠI HỌC NAM CẦN THƠ", bold=True, size_half_pt=24, align="center", space_after=40)
        + "</w:tc>"
    )
    right_cell = (
        "<w:tc>"
        + _p("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", bold=True, size_half_pt=24, align="center", space_after=20)
        + _p("Độc lập – Tự do – Hạnh phúc", bold=True, size_half_pt=24, align="center", space_after=40)
        + _p("Cần Thơ, ngày 27 tháng 11 năm 2026", italic=True, size_half_pt=24, align="center", space_after=40)
        + "</w:tc>"
    )
    return f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/></w:tblPr><w:tr>{left_cell}{right_cell}</w:tr></w:tbl>' + _p("", space_after=80)


def build_weekly_report() -> Path:
    body: list[str] = []
    media_files: list[tuple[str, str, Path]] = []

    def register_img(path: Path | None, caption: str) -> None:
        if path and path.exists():
            idx = len(media_files) + 1
            rel_id = f"rIdImg{idx}"
            media_name = f"media/fig_{idx}.png"
            media_files.append((rel_id, media_name, path))
            body.append(_img(rel_id, idx, caption))

    # Quốc hiệu đồng bộ với file Tuần 1
    body.append(_header_quoc_hieu())

    body.append(_p("BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 — TUẦN 2", bold=True, size_half_pt=30, align="center", space_after=140))
    body.append(_p("Tên đề tài: XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG.", bold=True, size_half_pt=26, align="both", space_after=100))
    body.append(_p("Họ tên sinh viên: Phan Quốc Duy  —  MSSV: 235019  —  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="left", space_after=60))
    body.append(_p("Đơn vị: Khoa Công nghệ thông tin, Trường Đại học Nam Cần Thơ.", bold=False, size_half_pt=26, align="left", space_after=60))
    body.append(_p("Kho mã nguồn GitHub: https://github.com/Phanquocduy-23/movierec-ai-recommender", bold=False, size_half_pt=26, align="left", space_after=140))

    # 1. Nội dung thực hiện trong Tuần 2 (Tương ứng Nội dung 2 trong Đề cương & GĐ 1-2 trên Sheet)
    body.append(_h1("1. Cơ sở lý luận về các phương pháp gợi ý và chỉ số đánh giá"))
    body.append(_h2("1.1. Phương pháp gợi ý theo độ phổ biến"))
    body.append(_p("Phương pháp theo độ phổ biến xếp hạng phim dựa trên điểm trung bình có trọng số: WR = (v / (v + m)) * R + (m / (v + m)) * C, trong đó v là số lượt đánh giá của phim, R là điểm trung bình của phim, C là điểm trung bình toàn cục trên tập huấn luyện và m là số lượt đánh giá tối thiểu. Phương pháp này được dùng làm mốc so sánh với hai mô hình lọc cộng tác và hiển thị cho người dùng mới chưa có lịch sử chấm điểm."))

    body.append(_h2("1.2. Lọc cộng tác dựa trên phim bằng KNN"))
    body.append(_p("Theo Sarwar và cộng sự (2001), mỗi mục trong đề tài là một bộ phim. Để giảm ảnh hưởng từ sự khác biệt trong cách cho điểm giữa các người dùng, điểm đánh giá của mỗi người dùng được trừ đi mức điểm trung bình của chính người dùng đó trước khi tính độ tương đồng Cosine giữa hai bộ phim (Adjusted Cosine). Mô hình chọn k bộ phim tương đồng nhất mà người dùng đã chấm để ước lượng mức độ phù hợp của bộ phim chưa xem."))

    body.append(_h2("1.3. Phân rã ma trận SVD"))
    body.append(_p("Theo Koren, Bell và Volinsky (2009), phương pháp phân rã ma trận biểu diễn người dùng và bộ phim bằng các vector đặc trưng tiềm ẩn học từ dữ liệu đánh giá. Điểm dự đoán được tính theo công thức: r_hat(u, i) = mu + b_u + b_i + p_u^T * q_i, trong đó mu là trung bình toàn cục, b_u là độ lệch của người dùng, b_i là độ lệch của phim, p_u và q_i là hai vector đặc trưng tiềm ẩn được huấn luyện bằng thuật toán tối ưu có điều chuẩn trong thư viện Scikit-surprise."))

    body.append(_h2("1.4. Các chỉ số đánh giá thực nghiệm"))
    body.append(_bullet("RMSE và MAE: Đánh giá sai số dự đoán điểm của KNN theo phim, SVD và phương pháp theo độ phổ biến trên các bản ghi của tập kiểm tra."))
    body.append(_bullet("Precision@10 và Recall@10: Đánh giá chất lượng danh sách Top 10 phim gợi ý. Một phim được tính là phù hợp nếu người dùng chấm từ 4,0/5,0 trở lên trong tập kiểm tra. Cả ba phương pháp được đối sánh trên cùng tập phim ứng viên và loại bỏ các phim đã chấm trong tập huấn luyện."))

    # 2. Khảo sát và thống kê bộ dữ liệu MovieLens
    body.append(_h1("2. Khảo sát và thống kê bộ dữ liệu MovieLens"))
    body.append(_p("Đề tài sử dụng bộ dữ liệu MovieLens latest-small do GroupLens cung cấp. Kết quả kiểm tra và thống kê bằng Pandas và NumPy như sau:"))
    body.append(_table(
        ["Tên tệp", "Số bản ghi", "Các trường dữ liệu", "Mô tả và phạm vi giá trị trong dữ liệu"],
        [
            ["movies.csv", "9.742 phim", "movieId, title, genres", "Mã phim từ 1 đến 193.609; tiêu đề kèm năm phát hành (1902–2018); 20 nhãn thể loại phân cách bằng dấu '|'"],
            ["ratings.csv", "100.836 đánh giá", "userId, movieId, rating, timestamp", "610 người dùng (mỗi người chấm từ 20 đến 2.698 phim); điểm từ 0,5 đến 5,0 (bước 0,5; trung bình 3,50); thời điểm chấm từ năm 1996 đến 2018"],
            ["links.csv", "9.742 liên kết", "movieId, imdbId, tmdbId", "Dùng để liên kết mã phim trong MovieLens với mã phim trên IMDb và TMDB"],
            ["tags.csv", "3.683 nhãn", "userId, movieId, tag, timestamp", "Các nhãn từ khóa do người dùng gắn cho phim"],
        ],
    ))
    body.append(_p("Ma trận đánh giá giữa 610 người dùng và 9.742 bộ phim có 100.836 ô có giá trị, tương ứng với độ thưa là 98,30%. Phân bố điểm đánh giá và phân phối số lượt chấm theo phim được trực quan hóa bằng Matplotlib trong hai biểu đồ dưới đây:"))

    register_img(EDA_FIG_DIR / "rating_distribution.png", "Hình 1: Phân bố điểm đánh giá từ 0,5 đến 5,0 trong bộ dữ liệu MovieLens.")
    register_img(EDA_FIG_DIR / "long_tail.png", "Hình 2: Phân phối số lượt đánh giá theo từng bộ phim.")

    # 3. Chuẩn bị dữ liệu và quy trình chia tập thực nghiệm
    body.append(_h1("3. Chuẩn bị dữ liệu và quy trình chia tập thực nghiệm"))
    body.append(_bullet("Làm sạch dữ liệu: Kiểm tra các trường khóa, kiểm tra miền giá trị điểm hợp lệ từ 0,5 đến 5,0, tách năm phát hành từ tên phim và tách danh sách thể loại để chuẩn bị đưa vào cơ sở dữ liệu PostgreSQL."))
    body.append(_bullet("Chia tập dữ liệu theo thời gian của từng người dùng: Sắp xếp các đánh giá của mỗi người dùng tăng dần theo timestamp rồi chia thành 3 tập không chồng lấn: Tập huấn luyện (70% = 70.580 đánh giá), Tập xác thực (15% = 15.145 đánh giá) dùng để chọn tham số, và Tập kiểm tra (15% = 15.111 đánh giá) dùng để đánh giá cấu hình đã chốt."))
    body.append(_bullet("Tách định danh người dùng: Định danh người dùng trong dữ liệu MovieLens được lưu riêng với tài khoản đăng ký trên website để không bị trùng mã khi tích hợp bộ gợi ý."))

    # 4. Bảng tiến độ đồng bộ với file Tuần 1
    body.append(_h1("4. Bảng theo dõi tiến độ thực hiện"))
    body.append(_table(
        ["TT", "Công việc", "Thời gian", "Trạng thái", "Kết quả đạt được"],
        [
            ["1", "Khảo sát yêu cầu, lựa chọn giải pháp và lập đề cương (Nội dung 1)", "16/11/2026 – 22/11/2026", "Đã hoàn thành", "Đã hoàn thiện đề cương đề tài và xác định các tác nhân, chức năng"],
            ["2", "Tìm hiểu cơ sở lý luận và chuẩn bị dữ liệu MovieLens (Nội dung 2)", "16/11/2026 – 29/11/2026", "Đã hoàn thành", "Đã tổng hợp cơ sở lý luận, khảo sát EDA, làm sạch dữ liệu và chia tập Train/Val/Test trên GitHub"],
            ["3", "Phân tích, thiết kế hệ thống và cơ sở dữ liệu (Nội dung 3)", "23/11/2026 – 06/12/2026", "Kế hoạch tuần tiếp theo", "Xây dựng sơ đồ Use Case, Activity, Sequence, ERD và lược đồ CSDL PostgreSQL"],
        ],
    ))

    # Chữ ký cuối trang giống Mẫu C1
    sig_left = "<w:tc>" + _p("", space_after=20) + "</w:tc>"
    sig_right = (
        "<w:tc>"
        + _p("Sinh viên thực hiện", bold=True, size_half_pt=24, align="center", space_after=120)
        + _p("Phan Quốc Duy", bold=True, size_half_pt=24, align="center", space_after=40)
        + "</w:tc>"
    )
    body.append(f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/></w:tblPr><w:tr>{sig_left}{sig_right}</w:tr></w:tbl>')

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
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
        '<Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        "</Types>"
    )

    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        "</Relationships>"
    )

    doc_rels_items = "".join(
        f'<Relationship Id="{rel_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{media_name}"/>'
        for rel_id, media_name, _ in media_files
    )
    doc_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + doc_rels_items
        + "</Relationships>"
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("word/_rels/document.xml.rels", doc_rels_xml)
        for _, media_name, img_path in media_files:
            zf.write(img_path, f"word/{media_name}")

    return OUT_DOCX


if __name__ == "__main__":
    out = build_weekly_report()
    print(f"[OK] Đã xuất Báo cáo Tiến độ Tuần 2 đồng bộ với file Tuần 1 tại: {out}")
