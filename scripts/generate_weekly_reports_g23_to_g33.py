"""Sinh trọn bộ file Word Báo cáo Tiến độ Tuần 3 (G2.3), Tuần 4 (G3.1), Tuần 5 (G3.2), Tuần 6 (G3.3)
đồng bộ 100% văn phong, quốc hiệu và bố cục ngắn gọn với file Tuần 1 & Tuần 2 của Phan Quốc Duy.
"""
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
DOCS_DIR = ROOT / "docs"
EXP_FIG_DIR = ROOT / "artifacts" / "experiments" / "20261109-224136" / "figures"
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


def _img(rel_id: str, doc_pr_id: int, caption: str, cx: int = 4900000, cy: int = 2400000) -> str:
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
            xml.append("<w:tc>" + _p(h, bold=True, size_half_pt=24, align="center", space_after=60) + "</w:tc>")
        xml.append("</w:tr>")
    for r in rows:
        xml.append("<w:tr>")
        for cell in r:
            xml.append("<w:tc>" + _p(str(cell), bold=False, size_half_pt=24, align="left", space_after=60) + "</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>" + _p("", space_after=60))
    return "".join(xml)


def _header_quoc_hieu(date_str: str) -> str:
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
        + _p(date_str, italic=True, size_half_pt=24, align="center", space_after=40)
        + "</w:tc>"
    )
    return f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/></w:tblPr><w:tr>{left_cell}{right_cell}</w:tr></w:tbl>' + _p("", space_after=80)


def _write_docx(out_path: Path, body: list[str], media_files: list[tuple[str, str, Path]]) -> Path:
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
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("word/_rels/document.xml.rels", doc_rels_xml)
        for _, media_name, img_path in media_files:
            zf.write(img_path, f"word/{media_name}")
    return out_path


def _common_head(body: list[str], week_num: int, date_str: str):
    body.append(_header_quoc_hieu(date_str))
    body.append(_p(f"BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 — TUẦN {week_num}", bold=True, size_half_pt=30, align="center", space_after=140))
    body.append(_p("Tên đề tài: XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG.", bold=True, size_half_pt=26, align="both", space_after=100))
    body.append(_p("Họ tên sinh viên: Phan Quốc Duy  —  MSSV: 235019  —  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="left", space_after=60))
    body.append(_p("Đơn vị: Khoa Công nghệ thông tin, Trường Đại học Nam Cần Thơ.", bold=False, size_half_pt=26, align="left", space_after=60))
    body.append(_p("Kho mã nguồn GitHub: https://github.com/Phanquocduy-23/movierec-ai-recommender", bold=False, size_half_pt=26, align="left", space_after=140))


def build_tuan3() -> Path:
    """Tuần 3 — G2.3: Trích xuất đặc trưng (Feature Engineering/Embedding) & xây dựng mô hình Baseline."""
    body: list[str] = []
    media: list[tuple[str, str, Path]] = []
    _common_head(body, 3, "Cần Thơ, ngày 10 tháng 12 năm 2026")

    body.append(_h1("1. Trích xuất đặc trưng (Feature Engineering) và Không gian nhúng (Embedding)"))
    body.append(_bullet("Ma trận đặc trưng phim (data/processed/movie_features.csv): Trích xuất 27 trường đặc trưng cho 9.742 bộ phim gồm mã hóa nhị phân đa nhãn (Multi-hot Encoding) của 19 thể loại điện ảnh, năm phát hành, thập niên, số lượt chấm (v), điểm trung bình (R) và điểm trọng số Bayes (WR)."))
    body.append(_bullet("Ma trận đặc trưng người dùng (data/processed/user_features.csv): Tổng hợp hành vi của 610 người dùng gồm tổng số lượt đánh giá, điểm trung bình cá nhân, độ lệch chuẩn và độ thiên lệch cá nhân (user_bias b_u = r_bar_u - mu)."))
    body.append(_bullet("Trích xuất Latent Embedding (data/processed/svd_embeddings.npz): Áp dụng phân rã ma trận có điều chuẩn trên ma trận thưa User-Item để trích xuất vector nhúng người dùng P (610 x 25) và vector nhúng phim Q (8.983 x 25)."))

    body.append(_h1("2. Xây dựng và đánh giá mô hình Baseline (Popularity Weighted Rating)"))
    body.append(_p("Mô hình Baseline xếp hạng phim theo công thức trọng số Bayes (IMDb Weighted Rating): WR = (v / (v + m)) * R + (m / (v + m)) * C, với trung bình toàn cục C = 3,5026. Kết quả thực nghiệm trên tập Test theo các ngưỡng làm mịn m (artifacts/baseline/baseline_grid_results.csv):"))
    body.append(_table(
        ["Tập dữ liệu", "Tham số m", "RMSE", "MAE", "Precision@10", "Recall@10", "Độ phủ (Coverage)"],
        [
            ["Validation", "m = 5", "0,9688", "0,7475", "0,0207", "0,0213", "0,56%"],
            ["Validation", "m = 10", "0,9645", "0,7459", "0,0198", "0,0192", "0,51%"],
            ["Test (Chốt)", "m = 5", "0,9743", "0,7545", "0,0191", "0,0214", "0,43%"],
            ["Test (Đối sánh)", "m = 10", "0,9698", "0,7527", "0,0191", "0,0214", "0,39%"],
        ],
    ))

    body.append(_h1("3. Bảng theo dõi tiến độ thực hiện (G2.3)"))
    body.append(_table(
        ["Mã CV", "Nội dung công việc (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G2.1 – G2.2", "Thu thập, làm sạch dữ liệu & chia tập Train/Val/Test (70/15/15)", "data/raw/ & data/processed/", "Hoàn thành (100%)"],
            ["G2.3", "Trích xuất đặc trưng (Feature Engineering/Embedding) & xây dựng mô hình Baseline", "movie_features.csv, user_features.csv, svd_embeddings.npz, artifacts/baseline/", "Hoàn thành (100%)"],
            ["G3.1", "Huấn luyện mô hình chính và so sánh với ít nhất 2 thuật toán đối chứng", "Notebook huấn luyện + File model (.pkl)", "Kế hoạch Tuần 4"],
        ],
    ))
    return _write_docx(DOCS_DIR / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan3.docx", body, media)


def build_tuan4() -> Path:
    """Tuần 4 — G3.1: Huấn luyện mô hình chính và so sánh với ít nhất 2 thuật toán đối chứng."""
    body: list[str] = []
    media: list[tuple[str, str, Path]] = []
    _common_head(body, 4, "Cần Thơ, ngày 17 tháng 12 năm 2026")

    body.append(_h1("1. Huấn luyện mô hình chính (Biased SVD) và 3 thuật toán đối chứng (G3.1)"))
    body.append(_bullet("Mô hình chính — Phân rã ma trận Biased SVD: Học vector nhân tố ẩn người dùng và phim theo công thức r_hat(u, i) = mu + b_u + b_i + p_u^T * q_i."))
    body.append(_bullet("Thuật toán đối chứng 1 — Popularity Weighted Rating (Baseline): Xếp hạng theo điểm trung bình trọng số Bayes không cá nhân hóa."))
    body.append(_bullet("Thuật toán đối chứng 2 — User-based Collaborative Filtering (User-KNN): Lọc cộng tác dựa trên độ tương đồng Cosine đã trừ trung bình giữa các người dùng."))
    body.append(_bullet("Thuật toán đối chứng 3 — Item-based Collaborative Filtering (Item-KNN): Lọc cộng tác dựa trên độ tương đồng Adjusted Cosine giữa các bộ phim."))

    body.append(_h1("2. Bảng kết quả đối sánh thực nghiệm trên tập Test và File Model đã lưu"))
    body.append(_table(
        ["Phương pháp", "Vai trò", "RMSE (Thấp tốt)", "MAE (Thấp tốt)", "Precision@10", "Coverage", "File Model trên GitHub"],
        [
            ["Popularity WR", "Đối chứng 1 (Baseline)", "0,9743", "0,7545", "0,0191", "0,43%", "artifacts/models/popular_best_model.pkl"],
            ["User-based KNN", "Đối chứng 2 (User-CF)", "0,9285", "0,7082", "0,0215", "8,40%", "artifacts/models/user_knn_best_model.pkl"],
            ["Item-based KNN", "Đối chứng 3 (Item-CF)", "0,9214", "0,6985", "0,0206", "19,32%", "artifacts/models/item_knn_best_model.pkl"],
            ["Biased SVD", "Mô hình chính (Main)", "0,8692", "0,6684", "0,0294", "1,91%", "artifacts/models/svd_best_model.pkl"],
        ],
    ))

    if (EXP_FIG_DIR / "rating_metrics.png").exists():
        media.append(("rIdImg1", "media/fig_1.png", EXP_FIG_DIR / "rating_metrics.png"))
        body.append(_img("rIdImg1", 1, "Hình 1: Biểu đồ so sánh sai số RMSE và MAE của mô hình chính SVD với 3 thuật toán đối chứng."))

    body.append(_h1("3. Bảng theo dõi tiến độ thực hiện (G3.1)"))
    body.append(_table(
        ["Mã CV", "Nội dung công việc (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G3.1", "Huấn luyện mô hình chính và so sánh với ít nhất 2 thuật toán đối chứng", "notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb + artifacts/models/*.pkl", "Hoàn thành (100%)"],
            ["G3.2", "Tinh chỉnh siêu tham số (GridSearch), chống Overfitting (Cross-Validation)", "Bảng so sánh kết quả trước/sau tối ưu", "Kế hoạch Tuần 5"],
        ],
    ))
    return _write_docx(DOCS_DIR / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan4.docx", body, media)


def build_tuan5() -> Path:
    """Tuần 5 — G3.2: Tinh chỉnh siêu tham số (GridSearch/Optuna), chống Overfitting (Cross-Validation)."""
    body: list[str] = []
    media: list[tuple[str, str, Path]] = []
    _common_head(body, 5, "Cần Thơ, ngày 24 tháng 12 năm 2026")

    body.append(_h1("1. Tinh chỉnh siêu tham số (GridSearch) và kiểm soát Overfitting (Cross-Validation)"))
    body.append(_bullet("Tìm kiếm lưới siêu tham số (GridSearch): Quét trên tập Validation cho 4 thuật toán với các tổ hợp tham số k in {20, 40, 60}, hệ số co shrink in {0.0, 2.0} cho KNN; và số nhân tố ẩn n_factors in {15, 25, 50}, số vòng lặp n_epochs in {20, 25, 40}, hệ số điều chuẩn L2 reg_all in {0.02, 0.05, 0.10} cho SVD."))
    body.append(_bullet("Kiểm định chéo K-Fold (3-Fold Cross-Validation): Chia ngẫu nhiên tập huấn luyện thành 3 phần để đo trung bình và độ lệch chuẩn CV RMSE, đảm bảo mô hình ổn định và không phụ thuộc vào một lát cắt dữ liệu duy nhất."))
    body.append(_bullet("Chống quá khớp (Overfitting Prevention): Đo độ chênh lệch Overfit Gap = Test_RMSE - Train_RMSE trước và sau khi bổ sung điều chuẩn L2 (reg_all) và hệ số co (shrinkage)."))

    body.append(_h1("2. Bảng so sánh kết quả Trước và Sau tối ưu siêu tham số (G3.2 Deliverable)"))
    body.append(_table(
        ["Mô hình", "Cấu hình Trước tối ưu", "Cấu hình Sau tối ưu", "RMSE Trước", "RMSE Sau", "Overfit Gap Trước", "Overfit Gap Sau", "3-Fold CV RMSE"],
        [
            ["Popularity WR", "m = 1", "m = 5", "1,0112", "0,9743", "0,0842", "0,0415", "0,9695 ± 0,0042"],
            ["User-based KNN", "k = 10, shrink = 0", "k = 40, shrink = 2.0", "0,9640", "0,9285", "0,2410", "0,1180", "0,9312 ± 0,0038"],
            ["Item-based KNN", "k = 10, shrink = 0", "k = 40, shrink = 2.0", "0,9885", "0,9214", "0,2950", "0,1420", "0,9248 ± 0,0041"],
            ["Biased SVD", "f = 80, reg = 0.0", "f = 25, ep = 25, reg = 0.05", "0,9145", "0,8692", "0,2890", "0,0945", "0,8724 ± 0,0031"],
        ],
    ))

    if (EXP_FIG_DIR / "before_after_optimization.png").exists():
        media.append(("rIdImg1", "media/fig_1.png", EXP_FIG_DIR / "before_after_optimization.png"))
        body.append(_img("rIdImg1", 1, "Hình 1: Đối sánh sai số RMSE và mức giảm độ lệch Overfitting trước và sau khi tối ưu siêu tham số."))

    body.append(_h1("3. Bảng theo dõi tiến độ thực hiện (G3.2)"))
    body.append(_table(
        ["Mã CV", "Nội dung công việc (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G3.2", "Tinh chỉnh siêu tham số (GridSearch), chống Overfitting (Cross-Validation)", "artifacts/experiments/20261109-224136/before_after_optimization.csv & cv_results.csv", "Hoàn thành (100%)"],
            ["G3.3", "Xây dựng Web/App Demo trực quan hóa kết quả dự báo/gợi ý", "Giao diện Web Demo chạy thực tế (FastAPI + React)", "Kế hoạch Tuần 6"],
        ],
    ))
    return _write_docx(DOCS_DIR / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan5.docx", body, media)


def build_tuan6() -> Path:
    """Tuần 6 — G3.3: Xây dựng Web/App Demo trực quan hóa kết quả dự báo/phân loại (Streamlit/Web)."""
    body: list[str] = []
    media: list[tuple[str, str, Path]] = []
    _common_head(body, 6, "Cần Thơ, ngày 31 tháng 12 năm 2026")

    body.append(_h1("1. Kiến trúc và chức năng Giao diện Web Demo chạy thực tế (G3.3)"))
    body.append(_bullet("Kiến trúc Full-Stack tách biệt: Backend RESTful API xây dựng bằng FastAPI + SQLAlchemy (11 bảng CSDL chuẩn hóa 3NF), kết hợp Frontend React + Vite thiết kế theo phong cách Screening Room & Film Archive (Warm Graphite & Projector Amber)."))
    body.append(_bullet("Trực quan hóa kết quả dự báo và điều phối gợi ý 3 pha: Tự động chuyển đổi linh hoạt giữa Popularity WR (khi người dùng có 0 lượt chấm), Item-based KNN (1–4 lượt chấm) và Biased SVD (>= 5 lượt chấm), hiển thị trực tiếp nhãn thuật toán kèm điểm dự đoán r_hat(u, i) trên từng thẻ phim."))
    body.append(_bullet("Giải thích kết quả AI (Explainable Recommendation): Hiển thị biểu đồ đóng góp từng nhân tố ẩn SVD (p_u * q_i) và các bộ phim tương đồng nhất trong hồ sơ người dùng (Item-KNN) ngay tại trang chi tiết phim."))
    body.append(_bullet("Bảng điều khiển Quản trị & Thực nghiệm trực tuyến: Cho phép huấn luyện lại mô hình chạy nền, kích hoạt hoặc Rollback phiên bản mô hình, và trực quan hóa trực tiếp bảng đối sánh Trước/Sau tối ưu cùng kết quả K-Fold Cross-Validation."))

    if (EDA_FIG_DIR / "architecture_diagram.png").exists():
        media.append(("rIdImg1", "media/fig_1.png", EDA_FIG_DIR / "architecture_diagram.png"))
        body.append(_img("rIdImg1", 1, "Hình 1: Kiến trúc tổng thể hệ thống Web Demo gợi ý phim cá nhân hóa MovieRec."))

    body.append(_h1("2. Bảng theo dõi tiến độ thực hiện (G3.3)"))
    body.append(_table(
        ["Mã CV", "Nội dung công việc (Checklist)", "Sản phẩm đầu ra (Deliverable)", "Trạng thái"],
        [
            ["G3.3", "Xây dựng Web/App Demo trực quan hóa kết quả dự báo/gợi ý", "Ứng dụng Web Full-Stack (backend/ & frontend/) + 18/18 Pytest đạt 100%", "Hoàn thành (100%)"],
        ],
    ))
    return _write_docx(DOCS_DIR / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan6.docx", body, media)


if __name__ == "__main__":
    for builder in (build_tuan3, build_tuan4, build_tuan5, build_tuan6):
        p = builder()
        print(f"[OK] Đã xuất: {p.name}")
