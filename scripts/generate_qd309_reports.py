"""Trình sinh Báo cáo Đồ án Cơ sở 2 tuân thủ 100% Quyết định số 309/QĐ-ĐHNCT của Trường Đại học Nam Cần Thơ.

Xuất đồng thời 2 tệp Word (.docx) chuẩn QĐ 309:
1. docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx
   -> Chuyên biệt cho đợt nộp ngày 13–14/12/2026 theo yêu cầu của ThS. Võ Văn Phúc:
      (Báo cáo tiến độ thực hiện GĐ 1–3 + Chương 1: Giới thiệu + Chương 2: Cơ sở lý luận và phương pháp nghiên cứu + Tài liệu tham khảo).
2. docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx
   -> Quyển Báo cáo Tổng kết đầy đủ 6 Chương + Tài liệu tham khảo chuẩn QĐ 309 phục vụ nộp cuối kỳ (04/01–10/01/2027).

Thông số kỹ thuật định dạng chuẩn Quyết định 309/QĐ-ĐHNCT:
- Khổ giấy A4 (21 x 29,7 cm -> 11906 x 16838 twips), in 1 mặt.
- Canh lề: Trái 3,5 cm (1984 twips); Phải 2,0 cm (1134 twips); Trên 2,5 cm (1418 twips); Dưới 2,5 cm (1418 twips); Header/Footer 1,0 cm (567 twips).
- Phông chữ: Times New Roman, màu đen (#000000), cỡ chữ 13 pt (26 half-pt).
- Đoạn văn: Thụt đầu dòng 1,0 cm (567 twips), cách dòng 1,2 (288), Paragraph Spacing Before 6 pt (120 twips) & After 0 pt (0 twips).
- Bảng, hình, ghi chú nguồn, tài liệu tham khảo: cách dòng 1,0 (240).
- Chương: Sang trang mới, chữ HOA, in đậm, cỡ 14 pt (28 half-pt), căn giữa, dòng 1 "CHƯƠNG X", dòng 2 "TÊN CHƯƠNG", không dấu chấm/hai chấm.
- Mục cấp 1 (1.1): Sát lề trái (0 cm), chữ HOA, in đậm, cỡ 13 pt, không dấu chấm/hai chấm cuối mục.
- Mục cấp 2 (1.1.1) & Mục cấp 3 (1.1.1.1): Cách lề trái 1,0 cm (567 twips), chữ thường, in đậm, cỡ 13 pt, không dấu chấm/hai chấm cuối mục.
- Hệ thống đánh số trang (giữa trang dưới, cỡ 13 pt, không ghi tên đề tài/SV/GVHD ở header/footer):
  + Section 1 (Trang bìa chính & Trang bìa phụ): Không đánh số trang.
  + Section 2 (Phần đầu: Báo cáo tiến độ / Lời cảm tạ -> Danh mục từ viết tắt): Số La-mã chữ thường (i, ii, iii...).
  + Section 3 (Chương 1 -> Tài liệu tham khảo): Số Á-rập (1, 2, 3...).
- Bảng biểu: Tên bảng đặt phía trên bảng, canh trái, cỡ 13 pt; số thập phân dùng dấu phẩy (,), hàng ngàn dùng dấu chấm (.); nguồn bên dưới canh giữa, in nghiêng, cỡ 11 pt.
- Hình vẽ: Nhãn tiếng Việt 100%, không khung viền ngoài; tên hình đặt phía dưới hình, canh giữa, cỡ 13 pt; nguồn bên dưới canh giữa, in nghiêng, cỡ 11 pt.
- Công thức: Đánh số (2.1), (2.2)... sát lề phải theo chương, giải thích ký hiệu "Trong đó:" ngay bên dưới.
- Tài liệu tham khảo: Xếp riêng Tiếng Việt (ABC theo Tên, giữ nguyên Họ Tên) và Tiếng Anh (ABC theo Họ), cách dòng 1,0, thụt lùi dòng thứ 2 vào 1,0 cm (hanging indent 567 twips).
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
EDA_FIG_DIR = ROOT / "data" / "processed" / "figures"
EXP_FIG_DIR = ROOT / "artifacts" / "experiments" / "20261109-224136" / "figures"

OUT_MIDTERM = DOCS_DIR / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx"
OUT_FULL = DOCS_DIR / "Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx"

# Hằng số đo lường OOXML (1 cm = 566.929 twips)
CM_1 = 567
MARGIN_TOP = 1418      # 2,5 cm
MARGIN_BOTTOM = 1418   # 2,5 cm
MARGIN_LEFT = 1984     # 3,5 cm
MARGIN_RIGHT = 1134    # 2,0 cm
HEADER_DIST = 567      # 1,0 cm
FOOTER_DIST = 567      # 1,0 cm
PAGE_W = 11906         # 21,0 cm (A4)
PAGE_H = 16838         # 29,7 cm (A4)


# =============================================================================
# 1. VẼ SƠ ĐỒ TIẾNG VIỆT 100% CHO CHƯƠNG 2 & CHƯƠNG 4 (KHÔNG KHUNG VIỀN NGOÀI)
# =============================================================================
def generate_vietnamese_diagrams() -> None:
    EDA_FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    # --- Hình 2.1: Sơ đồ phân loại các hướng tiếp cận hệ thống gợi ý ---
    fig, ax = plt.subplots(figsize=(9.2, 4.4), dpi=170)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")

    def box(x, y, w, h, title, sub="", fc="#F8FAFC", ec="#1E293B", lw=1.4, fs=9.5):
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", facecolor=fc, edgecolor=ec, linewidth=lw))
        if sub:
            ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=fs, fontweight="bold", color="#0F172A")
            ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=8.2, color="#334155")
        else:
            ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fs, fontweight="bold", color="#0F172A")

    box(3.3, 4.0, 3.4, 0.75, "CÁC PHƯƠNG PHÁP HỆ THỐNG GỢI Ý", fc="#E2E8F0", lw=1.6, fs=10)
    box(0.3, 2.35, 2.7, 0.95, "Gợi ý phi cá nhân hóa", "Trọng số Bayes (Popularity WR)\nXử lý khởi đầu lạnh", fc="#F1F5F9")
    box(3.55, 2.35, 2.9, 0.95, "Lọc cộng tác (Trọng tâm)", "Dựa trên ma trận đánh giá\nngười dùng – bộ phim", fc="#FEF3C7", ec="#B45309", lw=1.8)
    box(7.0, 2.35, 2.7, 0.95, "Lọc theo nội dung & Lai", "Đặc trưng thể loại, mô tả\nhoặc kết hợp nhiều mô hình", fc="#F1F5F9")

    box(1.9, 0.45, 2.9, 1.15, "Dựa trên láng giềng (Memory)", "• Theo người dùng (User-KNN)\n• Theo bộ phim (Item-KNN)", fc="#FFFBEB", ec="#B45309")
    box(5.2, 0.45, 3.1, 1.15, "Dựa trên mô hình (Model)", "• Phân rã ma trận có thiên lệch\n  (Biased SVD – Nhân tố tiềm ẩn)", fc="#FFFBEB", ec="#B45309")

    for tx in (1.65, 5.0, 8.35):
        ax.annotate("", xy=(tx, 3.32), xytext=(5.0, 3.98), arrowprops=dict(arrowstyle="->", lw=1.3, color="#334155"))
    ax.annotate("", xy=(3.35, 1.62), xytext=(4.6, 2.33), arrowprops=dict(arrowstyle="->", lw=1.4, color="#B45309"))
    ax.annotate("", xy=(6.75, 1.62), xytext=(5.4, 2.33), arrowprops=dict(arrowstyle="->", lw=1.4, color="#B45309"))

    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "ch2_phan_loai_he_goi_y.png", dpi=170, bbox_inches="tight")
    plt.close(fig)

    # --- Hình 2.2: Lưu đồ nguyên lý dự đoán của Item-based KNN và Phân rã ma trận Biased SVD ---
    fig, ax = plt.subplots(figsize=(9.5, 4.3), dpi=170)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.8)
    ax.axis("off")

    box(0.2, 1.75, 2.0, 1.3, "Ma trận đánh giá R\n(610 người × 9.742 phim)\nĐộ thưa: 98,30%", "Điểm r(u, i) từ 0,5 đến 5,0", fc="#E2E8F0")

    # Nhánh trên: Item-KNN
    box(2.8, 3.05, 2.2, 1.2, "Quy tâm theo người dùng", "r_tilde(u,i) = r(u,i) - μ_u\nKhử thiên lệch dễ/khó tính", fc="#EFF6FF", ec="#1D4ED8")
    box(5.45, 3.05, 2.1, 1.2, "Tương đồng Cosine\nhiệu chỉnh s(i, j)", "Chọn k láng giềng\ngần nhất của phim i", fc="#EFF6FF", ec="#1D4ED8")
    box(7.9, 3.05, 1.9, 1.2, "Dự đoán Item-KNN", "Tổng trọng số trên\nhồ sơ điểm của u\n(Giải thích lý do)", fc="#DBEAFE", ec="#1D4ED8")

    # Nhánh dưới: Biased SVD
    box(2.8, 0.55, 2.2, 1.2, "Tách thiên lệch tĩnh", "Trung bình toàn cục μ\nĐộ lệch người dùng b_u\nĐộ lệch bộ phim b_i", fc="#FEF3C7", ec="#B45309")
    box(5.45, 0.55, 2.1, 1.2, "Không gian tiềm ẩn f chiều", "Vector người dùng p_u\nVector bộ phim q_i\n(Học bằng SGD + L2)", fc="#FEF3C7", ec="#B45309")
    box(7.9, 0.55, 1.9, 1.2, "Dự đoán Biased SVD", "μ + b_u + b_i + p_u^T q_i\nXếp hạng Top-N\nchính xác cao", fc="#FDE68A", ec="#B45309")

    ax.annotate("", xy=(2.78, 3.65), xytext=(2.22, 2.65), arrowprops=dict(arrowstyle="->", lw=1.4, color="#1D4ED8"))
    ax.annotate("", xy=(5.43, 3.65), xytext=(5.02, 3.65), arrowprops=dict(arrowstyle="->", lw=1.4, color="#1D4ED8"))
    ax.annotate("", xy=(7.88, 3.65), xytext=(7.57, 3.65), arrowprops=dict(arrowstyle="->", lw=1.4, color="#1D4ED8"))

    ax.annotate("", xy=(2.78, 1.15), xytext=(2.22, 2.15), arrowprops=dict(arrowstyle="->", lw=1.4, color="#B45309"))
    ax.annotate("", xy=(5.43, 1.15), xytext=(5.02, 1.15), arrowprops=dict(arrowstyle="->", lw=1.4, color="#B45309"))
    ax.annotate("", xy=(7.88, 1.15), xytext=(7.57, 1.15), arrowprops=dict(arrowstyle="->", lw=1.4, color="#B45309"))

    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "ch2_nguyen_ly_knn_svd.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


# =============================================================================
# 2. CÁC HÀM DỰNG XML WORD CHUẨN QUYẾT ĐỊNH 309/QĐ-ĐHNCT
# =============================================================================
def _r(text: str, bold: bool = False, italic: bool = False, size_pt: float = 13.0, underline: bool = False) -> str:
    sz = int(round(size_pt * 2))
    b_tag = "<w:b/><w:bCs/>" if bold else ""
    i_tag = "<w:i/><w:iCs/>" if italic else ""
    u_tag = '<w:u w:val="single"/>' if underline else ""
    return (
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        f'{b_tag}{i_tag}{u_tag}<w:color w:val="000000"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'
    )


def _p_runs(runs_xml: str, align: str = "both", first_line: int = CM_1, left: int = 0, hanging: int = 0,
            line_spacing: int = 288, before_pt: float = 6.0, after_pt: float = 0.0,
            page_break_before: bool = False, keep_next: bool = False) -> str:
    before = int(round(before_pt * 20))
    after = int(round(after_pt * 20))
    pb = "<w:pageBreakBefore/>" if page_break_before else ""
    kn = "<w:keepNext/>" if keep_next else ""
    if hanging > 0:
        ind = f'<w:ind w:left="{left}" w:hanging="{hanging}"/>'
    elif first_line > 0 or left > 0:
        ind = f'<w:ind w:left="{left}" w:firstLine="{first_line}"/>'
    else:
        ind = '<w:ind w:left="0" w:firstLine="0"/>'
    return (
        f'<w:p><w:pPr>{pb}{kn}<w:jc w:val="{align}"/>'
        f'<w:spacing w:before="{before}" w:after="{after}" w:line="{line_spacing}" w:lineRule="auto"/>'
        f'{ind}</w:pPr>{runs_xml}</w:p>'
    )


def p_body(text: str) -> str:
    """Đoạn văn nội dung chuẩn QĐ 309: Times New Roman 13pt, thụt đầu dòng 1,0 cm, cách dòng 1,2, before 6pt, after 0pt."""
    return _p_runs(_r(text, size_pt=13), align="both", first_line=CM_1, line_spacing=288, before_pt=6, after_pt=0)


def p_bullet(lead_bold: str, rest_text: str) -> str:
    """Đoạn liệt kê dấu gạch ngang chuẩn mục 1.2.4.3 QĐ 309: thụt đầu dòng 1,0 cm."""
    if lead_bold:
        runs = _r("- ", size_pt=13) + _r(lead_bold, bold=True, size_pt=13) + _r(rest_text, size_pt=13)
    else:
        runs = _r(f"- {rest_text}", size_pt=13)
    return _p_runs(runs, align="both", first_line=CM_1, line_spacing=288, before_pt=6, after_pt=0)


def h_chapter(chap_num: int, chap_title_upper: str, first_in_section: bool = False) -> str:
    """Tiêu đề Chương chuẩn mục 1.2.4.1 QĐ 309: Sang trang mới, chữ HOA, đậm, cỡ 14, căn giữa, 2 dòng, không dấu chấm/hai chấm."""
    line1 = _p_runs(
        _r(f"CHƯƠNG {chap_num}", bold=True, size_pt=14),
        align="center", first_line=0, line_spacing=288, before_pt=0, after_pt=0,
        page_break_before=(not first_in_section), keep_next=True,
    )
    line2 = _p_runs(
        _r(chap_title_upper.upper(), bold=True, size_pt=14),
        align="center", first_line=0, line_spacing=288, before_pt=6, after_pt=6, keep_next=True,
    )
    return line1 + line2


def h_front_title(title_upper: str, page_break: bool = True) -> str:
    """Tiêu đề các trang đầu (MỤC LỤC, DANH SÁCH BẢNG, BÁO CÁO TIẾN ĐỘ...) cỡ 14pt, HOA, đậm, căn giữa."""
    return _p_runs(
        _r(title_upper.upper(), bold=True, size_pt=14),
        align="center", first_line=0, line_spacing=288, before_pt=0, after_pt=6,
        page_break_before=page_break, keep_next=True,
    )


def h_level1(num_str: str, title_upper: str) -> str:
    """Mục cấp 1 (1.1): Sát lề trái (0 cm), chữ HOA, in đậm, cỡ 13, không dấu chấm/hai chấm cuối mục."""
    clean = title_upper.strip().rstrip(".:").upper()
    return _p_runs(
        _r(f"{num_str} {clean}", bold=True, size_pt=13),
        align="left", first_line=0, left=0, line_spacing=288, before_pt=6, after_pt=0, keep_next=True,
    )


def h_level2(num_str: str, title_sentence: str) -> str:
    """Mục cấp 2 (1.1.1): Cách lề trái 1,0 cm, chữ thường, in đậm, cỡ 13, không dấu chấm/hai chấm cuối mục."""
    clean = title_sentence.strip().rstrip(".:")
    return _p_runs(
        _r(f"{num_str} {clean}", bold=True, size_pt=13),
        align="left", first_line=CM_1, left=0, line_spacing=288, before_pt=6, after_pt=0, keep_next=True,
    )


def h_level3(num_str: str, title_sentence: str) -> str:
    """Mục cấp 3 (1.1.1.1): Cách lề trái 1,0 cm, chữ thường, in đậm, cỡ 13, không dấu chấm/hai chấm cuối mục."""
    clean = title_sentence.strip().rstrip(".:")
    return _p_runs(
        _r(f"{num_str} {clean}", bold=True, size_pt=13),
        align="left", first_line=CM_1, left=0, line_spacing=288, before_pt=6, after_pt=0, keep_next=True,
    )


def p_equation(formula_text: str, eq_num: str) -> str:
    """Công thức đánh số trong ngoặc đơn sát lề phải theo chương (ví dụ '(2.1)') chuẩn mục 1.2.5 QĐ 309."""
    left_cell = _p_runs(_r(formula_text, italic=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=4, after_pt=4)
    right_cell = _p_runs(_r(f"({eq_num})", bold=False, size_pt=13), align="right", first_line=0, line_spacing=240, before_pt=4, after_pt=4)
    return (
        '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders/></w:tblPr>'
        '<w:tr>'
        f'<w:tc><w:tcPr><w:tcW w:w="4400" w:type="pct"/></w:tcPr>{left_cell}</w:tc>'
        f'<w:tc><w:tcPr><w:tcW w:w="600" w:type="pct"/></w:tcPr>{right_cell}</w:tc>'
        '</w:tr></w:tbl>'
    )


def tbl_qd309(table_num: str, table_title: str, headers: list[str], rows: list[list[str]],
              right_align_cols: set[int] | None = None, source_text: str = "") -> str:
    """Bảng chuẩn mục 1.2.5 QĐ 309:
    - Tên bảng đặt phía trên bảng, canh trái, cỡ chữ 13.
    - Nội dung bảng cỡ 12pt, cách dòng 1,0 (240), cột số liệu canh phải.
    - Nguồn trích dẫn bên dưới bảng, canh giữa, in nghiêng, cỡ chữ 11.
    """
    right_align_cols = right_align_cols or set()
    caption_top = _p_runs(
        _r(f"Bảng {table_num} ", bold=True, size_pt=13) + _r(table_title.strip().rstrip("."), bold=False, size_pt=13),
        align="left", first_line=0, line_spacing=240, before_pt=6, after_pt=3, keep_next=True,
    )
    borders = (
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    cell_mar = '<w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>'
    xml = [caption_top, f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>{borders}{cell_mar}</w:tblPr>']

    xml.append("<w:tr><w:trPr><w:tblHeader/></w:trPr>")
    for h in headers:
        xml.append(
            "<w:tc>"
            + _p_runs(_r(h, bold=True, size_pt=12), align="center", first_line=0, line_spacing=240, before_pt=2, after_pt=2)
            + "</w:tc>"
        )
    xml.append("</w:tr>")

    for r in rows:
        xml.append("<w:tr><w:trPr><w:cantSplit/></w:trPr>")
        for idx, cell in enumerate(r):
            al = "right" if idx in right_align_cols else "left"
            xml.append(
                "<w:tc>"
                + _p_runs(_r(str(cell), bold=False, size_pt=12), align=al, first_line=0, line_spacing=240, before_pt=2, after_pt=2)
                + "</w:tc>"
            )
        xml.append("</w:tr>")
    xml.append("</w:tbl>")

    if source_text:
        xml.append(
            _p_runs(
                _r(f"(Nguồn: {source_text})", italic=True, size_pt=11),
                align="center", first_line=0, line_spacing=240, before_pt=3, after_pt=4,
            )
        )
    return "".join(xml)


def fig_qd309(rel_id: str, doc_pr_id: int, fig_num: str, fig_title: str,
              source_text: str = "", cx: int = 5000000, cy: int = 2450000) -> str:
    """Hình chuẩn mục 1.2.5 QĐ 309:
    - In line with text, canh giữa, không khung viền ngoài.
    - Tên hình đặt phía dưới hình, canh giữa, cỡ chữ 13.
    - Nguồn đặt phía dưới tên hình, canh giữa, in nghiêng, cỡ chữ 11.
    """
    drawing = (
        '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="40" w:line="240" w:lineRule="auto"/>'
        '<w:keepNext/></w:pPr><w:r><w:drawing>'
        '<wp:inline distT="0" distB="0" distL="0" distR="0">'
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
    cap = _p_runs(
        _r(f"Hình {fig_num} ", bold=True, size_pt=13) + _r(fig_title.strip().rstrip("."), bold=False, size_pt=13),
        align="center", first_line=0, line_spacing=240, before_pt=3, after_pt=2,
    )
    src = ""
    if source_text:
        src = _p_runs(
            _r(f"(Nguồn: {source_text})", italic=True, size_pt=11),
            align="center", first_line=0, line_spacing=240, before_pt=2, after_pt=4,
        )
    return drawing + cap + src


def p_ref_runs(runs_xml: str) -> str:
    """Mục tài liệu tham khảo chuẩn 1.2.7 QĐ 309: cách dòng 1,0, từ dòng thứ 2 lùi vào 1,0 cm (hanging indent 567 twips)."""
    return _p_runs(runs_xml, align="both", first_line=0, left=CM_1, hanging=CM_1, line_spacing=240, before_pt=4, after_pt=0)


def _sect_pr(footer_rel_id: str | None = None, num_fmt: str | None = None, start_at: int | None = None) -> str:
    """Section properties chuẩn khổ A4 và lề QĐ 309 (Trái 3,5 cm; Phải 2,0 cm; Trên/Dưới 2,5 cm; Header/Footer 1,0 cm)."""
    f_ref = f'<w:footerReference w:type="default" r:id="{footer_rel_id}"/>' if footer_rel_id else ""
    if num_fmt and start_at is not None:
        pg_num = f'<w:pgNumType w:fmt="{num_fmt}" w:start="{start_at}"/>'
    elif num_fmt:
        pg_num = f'<w:pgNumType w:fmt="{num_fmt}"/>'
    else:
        pg_num = ""
    return (
        f'<w:sectPr>{f_ref}'
        f'<w:pgSz w:w="{PAGE_W}" w:h="{PAGE_H}"/>'
        f'<w:pgMar w:top="{MARGIN_TOP}" w:right="{MARGIN_RIGHT}" w:bottom="{MARGIN_BOTTOM}" '
        f'w:left="{MARGIN_LEFT}" w:header="{HEADER_DIST}" w:footer="{FOOTER_DIST}" w:gutter="0"/>'
        f'{pg_num}</w:sectPr>'
    )


def _section_break_paragraph(footer_rel_id: str | None = None, num_fmt: str | None = None, start_at: int | None = None) -> str:
    return f'<w:p><w:pPr>{_sect_pr(footer_rel_id, num_fmt, start_at)}</w:pPr></w:p>'


def _build_cover_pages(report_subtitle: str) -> list[str]:
    """Trang bìa chính & Trang bìa phụ (Không tính số trang theo mục 1.1 QĐ 309)."""
    out: list[str] = []
    for is_sub in (False, True):
        out.append(_p_runs(_r("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=2, page_break_before=is_sub))
        out.append(_p_runs(_r("TRƯỜNG ĐẠI HỌC NAM CẦN THƠ", bold=True, size_pt=14), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=4))
        out.append(_p_runs(_r("KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=36))

        out.append(_p_runs(_r("PHAN QUỐC DUY", bold=True, size_pt=14), align="center", first_line=0, line_spacing=240, before_pt=24, after_pt=36))

        out.append(_p_runs(
            _r("XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG", bold=True, size_pt=16),
            align="center", first_line=0, line_spacing=288, before_pt=12, after_pt=24,
        ))

        out.append(_p_runs(_r("BÁO CÁO ĐỒ ÁN CƠ SỞ 2", bold=True, size_pt=14), align="center", first_line=0, line_spacing=240, before_pt=18, after_pt=6))
        out.append(_p_runs(_r(report_subtitle, italic=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=28))
        out.append(_p_runs(_r("Ngành: Công nghệ thông tin", bold=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=6))
        out.append(_p_runs(_r("Mã số sinh viên: 235019   —   Lớp: DH23TIN05", bold=False, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=36))

        if is_sub:
            info_tbl = (
                '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders/></w:tblPr>'
                '<w:tr>'
                '<w:tc><w:tcPr><w:tcW w:w="2200" w:type="pct"/></w:tcPr></w:tc>'
                '<w:tc><w:tcPr><w:tcW w:w="2800" w:type="pct"/></w:tcPr>'
                + _p_runs(_r("GIẢNG VIÊN HƯỚNG DẪN", bold=True, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=6, after_pt=4)
                + _p_runs(_r("ThS. Võ Văn Phúc", bold=True, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=0, after_pt=16)
                + _p_runs(_r("SINH VIÊN THỰC HIỆN", bold=True, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=6, after_pt=4)
                + _p_runs(_r("Phan Quốc Duy (MSSV: 235019)", bold=False, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=0, after_pt=4)
                + _p_runs(_r("Lớp: DH23TIN05 — Khóa: 2023 – 2027", bold=False, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=0, after_pt=24)
                + '</w:tc></w:tr></w:tbl>'
            )
            out.append(info_tbl)
        else:
            out.append(_p_runs(_r("", size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=72, after_pt=36))

        out.append(_p_runs(_r("Cần Thơ, Tháng 12 năm 2026", bold=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=36, after_pt=0))
    return out


# =============================================================================
# 3. NỘI DUNG CHUNG: BÁO CÁO TIẾN ĐỘ, DANH MỤC, CHƯƠNG 1, CHƯƠNG 2 & TLTK
# =============================================================================
def _build_progress_section() -> list[str]:
    """Phần Báo cáo Tiến độ thực hiện Đồ án Cơ sở 2 tính đến đợt kiểm tra 13–14/12/2026."""
    s: list[str] = []
    s.append(h_front_title("BÁO CÁO TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CƠ SỞ 2", page_break=False))
    s.append(_p_runs(_r("(Tổng hợp tiến độ thực hiện tính đến đợt kiểm tra ngày 13 – 14/12/2026)", italic=True, size_pt=13), align="center", first_line=0, line_spacing=240, before_pt=0, after_pt=8))

    s.append(p_body("Em tên là Phan Quốc Duy (Mã số sinh viên: 235019, Lớp: DH23TIN05), sinh viên thực hiện đề tài Đồ án cơ sở 2 “Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng” dưới sự hướng dẫn của ThS. Võ Văn Phúc. Tính đến đợt báo cáo giữa kỳ ngày 13 – 14/12/2026, em đã hoàn thành trọn vẹn 3 giai đoạn đầu tiên (9/15 hạng mục công việc từ G1.1 đến G3.3 trên Sổ theo dõi tiến độ của lớp, đạt 60,0% tổng khối lượng toàn đồ án) và hoàn thiện bản thảo Chương 1 cùng Chương 2 theo đúng quy định trình bày tại Quyết định số 309/QĐ-ĐHNCT."))
    s.append(p_bullet("Kho mã nguồn và bộ dữ liệu thực nghiệm công khai trên GitHub: ", "https://github.com/Phanquocduy-23/movierec-ai-recommender"))
    s.append(p_bullet("Tóm tắt tỷ lệ hoàn thành từng giai đoạn trên Sổ theo dõi lớp: ", "Giai đoạn 1 đạt 100%; Giai đoạn 2 đạt 100%; Giai đoạn 3 đạt 100%; Tổng tiến độ đạt 60% (9/15 hạng mục hoàn thành, vượt trước kế hoạch dự kiến)."))

    s.append(tbl_qd309(
        "0.1",
        "Bảng tổng hợp chi tiết kết quả thực hiện các hạng mục từ G1.1 đến G3.3 và kế hoạch tiếp theo",
        ["Mã CV", "Giai đoạn (Tuần)", "Nội dung công việc chi tiết", "Sản phẩm đầu ra thực tế trên GitHub", "Trạng thái (% Tiến độ)"],
        [
            ["G1.1", "GĐ 1 (Tuần 1)", "Xác định bài toán học máy, biến mục tiêu, chỉ số đánh giá và lập đề cương", "Bản Đề cương đề tài Mẫu C1 đã nộp xác nhận (docs/)", "Hoàn thành (100%)"],
            ["G1.2", "GĐ 1 (Tuần 1)", "Nghiên cứu lý thuyết thuật toán lọc cộng tác, láng giềng gần nhất và phân rã ma trận", "Báo cáo Chương 1 và Chương 2 chuẩn QĐ 309/QĐ-ĐHNCT", "Hoàn thành (100%)"],
            ["G1.3", "GĐ 1 (Tuần 1)", "Khảo sát nguồn dữ liệu MovieLens, dựng môi trường Python/Jupyter và kho Git", "backend/requirements.txt, ml/download_data.py, kho GitHub", "Hoàn thành (100%)"],
            ["G2.1", "GĐ 2 (Tuần 2)", "Thu thập bộ dữ liệu MovieLens và phân tích khám phá dữ liệu (EDA)", "notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb và biểu đồ phân phối", "Hoàn thành (100%)"],
            ["G2.2", "GĐ 2 (Tuần 2)", "Làm sạch dữ liệu, khử trùng lặp, tách năm phát hành và chia tập 70/15/15", "ml/prepare_data.py, data/processed/train.csv, val.csv, test.csv", "Hoàn thành (100%)"],
            ["G2.3", "GĐ 2 (Tuần 3)", "Trích xuất đặc trưng (Feature Engineering/Embedding) và xây dựng mô hình cơ sở", "movie_features.csv, user_features.csv, svd_embeddings.npz, artifacts/baseline/", "Hoàn thành (100%)"],
            ["G3.1", "GĐ 3 (Tuần 4)", "Huấn luyện mô hình chính (Biased SVD) và so sánh với 3 thuật toán đối chứng", "notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb, artifacts/models/*.pkl", "Hoàn thành (100%)"],
            ["G3.2", "GĐ 3 (Tuần 5)", "Tinh chỉnh siêu tham số (Grid Search), chống quá khớp (3-Fold Cross-Validation)", "before_after_optimization.md, cv_results.csv (SVD RMSE = 0,8721)", "Hoàn thành (100%)"],
            ["G3.3", "GĐ 3 (Tuần 6)", "Xây dựng ứng dụng Web Demo trực quan hóa kết quả dự báo và điều phối 3 nhánh", "Ứng dụng FastAPI + ReactJS + CSDL 14 bảng chuẩn hóa 3NF chạy thực tế", "Hoàn thành (100%)"],
            ["G4.1–G4.3", "GĐ 4 (Tuần 7)", "Đánh giá chi tiết trên tập kiểm tra, phân tích lỗi dự báo, đóng gói và quay video demo", "18/18 kịch bản kiểm thử Pytest đã đạt; chuẩn bị quay video demo hoàn chỉnh", "Kế hoạch 01–07/01/2027"],
            ["G5.1–G5.3", "GĐ 5 (Tuần 8)", "Hoàn thiện quyển báo cáo 6 chương theo góp ý của GVHD, in ấn, ghi đĩa CD và bảo vệ", "Quyển báo cáo chính thức, đĩa CD mã nguồn và bộ trang chiếu bảo vệ", "Kế hoạch 04–15/01/2027"],
        ],
        source_text="Trích xuất từ Sổ theo dõi tiến độ Đồ án cơ sở 2 lớp DH23TIN05, tháng 12/2026",
    ))
    return s


def _build_abbreviations_and_lists(is_full: bool) -> list[str]:
    s: list[str] = []
    # Mục lục tổng quát
    s.append(h_front_title("MỤC LỤC", page_break=True))
    toc_items = [
        ("BÁO CÁO TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CƠ SỞ 2", "i"),
        ("DANH SÁCH BẢNG", "iii"),
        ("DANH SÁCH HÌNH", "iv"),
        ("DANH MỤC TỪ VIẾT TẮT", "v"),
        ("CHƯƠNG 1  GIỚI THIỆU", "1"),
        ("    1.1 ĐẶT VẤN ĐỀ VÀ LÝ DO CHỌN ĐỀ TÀI", "1"),
        ("    1.2 MỤC TIÊU NGHIÊN CỨU", "2"),
        ("    1.3 ĐỐI TƯỢNG VÀ PHẠM VI NGHIÊN CỨU", "3"),
        ("    1.4 PHƯƠNG PHÁP NGHIÊN CỨU", "4"),
        ("    1.5 Ý NGHĨA KHOA HỌC VÀ THỰC TIỄN CỦA ĐỀ TÀI", "4"),
        ("    1.6 BỐ CỤC CỦA BÁO CÁO", "5"),
        ("CHƯƠNG 2  CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU", "6"),
        ("    2.1 TỔNG QUAN VỀ HỆ THỐNG GỢI Ý", "6"),
        ("    2.2 PHƯƠNG PHÁP XẾP HẠNG THEO ĐỘ PHỔ BIẾN CÓ TRỌNG SỐ BAYES", "9"),
        ("    2.3 PHƯƠNG PHÁP LỌC CỘNG TÁC DỰA TRÊN LÁNG GIỀNG GẦN NHẤT", "10"),
        ("    2.4 PHƯƠNG PHÁP PHÂN RÃ MA TRẬN TRONG KHÔNG GIAN NHÂN TỐ TIỀM ẨN", "13"),
        ("    2.5 PHƯƠNG PHÁP KIỂM ĐỊNH MÔ HÌNH VÀ CHỈ SỐ ĐÁNH GIÁ THỰC NGHIỆM", "16"),
        ("    2.6 CƠ SỞ LÝ THUYẾT CÔNG NGHỆ XÂY DỰNG HỆ THỐNG WEB", "19"),
    ]
    if is_full:
        toc_items += [
            ("CHƯƠNG 3  GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU", "21"),
            ("CHƯƠNG 4  PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", "24"),
            ("CHƯƠNG 5  KẾT QUẢ ĐỀ TÀI", "30"),
            ("CHƯƠNG 6  KẾT LUẬN VÀ KIẾN NGHỊ", "36"),
            ("TÀI LIỆU THAM KHẢO", "38"),
        ]
    else:
        toc_items.append(("TÀI LIỆU THAM KHẢO", "21"))

    for title, pg in toc_items:
        is_bold = title.startswith("CHƯƠNG") or title.isupper()
        row_tbl = (
            '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders/></w:tblPr><w:tr>'
            f'<w:tc><w:tcPr><w:tcW w:w="4500" w:type="pct"/></w:tcPr>{_p_runs(_r(title, bold=is_bold, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=3, after_pt=2)}</w:tc>'
            f'<w:tc><w:tcPr><w:tcW w:w="500" w:type="pct"/></w:tcPr>{_p_runs(_r(pg, bold=is_bold, size_pt=13), align="right", first_line=0, line_spacing=240, before_pt=3, after_pt=2)}</w:tc>'
            '</w:tr></w:tbl>'
        )
        s.append(row_tbl)

    # Danh sách bảng
    s.append(h_front_title("DANH SÁCH BẢNG", page_break=True))
    tbl_list = [
        "Bảng 0.1  Bảng tổng hợp chi tiết kết quả thực hiện các hạng mục từ G1.1 đến G3.3 và kế hoạch tiếp theo",
        "Bảng 1.1  Phạm vi chức năng của website gợi ý phim cá nhân hóa theo ba nhóm tác nhân",
        "Bảng 2.1  So sánh các hướng tiếp cận chính trong hệ thống gợi ý",
        "Bảng 2.2  Đối sánh đặc trưng toán học và vận hành của bốn thuật toán thực nghiệm trong đề tài",
    ]
    if is_full:
        tbl_list += [
            "Bảng 3.1  Đối sánh và lựa chọn bộ dữ liệu huấn luyện hệ thống gợi ý",
            "Bảng 3.2  Phân tích thuộc tính đặc trưng và miền giá trị biên của bộ dữ liệu MovieLens",
            "Bảng 4.1  Phân tích vai trò và quyền hạn của các tác nhân trong hệ thống",
            "Bảng 4.2  Đặc tả chi tiết ba ca sử dụng cốt lõi của hệ thống",
            "Bảng 4.3  Thiết kế lược đồ vật lý 14 bảng chuẩn hóa 3NF trong PostgreSQL",
            "Bảng 5.1  Kết quả đối sánh mô hình chính Biased SVD với ba thuật toán đối chứng trên tập kiểm tra",
            "Bảng 5.2  Kết quả so sánh trước và sau tối ưu siêu tham số kết hợp kiểm định chéo 3-Fold",
            "Bảng 5.3  Danh mục các chức năng ứng dụng Web đã triển khai hoàn chỉnh",
            "Bảng 5.4  Kết quả kiểm thử phân vùng tương đương, giá trị biên và 18 kịch bản tự động",
        ]
    for item in tbl_list:
        s.append(_p_runs(_r(item, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=4, after_pt=2))

    # Danh sách hình
    s.append(h_front_title("DANH SÁCH HÌNH", page_break=True))
    fig_list = [
        "Hình 2.1  Sơ đồ phân loại các hướng tiếp cận trong hệ thống gợi ý và phạm vi trọng tâm của đề tài",
        "Hình 2.2  Lưu đồ nguyên lý dự đoán điểm của lọc cộng tác theo mục (Item-KNN) và phân rã ma trận (Biased SVD)",
    ]
    if is_full:
        fig_list += [
            "Hình 4.1  Sơ đồ ca sử dụng tổng quát của hệ thống gợi ý phim cá nhân hóa MovieRec",
            "Hình 4.2  Sơ đồ hoạt động quy trình điều phối gợi ý ba nhánh và xử lý khởi đầu lạnh",
            "Hình 4.3  Sơ đồ kiến trúc tổng thể ba tầng của hệ thống phần mềm",
            "Hình 4.4  Sơ đồ lớp các mô hình học máy và dịch vụ điều phối gợi ý",
            "Hình 4.5  Lược đồ cơ sở dữ liệu quan hệ 14 bảng chuẩn hóa 3NF",
            "Hình 5.1  Phân bố tần suất điểm đánh giá từ 0,5 đến 5,0 sao trong bộ dữ liệu MovieLens",
            "Hình 5.2  Phân phối đuôi dài của số lượt đánh giá theo từng bộ phim",
            "Hình 5.3  So sánh sai số dự đoán điểm RMSE và MAE trên tập kiểm tra",
            "Hình 5.4  Đối sánh sai số RMSE và độ lệch quá khớp trước và sau khi tối ưu siêu tham số",
        ]
    for item in fig_list:
        s.append(_p_runs(_r(item, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=4, after_pt=2))

    # Danh mục từ viết tắt (chuẩn Bảng ký hiệu của ThS. Võ Văn Phúc)
    s.append(h_front_title("DANH MỤC TỪ VIẾT TẮT", page_break=True))
    s.append(tbl_qd309(
        "0.2",
        "Danh mục các chữ viết tắt và thuật ngữ chuyên ngành sử dụng trong báo cáo",
        ["Chữ viết tắt", "Thuật ngữ tiếng Anh đầy đủ", "Nghĩa tiếng Việt chuẩn xác"],
        [
            ["AI", "Artificial Intelligence", "Trí tuệ nhân tạo"],
            ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
            ["CDM", "Conceptual Data Model", "Mô hình dữ liệu khái niệm"],
            ["CF", "Collaborative Filtering", "Lọc cộng tác"],
            ["CSDL", "Database", "Cơ sở dữ liệu"],
            ["CV", "Cross-Validation", "Kiểm định chéo"],
            ["EDA", "Exploratory Data Analysis", "Phân tích khám phá dữ liệu"],
            ["ERD", "Entity-Relationship Diagram", "Sơ đồ thực thể – quan hệ"],
            ["FK", "Foreign Key", "Khóa ngoại"],
            ["JWT", "JSON Web Token", "Mã thông báo xác thực Web định dạng JSON"],
            ["KNN", "K-Nearest Neighbors", "Thuật toán K láng giềng gần nhất"],
            ["LDM", "Logical Data Model", "Mô hình dữ liệu logic"],
            ["MAE", "Mean Absolute Error", "Sai số tuyệt đối trung bình"],
            ["ORM", "Object-Relational Mapping", "Ánh xạ hướng đối tượng – quan hệ"],
            ["PDM", "Physical Data Model", "Mô hình dữ liệu vật lý"],
            ["PK", "Primary Key", "Khóa chính"],
            ["REST", "Representational State Transfer", "Kiến trúc truyền tải trạng thái đại diện"],
            ["RMSE", "Root Mean Squared Error", "Căn bậc hai sai số toàn phương trung bình"],
            ["SGD", "Stochastic Gradient Descent", "Hạ gradient ngẫu nhiên"],
            ["SVD", "Singular Value Decomposition", "Phân rã giá trị kỳ dị / Phân rã ma trận nhân tố ẩn"],
            ["UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất"],
            ["WR", "Weighted Rating", "Điểm xếp hạng trung bình có trọng số Bayes"],
        ],
    ))
    return s


# =============================================================================
# 4. CHƯƠNG 1: GIỚI THIỆU (CHUẨN MẪU QĐ 309)
# =============================================================================
def _build_chapter_1() -> list[str]:
    c: list[str] = []
    c.append(h_chapter(1, "GIỚI THIỆU", first_in_section=True))

    c.append(h_level1("1.1", "ĐẶT VẤN ĐỀ VÀ LÝ DO CHỌN ĐỀ TÀI"))
    c.append(p_body("Trong kỷ nguyên chuyển đổi số, các nền tảng cung cấp nội dung giải trí và điện ảnh trực tuyến lưu trữ hàng chục nghìn đến hàng trăm nghìn tác phẩm thuộc nhiều thể loại, quốc gia và giai đoạn lịch sử khác nhau. Sự phong phú về quy mô kho dữ liệu mang lại nhiều lựa chọn cho khán giả nhưng đồng thời tạo ra bài toán quá tải thông tin (information overload). Khi đối diện với một danh mục gồm gần mười nghìn bộ phim, người dùng thường gặp khó khăn trong việc tự tìm kiếm và lựa chọn tác phẩm thực sự phù hợp với sở thích cá nhân."))
    c.append(p_body("Các công cụ tra cứu truyền thống như tìm kiếm theo từ khóa tiêu đề, lọc theo thể loại hoặc sắp xếp theo mức độ phổ biến chỉ giải quyết được một phần nhu cầu khám phá nội dung. Chức năng tìm kiếm từ khóa đòi hỏi người dùng phải biết trước tên bộ phim cần tìm; bộ lọc theo thể loại vẫn trả về hàng nghìn kết quả có chất lượng không đồng đều; trong khi bảng xếp hạng phim thịnh hành lại hiển thị cùng một danh sách tĩnh cho mọi khán giả mà bỏ qua sự khác biệt về thị hiếu thẩm mỹ của từng cá nhân (Ricci và cộng sự, 2015)."))
    c.append(p_body("Để khắc phục hạn chế trên, hệ thống gợi ý (Recommender System) sử dụng các thuật toán Trí tuệ nhân tạo và Học máy đã trở thành thành phần cốt lõi của các dịch vụ trực tuyến hiện đại. Trong số các hướng tiếp cận, phương pháp lọc cộng tác (Collaborative Filtering) dựa trên đánh giá tường minh của người dùng chứng minh hiệu quả vượt trội nhờ khả năng tự động phát hiện quy luật tương đồng về thị hiếu giữa cộng đồng khán giả và giữa các bộ phim mà không phụ thuộc vào việc biên tập thủ công siêu dữ liệu nội dung (Koren, Bell và Volinsky, 2009). Tuy nhiên, việc triển khai một hệ thống lọc cộng tác vào ứng dụng Web thực tế đặt ra nhiều bài toán kỹ thuật quan trọng: xử lý ma trận tương tác có độ thưa rất cao (trên 98%), giải quyết tình huống người dùng mới chưa có lịch sử đánh giá (khởi đầu lạnh – cold-start), cập nhật gợi ý tức thời ngay khi người dùng vừa chấm điểm mới mà không làm gián đoạn dịch vụ, đồng thời giải thích minh bạch lý do gợi ý trên giao diện trực quan."))
    c.append(p_body("Xuất phát từ nhu cầu thực tiễn và ý nghĩa học thuật nêu trên, em lựa chọn thực hiện đề tài Đồ án cơ sở 2: “Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng”. Đề tài kết hợp chặt chẽ giữa quy trình thực nghiệm học máy chuẩn xác trên bộ dữ liệu MovieLens với quy trình phân tích, thiết kế và xây dựng hệ thống phần mềm Web hoàn chỉnh."))

    c.append(h_level1("1.2", "MỤC TIÊU NGHIÊN CỨU"))
    c.append(h_level2("1.2.1", "Mục tiêu tổng quát"))
    c.append(p_body("Nghiên cứu cơ sở lý thuyết, thực nghiệm định lượng các thuật toán lọc cộng tác và xây dựng hoàn chỉnh một hệ thống website gợi ý phim cá nhân hóa cho phép người dùng tra cứu kho phim, chấm điểm đánh giá, quản lý danh sách muốn xem và nhận danh sách phim đề xuất phù hợp riêng với thị hiếu cá nhân theo thời gian thực."))

    c.append(h_level2("1.2.2", "Mục tiêu cụ thể"))
    c.append(p_bullet("Về mặt cơ sở lý luận và thực nghiệm Trí tuệ nhân tạo: ", "Xây dựng quy trình tiền xử lý, làm sạch dữ liệu, trích xuất đặc trưng và phân chia tập dữ liệu theo thời gian của từng người dùng (70% huấn luyện, 15% xác thực, 15% kiểm tra) chống rò rỉ dữ liệu tương lai trên bộ dữ liệu chuẩn MovieLens. Cài đặt và đối sánh mô hình chính Phân rã ma trận có thiên lệch (Biased SVD) với ba thuật toán đối chứng gồm Xếp hạng trọng số Bayes (Popularity Weighted Rating), Lọc cộng tác theo người dùng (User-based KNN) và Lọc cộng tác theo mục (Item-based KNN); tinh chỉnh siêu tham số bằng tìm kiếm lưới (Grid Search), kiểm soát hiện tượng quá khớp bằng điều chuẩn L2 và kiểm định chéo K-Fold; đánh giá toàn diện trên cả hai nhóm độ đo sai số dự đoán điểm (RMSE, MAE) và chất lượng xếp hạng danh sách (Precision@10, Recall@10, độ phủ danh mục Coverage)."))
    c.append(p_bullet("Về mặt thiết kế cơ sở dữ liệu và kiến trúc phần mềm: ", "Phân tích yêu cầu theo ngôn ngữ mô hình hóa thống nhất (UML), thiết kế cơ sở dữ liệu quan hệ chuẩn hóa 3NF gồm 14 bảng trên hệ quản trị PostgreSQL thông qua SQLAlchemy ORM, đảm bảo tách biệt hoàn toàn không gian định danh người dùng nghiên cứu MovieLens (ml:<id>) với tài khoản người dùng thực đăng ký trên website (web:<id>)."))
    c.append(p_bullet("Về mặt xây dựng ứng dụng Web và phục vụ gợi ý trực tuyến: ", "Phát triển hệ thống Backend REST API bằng FastAPI và giao diện Frontend bằng ReactJS phục vụ ba nhóm tác nhân (Khách truy cập, Người dùng thành viên, Quản trị viên); xây dựng cơ chế điều phối gợi ý thích ứng ba pha xử lý trơn tru bài toán người dùng mới, hỗ trợ giải thích lý do gợi ý, quản lý vòng đời phiên bản mô hình (huấn luyện chạy nền, kiểm định tự động và khôi phục phiên bản cũ) và kiểm thử tự động toàn bộ luồng nghiệp vụ."))

    c.append(h_level1("1.3", "ĐỐI TƯỢNG VÀ PHẠM VI NGHIÊN CỨU"))
    c.append(h_level2("1.3.1", "Đối tượng nghiên cứu"))
    c.append(p_body("Đối tượng nghiên cứu trọng tâm của đề tài bao gồm: (1) Các thuật toán lọc cộng tác dựa trên láng giềng gần nhất (User-based KNN, Item-based KNN sử dụng độ đo tương đồng Cosine hiệu chỉnh), thuật toán phân rã ma trận nhân tố tiềm ẩn có thiên lệch (Biased SVD) và phương pháp ước lượng trung bình trọng số Bayes; (2) Phương pháp thiết kế giao thức thực nghiệm đánh giá hệ thống gợi ý trên dữ liệu phản hồi tường minh; và (3) Kiến trúc tích hợp mô hình học máy vào ứng dụng Web đa tầng sử dụng ReactJS, FastAPI và PostgreSQL."))

    c.append(h_level2("1.3.2", "Phạm vi dữ liệu thực nghiệm"))
    c.append(p_body("Đề tài sử dụng bộ dữ liệu chuẩn học thuật MovieLens bản latest-small do nhóm nghiên cứu GroupLens thuộc Đại học Minnesota (Hoa Kỳ) công bố (Harper và Konstan, 2015). Bộ dữ liệu bao gồm 100.836 lượt đánh giá trên thang điểm từ 0,5 đến 5,0 sao (bước nhảy 0,5 sao) của 610 người dùng đối với 9.742 bộ phim thuộc 20 nhãn thể loại, kèm theo dấu thời gian đánh giá (Unix timestamp) và bảng ánh xạ mã định danh sang cơ sở dữ liệu điện ảnh quốc tế IMDb và TMDB."))

    c.append(h_level2("1.3.3", "Phạm vi chức năng phần mềm"))
    c.append(p_body("Hệ thống website được triển khai hoàn chỉnh ở quy mô ứng dụng Web Client – Server chạy độc lập, phục vụ đầy đủ ba nhóm tác nhân được tổng hợp trong Bảng 1.1."))

    c.append(tbl_qd309(
        "1.1",
        "Phạm vi chức năng của website gợi ý phim cá nhân hóa theo ba nhóm tác nhân",
        ["STT", "Tác nhân", "Phạm vi các nhóm chức năng cung cấp trên hệ thống"],
        [
            ["1", "Khách truy cập (Guest)", "Duyệt danh mục 9.742 bộ phim, tìm kiếm tức thời theo tiêu đề, lọc đa tiêu chí (thể loại, thập niên, ngưỡng số lượt chấm), xem bảng xếp hạng trọng số Bayes, xem chi tiết phim, trailer, biểu đồ phân bố điểm cộng đồng, đối chiếu độ tương đồng giữa hai bộ phim và nhận danh sách gợi ý theo độ phổ biến."],
            ["2", "Người dùng thành viên (User)", "Đăng ký, đăng nhập xác thực JWT, chấm điểm mới hoặc chỉnh sửa/xóa điểm đánh giá (0,5 – 5,0 sao), viết bình luận nhận xét (hỗ trợ gắn nhãn ẩn nội dung tiết lộ cốt truyện), quản lý danh sách phim muốn xem kèm ghi chú, nhận danh sách gợi ý cá nhân hóa điều phối tự động giữa Biased SVD và Item-based KNN kèm lời giải thích, đối sánh song song ba mô hình gợi ý, nhận thông báo trạng thái AI và sao lưu/khôi phục hồ sơ cá nhân."],
            ["3", "Quản trị viên (Admin)", "Xem bảng điều khiển thống kê toàn hệ thống, nhật ký phục vụ gợi ý thời gian thực, quản lý danh mục phim và thể loại, quản lý tài khoản người dùng theo biểu mẫu Chính – Chi tiết, kiểm duyệt bình luận, nạp gói dữ liệu MovieLens có kiểm tra mã băm SHA-256, cấu hình siêu tham số kích hoạt huấn luyện mô hình chạy nền, kích hoạt hoặc khôi phục phiên bản mô hình và tra cứu bảng kết quả thực nghiệm."],
        ],
        source_text="Tổng hợp từ đặc tả yêu cầu phần mềm của đề tài, 2026",
    ))

    c.append(h_level1("1.4", "PHƯƠNG PHÁP NGHIÊN CỨU"))
    c.append(h_level2("1.4.1", "Phương pháp nghiên cứu lý thuyết"))
    c.append(p_body("Thu thập, phân tích và tổng hợp các công trình khoa học nền tảng về hệ thống gợi ý, thuật toán lọc cộng tác dựa trên mục của Sarwar và cộng sự (2001), kỹ thuật phân rã ma trận trong cuộc thi Netflix Prize của Koren, Bell và Volinsky (2009), giáo trình hệ thống gợi ý của Ricci và cộng sự (2015) và Aggarwal (2016), cùng các tài liệu kỹ thuật chính thức của FastAPI, SQLAlchemy, PostgreSQL và ReactJS."))

    c.append(h_level2("1.4.2", "Phương pháp thực nghiệm định lượng"))
    c.append(p_body("Thiết lập quy trình thực nghiệm học máy có khả năng tái lập hoàn toàn (reproducible pipeline) với hạt giống ngẫu nhiên cố định. Dữ liệu đánh giá của từng người dùng được sắp xếp theo trình tự thời gian thực tế để chia thành ba tập độc lập (Train, Validation, Test). Quá trình chọn siêu tham số tối ưu được thực hiện nghiêm ngặt trên tập Validation kết hợp kiểm định chéo 3-Fold nhằm đánh giá độ ổn định và định lượng mức giảm hiện tượng quá khớp trước khi đo kiểm một lần duy nhất trên tập Test."))

    c.append(h_level2("1.4.3", "Phương pháp phát triển và kiểm thử phần mềm"))
    c.append(p_body("Áp dụng quy trình phát triển phần mềm hướng mô hình hóa UML và thiết kế cơ sở dữ liệu theo ba mức (Khái niệm CDM, Logic LDM, Vật lý PDM đạt chuẩn 3NF). Chất lượng phần mềm được kiểm chứng bằng phương pháp phân vùng tương đương, phân tích giá trị biên và bộ 18 kịch bản kiểm thử tích hợp tự động bằng khung kiểm thử Pytest."))

    c.append(h_level1("1.5", "Ý NGHĨA KHOA HỌC VÀ THỰC TIỄN CỦA ĐỀ TÀI"))
    c.append(p_body("Về mặt khoa học và học thuật, đề tài làm sáng tỏ sự đánh đổi giữa độ chính xác dự đoán điểm (RMSE, MAE), chất lượng xếp hạng danh sách ngắn (Precision@10, Recall@10) và độ phủ danh mục (Coverage) khi đối sánh các mô hình nhớ dữ liệu láng giềng (User-KNN, Item-KNN) với mô hình nhân tố tiềm ẩn (Biased SVD) trên ma trận thưa thực tế. Về mặt thực tiễn kỹ thuật, đề tài đề xuất kiến trúc kết hợp bổ trợ giữa Biased SVD (độ chính xác dự đoán cao cho người dùng đã có trong mô hình) và Item-based KNN (cá nhân hóa tức thời cho hồ sơ điểm vừa cập nhật kèm lời giải thích trực quan) cùng nhánh dự phòng trọng số Bayes, tạo nên một ứng dụng Web gợi ý hoàn chỉnh, phản hồi nhanh dưới 100 mili-giây và không gián đoạn khi huấn luyện lại mô hình."))

    c.append(h_level1("1.6", "BỐ CỤC CỦA BÁO CÁO"))
    c.append(p_body("Ngoài phần Mở đầu, Danh mục bảng biểu, hình vẽ và Tài liệu tham khảo, nội dung chính của quyển báo cáo Đồ án cơ sở 2 được tổ chức thành 6 chương theo đúng quy định của Khoa Công nghệ thông tin – Trường Đại học Nam Cần Thơ:"))
    c.append(p_bullet("Chương 1 – Giới thiệu: ", "Trình bày bối cảnh thực tiễn, lý do chọn đề tài, mục tiêu nghiên cứu, đối tượng và phạm vi nghiên cứu, phương pháp nghiên cứu, ý nghĩa đề tài và bố cục báo cáo."))
    c.append(p_bullet("Chương 2 – Cơ sở lý luận và phương pháp nghiên cứu: ", "Trình bày nền tảng toán học của hệ thống gợi ý, công thức trọng số Bayes, lọc cộng tác User-based KNN, Item-based KNN (Cosine hiệu chỉnh), phân rã ma trận Biased SVD, kỹ thuật điều chuẩn chống quá khớp, kiểm định chéo K-Fold, bộ chỉ số đánh giá và cơ sở công nghệ phát triển ứng dụng Web."))
    c.append(p_bullet("Chương 3 – Giới thiệu tổng quan đề tài nghiên cứu: ", "Phân tích, đối sánh và lựa chọn bộ dữ liệu MovieLens, khảo sát thống kê khám phá (EDA), miền giá trị biên của thuộc tính và đặc tả quy trình tiền xử lý, trích xuất đặc trưng."))
    c.append(p_bullet("Chương 4 – Phân tích và thiết kế hệ thống: ", "Xác định tác nhân, yêu cầu chức năng và phi chức năng, mô hình hóa hệ thống bằng các sơ đồ UML (Ca sử dụng, Hoạt động, Kiến trúc, Lớp) và thiết kế cơ sở dữ liệu 14 bảng chuẩn hóa 3NF."))
    c.append(p_bullet("Chương 5 – Kết quả đề tài: ", "Trình bày kết quả thực nghiệm bốn thuật toán, bảng đối sánh trước và sau tối ưu siêu tham số, giải thích hiện tượng thực nghiệm, kết quả triển khai giao diện Web và kết quả kiểm thử phần mềm."))
    c.append(p_bullet("Chương 6 – Kết luận và kiến nghị: ", "Tổng kết mức độ hoàn thành các mục tiêu đề ra, chỉ rõ hạn chế còn tồn tại và đề xuất hướng phát triển tiếp theo của đề tài."))
    return c


# =============================================================================
# 5. CHƯƠNG 2: CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU (CHUYÊN SÂU CHUẨN QĐ 309)
# =============================================================================
def _build_chapter_2(register_img_fn) -> list[str]:
    c: list[str] = []
    c.append(h_chapter(2, "CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU", first_in_section=False))

    # --- 2.1 ---
    c.append(h_level1("2.1", "TỔNG QUAN VỀ HỆ THỐNG GỢI Ý"))
    c.append(h_level2("2.1.1", "Khái niệm và phát biểu bài toán toán học của hệ thống gợi ý"))
    c.append(p_body("Hệ thống gợi ý (Recommender System) là một lớp các hệ thống lọc thông tin thông minh sử dụng dữ liệu lịch sử tương tác hoặc đặc trưng mô tả để ước lượng mức độ quan tâm của một người dùng đối với những mục nội dung (items) mà người dùng đó chưa từng tiếp cận, từ đó chủ động đề xuất danh sách các mục phù hợp nhất (Ricci và cộng sự, 2015). Trong lĩnh vực điện ảnh trực tuyến, mỗi mục nội dung tương ứng với một bộ phim trong kho lưu trữ."))
    c.append(p_body("Xét tập hợp gồm M người dùng U = {u_1, u_2, ..., u_M} và tập hợp gồm N bộ phim I = {i_1, i_2, ..., i_N}. Mối quan hệ tương tác đánh giá tường minh giữa người dùng và bộ phim được biểu diễn thông qua ma trận đánh giá R có kích thước M × N, trong đó phần tử r_{u,i} biểu thị điểm số mà người dùng u đã chấm cho bộ phim i trên thang đo xác định [r_{min}, r_{max}] (trong bộ dữ liệu MovieLens là [0,5; 5,0] với bước nhảy 0,5 sao). Do mỗi người dùng thực tế chỉ xem và chấm điểm một phần rất nhỏ số phim trong kho danh mục, phần lớn các ô trong ma trận R ở trạng thái khuyết giá trị. Tập hợp các cặp (u, i) đã có điểm đánh giá được ký hiệu là K = {(u, i) | r_{u,i} đã biết}. Mức độ thưa của dữ liệu (Data Sparsity) được xác định theo công thức (2.1):"))
    c.append(p_equation("Độ thưa = 1 - |K| / (|U| × |I|)", "2.1"))
    c.append(p_body("Trong đó: |K| là tổng số lượt đánh giá đã quan sát được, |U| = M là tổng số người dùng và |I| = N là tổng số bộ phim trong hệ thống. Từ ma trận thưa R, bài toán của hệ thống gợi ý được chia thành hai nhiệm vụ có liên hệ mật thiết:"))
    c.append(p_bullet("Bài toán dự đoán điểm đánh giá (Rating Prediction): ", "Xây dựng hàm xấp xỉ f(u, i) = r_hat_{u,i} nhằm ước lượng chính xác nhất giá trị điểm mà người dùng u sẽ chấm cho một bộ phim i chưa từng xem ((u, i) không thuộc K), sao cho sai số giữa điểm dự đoán r_hat_{u,i} và điểm thực tế r_{u,i} trên tập kiểm tra là nhỏ nhất."))
    c.append(p_bullet("Bài toán xếp hạng danh sách gợi ý Top-N (Top-N Recommendation): ", "Với một người dùng mục tiêu u, hệ thống chấm điểm toàn bộ tập phim ứng viên chưa xem I \\ I_u (với I_u là tập phim u đã đánh giá), sau đó trích xuất danh sách có thứ tự gồm N bộ phim có điểm kỳ vọng cao nhất nhằm tối đa hóa tỷ lệ phim thực sự được người dùng yêu thích."))

    c.append(h_level2("2.1.2", "Phân loại các hướng tiếp cận trong hệ thống gợi ý"))
    c.append(p_body("Theo phân loại kinh điển của Aggarwal (2016) và Ricci và cộng sự (2015), các thuật toán gợi ý được chia thành bốn nhóm phương pháp chính dựa trên bản chất nguồn dữ liệu khai thác, được minh họa tổng quan tại Hình 2.1 và đối sánh chi tiết trong Bảng 2.1."))

    register_img_fn(
        EDA_FIG_DIR / "ch2_phan_loai_he_goi_y.png",
        "2.1",
        "Sơ đồ phân loại các hướng tiếp cận trong hệ thống gợi ý và phạm vi trọng tâm của đề tài",
        "Tổng hợp theo Aggarwal, 2016",
    )

    c.append(tbl_qd309(
        "2.1",
        "So sánh các hướng tiếp cận chính trong hệ thống gợi ý",
        ["Hướng tiếp cận", "Nguồn dữ liệu đầu vào", "Ưu điểm nổi bật", "Hạn chế cần khắc phục"],
        [
            ["Gợi ý phi cá nhân hóa (Popularity / Bayesian WR)", "Số lượt chấm và điểm trung bình toàn cục của từng bộ phim", "Tính toán đơn giản, hoạt động ngay lập tức cho khách vãng lai chưa có lịch sử đánh giá", "Không có tính cá nhân hóa; mọi người dùng nhận cùng một danh sách phim phổ biến"],
            ["Lọc dựa trên nội dung (Content-based Filtering)", "Siêu dữ liệu mô tả phim (thể loại, đạo diễn, diễn viên, tóm tắt) và hồ sơ người dùng", "Gợi ý được phim mới chưa có lượt chấm; không phụ thuộc vào dữ liệu của người dùng khác", "Dễ rơi vào vùng chuyên môn hóa quá mức (chỉ gợi ý mãi một kiểu phim giống hệt phim cũ); đòi hỏi gán nhãn nội dung phong phú"],
            ["Lọc cộng tác (Collaborative Filtering – CF)", "Ma trận lịch sử đánh giá r(u, i) của cộng đồng người dùng trên các bộ phim", "Không cần siêu dữ liệu phức tạp; có khả năng phát hiện sở thích tiềm ẩn liên thể loại với độ chính xác cao", "Chịu ảnh hưởng bởi độ thưa dữ liệu và bài toán khởi đầu lạnh khi người dùng mới hoặc phim mới chưa có điểm"],
            ["Hệ thống gợi ý lai (Hybrid Systems)", "Kết hợp ma trận đánh giá cộng đồng với đặc trưng nội dung hoặc quy tắc chuyển nhánh", "Bù đắp điểm yếu khởi đầu lạnh bằng nhánh dự phòng trong khi vẫn giữ chất lượng cá nhân hóa cao", "Kiến trúc điều phối và quản lý vòng đời mô hình phức tạp hơn so với mô hình đơn lẻ"],
        ],
        source_text="Tổng hợp từ Ricci và cộng sự, 2015; Aggarwal, 2016",
    ))

    c.append(h_level2("2.1.3", "Các thách thức cốt lõi trong lọc cộng tác"))
    c.append(p_bullet("Thách thức về độ thưa dữ liệu (Data Sparsity): ", "Trên thực tế, tỷ lệ ô trống trong ma trận đánh giá thường vượt quá 98%. Hai người dùng có cùng sở thích điện ảnh vẫn có thể có rất ít bộ phim chấm điểm trùng nhau trực tiếp, khiến các phép đo tương đồng truyền thống dễ bị nhiễu hoặc không xác định được láng giềng."))
    c.append(p_bullet("Thách thức khởi đầu lạnh (Cold-start Problem): ", "Bao gồm hai khía cạnh: người dùng mới (new user) vừa đăng ký tài khoản có tập đánh giá rỗng I_u = ∅ nên mô hình lọc cộng tác chưa có cơ sở suy luận; và bộ phim mới (new item) vừa thêm vào danh mục chưa nhận được lượt đánh giá nào nên vector tương tác bằng không."))
    c.append(p_bullet("Thách thức thiên lệch thang điểm cá nhân (User Rating Bias): ", "Mỗi khán giả có thói quen cho điểm khác nhau: khán giả hào phóng thường chấm từ 4,0 đến 5,0 sao cho phim đạt yêu cầu, trong khi khán giả khắt khe chỉ chấm từ 2,5 đến 3,5 sao. Nếu không chuẩn hóa độ lệch này trước khi tính tương đồng hoặc phân rã ma trận, mô hình sẽ đánh giá sai mức độ yêu thích thực sự."))
    c.append(p_bullet("Thách thức quá khớp trên không gian số chiều lớn (Overfitting): ", "Khi số lượng tham số tiềm ẩn lớn nhưng số lượng mẫu quan sát trên mỗi người dùng hạn chế, mô hình rất dễ học thuộc nhiễu của tập huấn luyện, dẫn đến sai số thấp trên tập huấn luyện nhưng sai số cao khi dự báo trên dữ liệu mới."))

    c.append(h_level2("2.1.4", "Tổng quan các công trình nghiên cứu liên quan"))
    c.append(p_body("Thuật ngữ lọc cộng tác được Resnick và cộng sự (1994) đặt nền móng thông qua hệ thống GroupLens gợi ý bài viết tin tức dựa trên độ tương đồng Pearson giữa các người dùng (User-based CF). Tuy nhiên, khi quy mô người dùng tăng lên hàng triệu tài khoản, việc tìm láng giềng giữa các người dùng gặp nút thắt lớn về chi phí tính toán. Năm 2001, Sarwar và cộng sự công bố công trình mang tính bước ngoặt về lọc cộng tác dựa trên mục (Item-based Collaborative Filtering), chứng minh rằng mối quan hệ tương đồng giữa các bộ phim ổn định hơn nhiều so với người dùng và độ đo Cosine hiệu chỉnh (Adjusted Cosine) giúp giảm đáng kể sai số dự đoán."))
    c.append(p_body("Bước tiến lớn tiếp theo được đánh dấu bởi cuộc thi Netflix Prize (2006 – 2009), trong đó Koren, Bell và Volinsky (2009) chứng minh các mô hình phân rã ma trận nhân tố tiềm ẩn có điều chuẩn và tích hợp thành phần thiên lệch (Biased Matrix Factorization / Funk-SVD) vượt qua các phương pháp láng giềng truyền thống về chỉ số RMSE trên ma trận thưa. Bên cạnh đó, Harper và Konstan (2015) chuẩn hóa và công bố bộ dữ liệu MovieLens, tạo lập thước đo đối chuẩn khách quan cho cộng đồng nghiên cứu hệ thống gợi ý toàn cầu. Kế thừa các kết quả nghiên cứu này, đề tài triển khai đồng thời bốn phương pháp (Popularity WR, User-based KNN, Item-based KNN và Biased SVD) để vừa đối chứng thực nghiệm chặt chẽ, vừa kết hợp thành cơ chế điều phối ba nhánh trên ứng dụng Web."))

    # --- 2.2 ---
    c.append(h_level1("2.2", "PHƯƠNG PHÁP XẾP HẠNG THEO ĐỘ PHỔ BIẾN CÓ TRỌNG SỐ BAYES"))
    c.append(h_level2("2.2.1", "Nguyên lý ước lượng trung bình co về kỳ vọng toàn cục"))
    c.append(p_body("Trong bài toán xây dựng mô hình cơ sở (Baseline) và phục vụ người dùng mới, nếu chỉ xếp hạng phim theo điểm trung bình cộng đơn thuần R_i, những bộ phim chỉ có 1 hoặc 2 lượt đánh giá tuyệt đối 5,0 sao sẽ chiếm vị trí đầu bảng một cách thiếu tin cậy về mặt thống kê. Ngược lại, nếu chỉ xếp theo tổng số lượt đánh giá v_i, các bộ phim bom tấn có chất lượng trung bình nhưng đông người xem sẽ lấn át các tác phẩm xuất sắc. Để dung hòa hai yếu tố này, đề tài áp dụng công thức ước lượng trung bình có trọng số Bayes (Bayesian Weighted Rating – tương tự quy chuẩn xếp hạng Top 250 của IMDb) được xác định theo công thức (2.2):"))
    c.append(p_equation("WR_i = [v_i / (v_i + m)] × R_i + [m / (v_i + m)] × C", "2.2"))
    c.append(p_body("Trong đó: WR_i là điểm xếp hạng trọng số Bayes của bộ phim i; v_i là tổng số lượt đánh giá mà phim i nhận được trong tập huấn luyện; R_i là điểm đánh giá trung bình cộng của phim i; C là điểm đánh giá trung bình toàn cục trên toàn bộ các bản ghi trong tập huấn luyện; và m > 0 là siêu tham số ngưỡng số lượt đánh giá tối thiểu (hệ số làm mịn)."))

    c.append(h_level2("2.2.2", "Ý nghĩa toán học và vai trò trong hệ thống"))
    c.append(p_body("Xét dưới góc độ thống kê Bayes, công thức (2.2) tương đương với kỳ vọng hậu nghiệm khi đặt phân phối tiên nghiệm có kỳ vọng C với trọng số tương đương m quan sát giả định. Khi một bộ phim có rất ít lượt đánh giá (v_i << m), tỷ số v_i / (v_i + m) tiến về 0 nên điểm WR_i được kéo mạnh về mức trung bình an toàn C của toàn hệ thống. Ngược lại, khi bộ phim đã được cộng đồng kiểm chứng với số lượt đánh giá lớn (v_i >> m), tỷ số v_i / (v_i + m) tiến về 1 và điểm WR_i hội tụ về đúng điểm trung bình thực tế R_i. Trong đề tài, mô hình này đóng hai vai trò: làm mốc chuẩn phi cá nhân hóa để đo mức cải thiện của các mô hình lọc cộng tác, đồng thời làm nhánh gợi ý mặc định an toàn cho khách chưa đăng nhập hoặc tài khoản mới chưa có điểm đánh giá."))

    # --- 2.3 ---
    c.append(h_level1("2.3", "PHƯƠNG PHÁP LỌC CỘNG TÁC DỰA TRÊN LÁNG GIỀNG GẦN NHẤT"))
    c.append(h_level2("2.3.1", "Lọc cộng tác dựa trên người dùng (User-based KNN)"))
    c.append(p_body("Lọc cộng tác dựa trên người dùng xuất phát từ giả định rằng những khán giả có lịch sử cho điểm tương đồng nhau trong quá khứ sẽ tiếp tục có chung thị hiếu ở tương lai (Resnick và cộng sự, 1994). Gọi I_{u,v} = I_u ∩ I_v là tập các bộ phim mà cả hai người dùng u và v đều đã chấm điểm, và gọi μ_u, μ_v lần lượt là điểm trung bình cá nhân của người dùng u và người dùng v. Độ tương đồng Cosine đã quy tâm theo trung bình người dùng (tương đương hệ số tương quan Pearson trên tập giao) giữa hai người dùng u và v được xác định bởi công thức (2.3):"))
    c.append(p_equation("sim_user(u, v) = [∑_{i ∈ I_{u,v}} (r_{u,i} - μ_u)(r_{v,i} - μ_v)] / [√(∑_{i ∈ I_{u,v}} (r_{u,i} - μ_u)^2) × √(∑_{i ∈ I_{u,v}} (r_{v,i} - μ_v)^2)]", "2.3"))
    c.append(p_body("Trong đó: r_{u,i} và r_{v,i} là điểm của người dùng u và v chấm cho phim i. Sau khi xác định được tập N_k(u; i) gồm tối đa k người dùng láng giềng có độ tương đồng dương lớn nhất với u và đã từng chấm điểm cho phim mục tiêu i, điểm dự đoán của người dùng u đối với phim i được tính theo trung bình lệch có trọng số kèm hệ số co (shrinkage) theo công thức (2.4):"))
    c.append(p_equation("r_hat_{u,i}^{(UserKNN)} = μ_u + [∑_{v ∈ N_k(u; i)} sim_user(u, v) × (r_{v,i} - μ_v)] / [∑_{v ∈ N_k(u; i)} |sim_user(u, v)| + β]", "2.4"))
    c.append(p_body("Trong đó: β ≥ 0 là hệ số co (shrinkage) giúp giảm phương sai dự đoán khi tổng trọng số tương đồng giữa các láng giềng quá nhỏ trên vùng dữ liệu thưa. Trong đề tài, User-based KNN được cài đặt làm thuật toán đối chứng thứ hai bên cạnh Popularity WR và Item-based KNN."))

    c.append(h_level2("2.3.2", "Lọc cộng tác dựa trên mục sử dụng Cosine hiệu chỉnh (Item-based KNN)"))
    c.append(p_body("Khác với User-based KNN tìm láng giềng giữa các người dùng, phương pháp Item-based KNN tìm mối quan hệ tương đồng trực tiếp giữa các bộ phim (Sarwar và cộng sự, 2001). Nếu sử dụng độ đo Cosine thông thường trên vector điểm gốc, phép tính sẽ không xét đến sự khác biệt về thang cho điểm giữa người dễ tính và người khó tính. Để khắc phục triệt để vấn đề này, điểm đánh giá của mỗi người dùng u được trừ đi trung bình cá nhân μ_u của chính người dùng đó trước khi tính góc giữa hai vector phim. Gọi U_{i,j} là tập hợp những người dùng đã đánh giá cả hai bộ phim i và j; độ tương đồng Cosine hiệu chỉnh (Adjusted Cosine Similarity) s_{i,j} giữa phim i và phim j được định nghĩa theo công thức (2.5):"))
    c.append(p_equation("s_{i,j} = [∑_{u ∈ U_{i,j}} (r_{u,i} - μ_u)(r_{u,j} - μ_u)] / [√(∑_{u ∈ U} (r_{u,i} - μ_u)^2) × √(∑_{u ∈ U} (r_{u,j} - μ_u)^2)]", "2.5"))
    c.append(p_body("Trong đó: r_{u,i} - μ_u là độ lệch điểm của phim i so với mức trung bình của người dùng u. Để loại bỏ nhiễu từ các bộ phim có quá ít lượt chấm, hệ thống chỉ giữ lại các láng giềng có số lượt đánh giá tối thiểu đạt ngưỡng quy định và có độ tương đồng s_{i,j} > 0. Với mỗi bộ phim i, mô hình trích xuất tập N_k(i) gồm k bộ phim láng giềng gần nhất và lưu trữ dưới dạng ma trận thưa nén theo hàng (Compressed Sparse Row – CSR). Khi cần dự đoán điểm cho người dùng u trên phim i dựa trên hồ sơ điểm hiện tại P_u = {(j, r_{u,j})} của người đó, điểm dự đoán được tính theo công thức (2.6):"))
    c.append(p_equation("r_hat_{u,i}^{(ItemKNN)} = μ_u + [∑_{j ∈ N_k(i) ∩ I_u} s_{i,j} × (r_{u,j} - μ_u)] / [∑_{j ∈ N_k(i) ∩ I_u} |s_{i,j}| + β]", "2.6"))
    c.append(p_body("Trong đó: N_k(i) ∩ I_u là tập các bộ phim láng giềng của phim i mà người dùng u đã thực sự chấm điểm, và β ≥ 0 là hệ số co điều chuẩn. Công thức (2.6) mang lại hai ưu thế kiến trúc đặc biệt quan trọng khi tích hợp lên website trực tuyến:"))
    c.append(p_bullet("Khả năng cá nhân hóa tức thời cho tài khoản Web mới (Online Profile Scoring): ", "Ma trận tương đồng giữa các bộ phim S = [s_{i,j}] chỉ phụ thuộc vào kho phim đã huấn luyện. Do đó, ngay khi một tài khoản mới trên website vừa chấm điểm từ 1 đến 4 bộ phim đầu tiên, phép nhân ma trận thưa trong công thức (2.6) tính ra ngay lập tức danh sách gợi ý cá nhân hóa trong vài mili-giây mà không cần huấn luyện lại toàn bộ hệ thống."))
    c.append(p_bullet("Khả năng giải thích kết quả gợi ý (Explainable AI): ", "Từ các số hạng đóng góp lớn nhất s_{i,j} × (r_{u,j} - μ_u) trong tử số của công thức (2.6), hệ thống trích xuất trực tiếp tên các bộ phim j trong lịch sử của người dùng đã dẫn tới gợi ý phim i (ví dụ: “Gợi ý phim này vì bạn đã đánh giá cao The Matrix và Inception”). Nguyên lý đối sánh hai nhánh Item-KNN và Biased SVD được thể hiện trực quan tại Hình 2.2."))

    register_img_fn(
        EDA_FIG_DIR / "ch2_nguyen_ly_knn_svd.png",
        "2.2",
        "Lưu đồ nguyên lý dự đoán điểm của lọc cộng tác theo mục (Item-KNN) và phân rã ma trận (Biased SVD)",
        "Thiết kế minh họa của tác giả dựa trên Sarwar và cộng sự, 2001; Koren và cộng sự, 2009",
    )

    # --- 2.4 ---
    c.append(h_level1("2.4", "PHƯƠNG PHÁP PHÂN RÃ MA TRẬN TRONG KHÔNG GIAN NHÂN TỐ TIỀM ẨN"))
    c.append(h_level2("2.4.1", "Mô hình nhân tố tiềm ẩn tích hợp độ thiên lệch (Biased SVD)"))
    c.append(p_body("Các phương pháp láng giềng dựa trên bộ nhớ (User-KNN, Item-KNN) hoạt động dựa trên sự trùng khớp trực tiếp các mục đã chấm điểm nên bị giới hạn khi ma trận rất thưa. Phương pháp phân rã ma trận (Matrix Factorization) khắc phục triệt để hạn chế này bằng cách ánh xạ đồng thời cả người dùng lẫn bộ phim vào một không gian vector nhân tố tiềm ẩn (Latent Factor Space) chung có số chiều f << min(|U|, |I|) (Koren, Bell và Volinsky, 2009). Mỗi chiều tiềm ẩn đại diện cho một đặc trưng ngữ nghĩa ẩn học tự động từ dữ liệu (chẳng hạn mức độ hành động – kịch tính, chiều sâu tâm lý, phong cách nghệ thuật hay thập niên điện ảnh)."))
    c.append(p_body("Trong mô hình Phân rã ma trận có thiên lệch (Biased SVD / Funk-SVD), mỗi người dùng u được biểu diễn bởi vector tiềm ẩn p_u ∈ R^f kèm tham số thiên lệch cá nhân b_u ∈ R; mỗi bộ phim i được biểu diễn bởi vector tiềm ẩn q_i ∈ R^f kèm tham số thiên lệch chất lượng phim b_i ∈ R. Điểm đánh giá dự đoán r_hat_{u,i} được xác định bằng tổng của thành phần thiên lệch tĩnh và tích vô hướng tương tác cá nhân hóa theo công thức (2.7):"))
    c.append(p_equation("r_hat_{u,i}^{(SVD)} = μ + b_u + b_i + p_u^T q_i = μ + b_u + b_i + ∑_{l=1}^{f} p_{u,l} × q_{i,l}", "2.7"))
    c.append(p_body("Trong đó: μ là điểm trung bình toàn cục của tập huấn luyện; b_u phản ánh độ lệch cố hữu của người dùng u so với trung bình chung (dương nếu người dùng dễ tính, âm nếu khắt khe); b_i phản ánh uy tín chung của bộ phim i so với mặt bằng toàn kho phim; và tích vô hướng p_u^T q_i đo lường mức độ tương hợp sâu giữa thị hiếu tiềm ẩn của người dùng u với đặc tính tiềm ẩn của bộ phim i."))

    c.append(h_level2("2.4.2", "Hàm mất mát điều chuẩn L2 và thuật toán tối ưu hạ gradient ngẫu nhiên"))
    c.append(p_body("Vì ma trận đánh giá R khuyết trên 98% số phần tử, phép phân rã giá trị kỳ dị đại số tuyến tính cổ điển không thể áp dụng trực tiếp nếu không điền khống các ô trống (việc điền giá trị 0 hoặc trung bình làm sai lệch nghiêm trọng cấu trúc dữ liệu và gây chi phí tính toán bậc ba). Thay vào đó, mô hình Biased SVD chỉ cực tiểu hóa tổng bình phương sai số trực tiếp trên tập các đánh giá đã quan sát được K, kết hợp thành phần phạt điều chuẩn L2 (Tikhonov regularization) nhằm kiểm soát độ lớn của tham số và chống hiện tượng quá khớp theo hàm mục tiêu (2.8):"))
    c.append(p_equation("min_{b_*, p_*, q_*} ∑_{(u,i) ∈ K} [ (r_{u,i} - μ - b_u - b_i - p_u^T q_i)^2 + λ (b_u^2 + b_i^2 + ||p_u||_2^2 + ||q_i||_2^2) ]", "2.8"))
    c.append(p_body("Trong đó: λ ≥ 0 (tương ứng tham số reg_all trong thư viện huấn luyện) là hệ số điều chuẩn L2 và ||·||_2 là chuẩn Euclid. Bài toán tối ưu không lồi (2.8) được giải hiệu quả bằng thuật toán Hạ gradient ngẫu nhiên (Stochastic Gradient Descent – SGD) duyệt qua từng mẫu đánh giá (u, i, r_{u,i}) ∈ K trong E vòng lặp (epochs). Đặt sai số dự đoán tức thời tại mẫu (u, i) là e_{u,i} = r_{u,i} - r_hat_{u,i}^{(SVD)}, các tham số được cập nhật ngược hướng đạo hàm riêng với tốc độ học γ > 0 (lr_all) theo hệ quy tắc (2.9):"))
    c.append(p_equation("b_u ← b_u + γ (e_{u,i} - λ b_u);   b_i ← b_i + γ (e_{u,i} - λ b_i);   p_u ← p_u + γ (e_{u,i} q_i - λ p_u);   q_i ← q_i + γ (e_{u,i} p_u - λ q_i)", "2.9"))
    c.append(p_body("Trong đó: γ là tốc độ học (learning rate), λ là hệ số điều chuẩn và e_{u,i} là phần dư dự đoán. Sau khi quá trình huấn luyện hội tụ, toàn bộ bộ tham số (μ, b_u, b_i, P, Q) được trích xuất thành mảng số thực NumPy liên tục trong bộ nhớ, cho phép tính điểm dự đoán đồng loạt của một người dùng trên toàn bộ 9.742 bộ phim chỉ bằng một phép nhân ma trận – vector duy nhất Q · p_u trong thời gian dưới 2 mili-giây. Bảng 2.2 tổng hợp so sánh toàn diện bốn thuật toán được cài đặt thực nghiệm trong đề tài."))

    c.append(tbl_qd309(
        "2.2",
        "Đối sánh đặc trưng toán học và vận hành của bốn thuật toán thực nghiệm trong đề tài",
        ["Tiêu chí đối sánh", "Popularity WR (Baseline)", "User-based KNN (Đối chứng 2)", "Item-based KNN (Đối chứng 3)", "Biased SVD (Mô hình chính)"],
        [
            ["Nhóm phương pháp", "Thống kê Bayes phi cá nhân hóa", "Lọc cộng tác theo láng giềng người dùng", "Lọc cộng tác theo láng giềng bộ phim", "Phân rã ma trận nhân tố tiềm ẩn"],
            ["Siêu tham số chính", "Ngưỡng lượt chấm tối thiểu m", "Số láng giềng k, hệ số co β", "Số láng giềng k, hệ số co β", "Số chiều ẩn f, số vòng lặp E, γ, λ"],
            ["Độ chính xác trên dữ liệu thưa", "Thấp nhất (chỉ phản ánh xu hướng đám đông)", "Khá (nhạy cảm khi hai người ít phim chung)", "Tốt (quan hệ tương đồng phim ổn định)", "Cao nhất (học biểu diễn ngữ nghĩa ẩn)"],
            ["Phản hồi với điểm mới trên Web", "Cập nhật bộ đếm tức thời", "Cần tính lại tương đồng với mọi người dùng", "Cá nhân hóa tức thời từ hồ sơ P_u", "Cần người dùng đã xuất hiện trong lần huấn luyện"],
            ["Khả năng giải thích lý do gợi ý", "Theo thứ hạng phổ biến chung", "“Những người giống bạn cũng thích”", "“Vì bạn đã chấm điểm cao phim X, Y”", "Theo mức đóng góp của các chiều nhân tố ẩn"],
            ["Vai trò trong kiến trúc Web", "Pha 1: Phục vụ khách / tài khoản 0 điểm", "Mô hình đối chứng học thuật trong thực nghiệm", "Pha 2: Phục vụ hồ sơ mới sửa điểm & giải thích", "Pha 3: Mô hình chủ lực cho hồ sơ ổn định"],
        ],
        source_text="Phân tích và tổng hợp của tác giả, 2026",
    ))

    # --- 2.5 ---
    c.append(h_level1("2.5", "PHƯƠNG PHÁP KIỂM ĐỊNH MÔ HÌNH VÀ CHỈ SỐ ĐÁNH GIÁ THỰC NGHIỆM"))
    c.append(h_level2("2.5.1", "Giao thức chia tập theo thời gian, tìm kiếm lưới và kiểm định chéo chống quá khớp"))
    c.append(p_body("Để đánh giá trung thực năng lực dự báo tương lai của hệ thống gợi ý, việc chia tập dữ liệu ngẫu nhiên toàn cục có thể gây hiện tượng rò rỉ dữ liệu thời gian (data leakage) khi mô hình vô tình sử dụng các lượt chấm điểm ở tương lai để dự đoán hành vi trong quá khứ của cùng một người dùng. Do đó, đề tài áp dụng giao thức chia tập theo trình tự thời gian của từng người dùng (Per-user Temporal Split): toàn bộ lịch sử đánh giá của mỗi người dùng u được sắp xếp tăng dần theo dấu thời gian, trong đó 70% đánh giá sớm nhất đưa vào tập Huấn luyện (Train), 15% tiếp theo đưa vào tập Xác thực (Validation) và 15% gần nhất đưa vào tập Kiểm tra (Test)."))
    c.append(p_body("Trên tập Huấn luyện và Xác thực, phương pháp Tìm kiếm lưới siêu tham số (Grid Search) kết hợp Kiểm định chéo K phần (K-Fold Cross-Validation, với K = 3) được sử dụng để lựa chọn cấu hình tối ưu và kiểm chứng tính ổn định thống kê. Bên cạnh đó, để định lượng trực tiếp hiệu quả chống quá khớp của hệ số điều chuẩn L2 (λ) và hệ số co (β), đề tài theo dõi độ chênh lệch quá khớp (Overfitting Gap) giữa sai số trên tập kiểm tra và tập huấn luyện theo công thức (2.10):"))
    c.append(p_equation("Δ_overfit = RMSE_Test - RMSE_Train", "2.10"))
    c.append(p_body("Trong đó: RMSE_Train là sai số đo trên tập dữ liệu đã dùng để khớp mô hình và RMSE_Test là sai số đo trên tập kiểm tra độc lập. Một quy trình tối ưu siêu tham số hiệu quả phải đồng thời làm giảm RMSE_Test và thu hẹp đáng kể độ lệch Δ_overfit."))

    c.append(h_level2("2.5.2", "Nhóm chỉ số đánh giá độ chính xác dự đoán điểm (RMSE và MAE)"))
    c.append(p_body("Gọi T là tập hợp các cặp đánh giá hợp lệ trong tập kiểm tra. Hai chỉ số tiêu chuẩn dùng để đo sai số dự đoán điểm liên tục gồm Căn bậc hai sai số toàn phương trung bình (Root Mean Squared Error – RMSE) và Sai số tuyệt đối trung bình (Mean Absolute Error – MAE), lần lượt được xác định theo công thức (2.11) và (2.12):"))
    c.append(p_equation("RMSE = √( (1 / |T|) × ∑_{(u,i) ∈ T} (r_{u,i} - r_hat_{u,i})^2 )", "2.11"))
    c.append(p_equation("MAE = (1 / |T|) × ∑_{(u,i) ∈ T} |r_{u,i} - r_hat_{u,i}|", "2.12"))
    c.append(p_body("Trong đó: |T| là tổng số mẫu kiểm tra, r_{u,i} là điểm thực tế người dùng đã chấm và r_hat_{u,i} là điểm do mô hình dự đoán. Cả hai chỉ số đều cùng đơn vị đo (sao) với thang điểm gốc và có giá trị càng nhỏ càng tốt; tuy nhiên, do bình phương sai số trước khi lấy trung bình, RMSE phạt nặng các trường hợp dự đoán sai lệch lớn hơn so với MAE."))

    c.append(h_level2("2.5.3", "Nhóm chỉ số đánh giá chất lượng xếp hạng danh sách gợi ý và độ phủ"))
    c.append(p_body("Trên giao diện thực tế, người dùng thường chỉ quan tâm tới danh sách K bộ phim đứng đầu (với K = 10). Gọi L_K(u) là danh sách K bộ phim đứng đầu do mô hình đề xuất cho người dùng u (đã loại trừ toàn bộ các phim u đã xem trong dữ liệu huấn luyện), và gọi Rel(u) = {i ∈ T_u | r_{u,i} ≥ τ} là tập các bộ phim thực sự phù hợp với sở thích của người dùng u trong tập kiểm tra với ngưỡng yêu thích τ = 4,0 sao. Độ chính xác tại ngưỡng K (Precision@K) và Độ phủ thu hồi tại ngưỡng K (Recall@K) được tính trung bình trên tập người dùng U_eval có ít nhất một phim yêu thích trong tập kiểm tra theo công thức (2.13) và (2.14):"))
    c.append(p_equation("Precision@K = (1 / |U_eval|) × ∑_{u ∈ U_eval} [ |L_K(u) ∩ Rel(u)| / K ]", "2.13"))
    c.append(p_equation("Recall@K = (1 / |U_eval|) × ∑_{u ∈ U_eval} [ |L_K(u) ∩ Rel(u)| / |Rel(u)| ]", "2.14"))
    c.append(p_body("Trong đó: |L_K(u) ∩ Rel(u)| là số lượng bộ phim trong danh sách gợi ý Top-K khớp đúng với các phim người dùng thực sự chấm từ 4,0 sao trở lên. Ngoài ra, để đánh giá khả năng khai thác kho phim đa dạng và tránh thiên lệch chỉ gợi ý một vài phim bom tấn, chỉ số Độ phủ danh mục (Catalog Coverage) đo tỷ lệ phần trăm số bộ phim khác nhau từng được đề xuất trên tổng số phim có trong tập huấn luyện I_fit theo công thức (2.15):"))
    c.append(p_equation("Coverage = ( | ∪_{u ∈ U_eval} L_K(u) | / |I_fit| ) × 100%", "2.15"))
    c.append(p_body("Trong đó: hợp tập ∪ L_K(u) là tập hợp tất cả các bộ phim duy nhất xuất hiện ít nhất một lần trong danh sách Top-K của bất kỳ người dùng nào."))

    # --- 2.6 ---
    c.append(h_level1("2.6", "CƠ SỞ LÝ THUYẾT CÔNG NGHỆ XÂY DỰNG HỆ THỐNG WEB"))
    c.append(h_level2("2.6.1", "Kiến trúc ứng dụng Web phân tách Client – Server và giao thức REST API"))
    c.append(p_body("Hệ thống phần mềm của đề tài được xây dựng theo kiến trúc ba tầng phân tách rõ ràng: tầng trình diễn phía máy khách sử dụng thư viện ReactJS (ứng dụng trang đơn – Single Page Application) giúp cập nhật giao diện mượt mà không cần tải lại toàn trang; tầng logic nghiệp vụ và suy luận Trí tuệ nhân tạo phía máy chủ sử dụng khung làm việc FastAPI trên ngôn ngữ Python với cơ chế kiểm tra kiểu dữ liệu nghiêm ngặt bằng Pydantic v2; hai tầng giao tiếp thông qua giao thức HTTP theo chuẩn kiến trúc REST (Representational State Transfer) với định dạng dữ liệu JSON chuẩn hóa."))

    c.append(h_level2("2.6.2", "Hệ quản trị cơ sở dữ liệu quan hệ PostgreSQL và ánh xạ ORM SQLAlchemy"))
    c.append(p_body("PostgreSQL là hệ quản trị cơ sở dữ liệu quan hệ nguồn mở mạnh mẽ tuân thủ đầy đủ bốn tính chất giao dịch ACID (Nguyên tử, Nhất quán, Cô lập, Bền vững), hỗ trợ khóa ngoại toàn vẹn tham chiếu, ràng buộc miền giá trị (CHECK constraint) và lập chỉ mục cây B-Tree tốc độ cao. Tầng truy xuất dữ liệu được trừu tượng hóa qua thư viện SQLAlchemy 2.0 ORM kết hợp công cụ quản lý phiên bản lược đồ Alembic, giúp ánh xạ trực tiếp 14 bảng dữ liệu chuẩn hóa 3NF sang các lớp đối tượng Python an toàn, chống tấn công chèn mã độc SQL (SQL Injection)."))

    c.append(h_level2("2.6.3", "Cơ chế xác thực phi trạng thái bằng JSON Web Token và băm mật khẩu Bcrypt"))
    c.append(p_body("Để bảo vệ thông tin tài khoản và phân quyền chặt chẽ giữa người dùng thông thường với quản trị viên, mật khẩu người dùng tuyệt đối không lưu ở dạng văn bản thuần mà được băm một chiều có muối ngẫu nhiên (salted hashing) bằng thuật toán Bcrypt. Khi đăng nhập thành công, máy chủ phát hành chuỗi thẻ xác thực JSON Web Token (JWT) được ký số bằng thuật toán HMAC-SHA256. Ở mỗi yêu cầu truy cập tài nguyên bảo vệ, bộ lọc bảo mật tại tầng máy chủ giải mã chữ ký JWT để trích xuất định danh người dùng và vai trò truy cập, ngăn chặn triệt để lỗ hổng giả mạo tham chiếu đối tượng trực tiếp (IDOR)."))
    return c


# =============================================================================
# 6. CHƯƠNG 3 -> CHƯƠNG 6 (DÙNG CHO QUYỂN ĐẦY ĐỦ 6 CHƯƠNG CHUẨN QĐ 309)
# =============================================================================
def _build_chapters_3_to_6(register_img_fn) -> list[str]:
    c: list[str] = []

    # --- CHƯƠNG 3 ---
    c.append(h_chapter(3, "GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU"))
    c.append(h_level1("3.1", "PHÂN TÍCH VÀ LỰA CHỌN BỘ DỮ LIỆU ĐẦU VÀO"))
    c.append(p_body("Để đảm bảo tính khách quan khoa học khi huấn luyện và kiểm chứng thuật toán lọc cộng tác dựa trên đánh giá người dùng, bộ dữ liệu cần chứa ma trận tương tác nhiều người dùng – nhiều bộ phim kèm dấu thời gian và liên kết siêu dữ liệu quốc tế. Bảng 3.1 trình bày kết quả đối sánh và lý do lựa chọn bộ dữ liệu MovieLens latest-small."))
    c.append(tbl_qd309(
        "3.1",
        "Đối sánh và lựa chọn bộ dữ liệu huấn luyện hệ thống gợi ý",
        ["Bộ dữ liệu", "Đơn vị công bố", "Đặc điểm quy mô và cấu trúc", "Quyết định lựa chọn"],
        [
            ["MovieLens (ml-latest-small)", "GroupLens Research – Đại học Minnesota", "100.836 lượt đánh giá (0,5 – 5,0 sao), 610 người dùng, 9.742 bộ phim, có dấu thời gian và mã IMDb/TMDB", "Được chọn: Quy chuẩn học thuật quốc tế, tái lập thực nghiệm nhanh và liên kết trực tiếp Poster/Trailer"],
            ["Siêu dữ liệu IMDb / TMDB", "IMDb & The Movie Database", "Cung cấp thông tin phim và điểm trung bình cộng đồng, không công khai lịch sử từng người dùng", "Dùng bổ trợ hiển thị ảnh bìa, tóm tắt và trailer; không dùng đơn lẻ để học lọc cộng tác"],
            ["Netflix Prize Dataset", "Netflix (2006 – 2009)", "Hơn 100 triệu lượt đánh giá giai đoạn 1998 – 2005, không kèm thể loại và liên kết IMDb", "Không chọn: Dữ liệu quá cũ, thiếu nhãn thể loại và vượt quá quy mô vận hành máy cá nhân"],
        ],
        source_text="Tổng hợp của tác giả, 2026",
    ))

    c.append(h_level1("3.2", "KHẢO SÁT THUỘC TÍNH VÀ QUY TRÌNH TIỀN XỬ LÝ DỮ LIỆU"))
    c.append(p_body("Kết quả kiểm tra thống kê khám phá dữ liệu (EDA) bằng thư viện Pandas và NumPy cho thấy ma trận tương tác giữa 610 người dùng và 9.742 bộ phim có 100.836 ô có giá trị, tương ứng độ thưa 98,30%, điểm trung bình toàn cục đạt 3,5016 sao và độ lệch chuẩn 1,0425 sao. Chi tiết các trường thuộc tính và miền giá trị biên thực tế được thống kê tại Bảng 3.2."))
    c.append(tbl_qd309(
        "3.2",
        "Phân tích thuộc tính đặc trưng và miền giá trị biên của bộ dữ liệu MovieLens",
        ["Tệp / Thuộc tính", "Ý nghĩa nghiệp vụ", "Kiểu dữ liệu", "Miền giá trị thực tế quan sát", "Xử lý chuẩn hóa trong đề tài"],
        [
            ["ratings.userId", "Mã ẩn danh người dùng MovieLens", "Số nguyên", "Từ 1 đến 610 (mỗi người từ 20 đến 2.698 lượt chấm)", "Gắn tiền tố ml:<id> tách biệt với tài khoản Web web:<id>"],
            ["ratings.movieId", "Mã định danh bộ phim gốc", "Số nguyên", "Từ 1 đến 193.609 (9.724 phim có đánh giá)", "Ánh xạ khóa duy nhất movielens_id trong bảng movies"],
            ["ratings.rating", "Điểm đánh giá tường minh", "Số thực", "Từ 0,5 đến 5,0 sao (bước nhảy 0,5; trung bình 3,50)", "Kiểm tra ràng buộc miền giá trị hợp lệ [0,5; 5,0]"],
            ["ratings.timestamp", "Thời điểm đánh giá (giây Unix)", "Số nguyên 64-bit", "Từ ngày 29/03/1996 đến ngày 24/09/2018", "Sắp xếp tăng dần để chia tập theo thời gian 70/15/15"],
            ["movies.title", "Tiêu đề phim kèm năm phát hành", "Chuỗi ký tự", "Độ dài 2 – 158 ký tự; năm từ 1902 đến 2018", "Dùng biểu thức chính quy tách riêng cột năm phát hành"],
            ["movies.genres", "Chuỗi thể loại ngăn cách dấu '|'", "Chuỗi đa trị", "19 thể loại chuẩn cùng nhãn chưa phân loại", "Chuẩn hóa 1NF thành bảng genres và movie_genres + mã hóa nhị phân đa nhãn"],
        ],
        source_text="Kết quả chạy kịch bản ml/prepare_data.py trên dữ liệu MovieLens, 2026",
    ))
    c.append(p_body("Quy trình tiền xử lý và trích xuất đặc trưng được tự động hóa hoàn toàn qua hai kịch bản ml/prepare_data.py và ml/extract_features_and_baseline.py: (1) Kiểm tra chữ ký băm SHA-256 chống nạp trùng; (2) Loại bỏ bản ghi khuyết khóa hoặc ngoài thang điểm và giữ bản ghi mới nhất nếu trùng cặp (userId, movieId); (3) Chia tập theo thời gian từng người dùng thu được tập Train gồm 70.580 dòng (70%), tập Validation gồm 15.145 dòng (15%) và tập Test gồm 15.111 dòng (15%) với độ chồng lấn bằng 0; (4) Trích xuất ma trận đặc trưng 26 chiều cho 9.742 phim, hồ sơ thống kê cho 610 người dùng và không gian nhúng nhân tố ẩn 25 chiều."))

    # --- CHƯƠNG 4 ---
    c.append(h_chapter(4, "PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG"))
    c.append(h_level1("4.1", "PHÂN TÍCH YÊU CẦU VÀ MÔ HÌNH HÓA HỆ THỐNG BẰNG UML"))
    c.append(p_body("Hệ thống MovieRec được phân tích hướng đối tượng phục vụ ba tác nhân với phân quyền rõ ràng tại Bảng 4.1 và sơ đồ ca sử dụng tổng quát tại Hình 4.1."))
    c.append(tbl_qd309(
        "4.1",
        "Phân tích vai trò và quyền hạn của các tác nhân trong hệ thống",
        ["Tác nhân", "Mô tả vai trò", "Các ca sử dụng chính"],
        [
            ["Khách truy cập", "Người dùng chưa đăng nhập", "Tra cứu, lọc phim đa tiêu chí, xem bảng xếp hạng Bayes, xem chi tiết phim, đối chiếu hai bộ phim, xem gợi ý phổ biến"],
            ["Người dùng thành viên", "Tài khoản đã xác thực JWT", "Kế thừa quyền Khách; chấm/sửa/xóa điểm, bình luận cộng đồng, lưu danh sách muốn xem, nhận gợi ý cá nhân hóa, sao lưu hồ sơ"],
            ["Quản trị viên", "Tài khoản vai trò admin", "Thống kê hệ thống, quản lý phim/thể loại/người dùng, nạp dữ liệu MovieLens, huấn luyện nền và kích hoạt/khôi phục phiên bản mô hình"],
        ],
        source_text="Phân tích hệ thống của tác giả, 2026",
    ))

    register_img_fn(EDA_FIG_DIR / "use_case_diagram.png", "4.1", "Sơ đồ ca sử dụng tổng quát của hệ thống gợi ý phim cá nhân hóa MovieRec", "Thiết kế của tác giả, 2026")

    c.append(tbl_qd309(
        "4.2",
        "Đặc tả chi tiết ba ca sử dụng cốt lõi của hệ thống",
        ["Mã và Tên ca sử dụng", "Tác nhân", "Tiền điều kiện", "Luồng xử lý chính", "Hậu điều kiện và Xử lý ngoại lệ"],
        [
            ["UC04: Chấm điểm và bình luận phim", "Người dùng", "Đã đăng nhập JWT; bộ phim đang kích hoạt", "Người dùng chọn mức sao từ 0,5 đến 5,0 và nhập nhận xét; máy chủ kiểm tra bước nhảy 0,5, lưu bảng ratings, cập nhật bộ đếm phim và dấu thời gian ratings_updated_at", "Điểm ngoài miền trả lỗi 422; hồ sơ người dùng sẵn sàng cho nhánh Item-KNN tức thời"],
            ["UC06: Nhận gợi ý phim cá nhân hóa", "Khách / Người dùng", "Kho phim và mô hình đang hoạt động đã nạp", "Máy chủ kiểm tra lịch sử điểm: nếu 0 điểm chuyển sang Popularity WR; nếu vừa cập nhật điểm mới chuyển sang Item-KNN trực tiếp từ hồ sơ; nếu đã ổn định trong SVD thì phục vụ bằng Biased SVD kèm lời giải thích", "Loại trừ toàn bộ phim đã xem và ghi nhật ký vào bảng recommendation_events"],
            ["UC10: Huấn luyện và phát hành mô hình", "Quản trị viên", "Đăng nhập quyền admin; không có tiến trình huấn luyện khác đang chạy", "Quản trị viên cấu hình siêu tham số và kích hoạt; tiến trình nền ghép dữ liệu ml:<id> và web:<id>, huấn luyện mô hình, kiểm định validate_bundle() trước khi chuyển trạng thái active", "Nếu đang bận trả mã 409; nếu lỗi giữ nguyên mô hình đang phục vụ không gây gián đoạn"],
        ],
        source_text="Đặc tả nghiệp vụ của tác giả, 2026",
    ))

    register_img_fn(EDA_FIG_DIR / "cold_start_flow.png", "4.2", "Sơ đồ hoạt động quy trình điều phối gợi ý ba nhánh và xử lý khởi đầu lạnh", "Thiết kế của tác giả, 2026")

    c.append(h_level1("4.2", "THIẾT KẾ KIẾN TRÚC PHẦN MỀM VÀ SƠ ĐỒ LỚP"))
    c.append(p_body("Hệ thống tuân thủ kiến trúc ba tầng tách biệt gồm tầng giao diện ReactJS 18 (thiết kế theo định hướng phòng chiếu và kho lưu trữ điện ảnh tinh gọn), tầng dịch vụ REST API và điều phối gợi ý FastAPI, cùng tầng lưu trữ PostgreSQL kết hợp kho gói mô hình trên ổ đĩa, được minh họa tại Hình 4.3 và Hình 4.4."))
    register_img_fn(EDA_FIG_DIR / "architecture_diagram.png", "4.3", "Sơ đồ kiến trúc tổng thể ba tầng của hệ thống phần mềm", "Thiết kế của tác giả, 2026")
    register_img_fn(EDA_FIG_DIR / "class_sequence_diagram.png", "4.4", "Sơ đồ lớp các mô hình học máy và dịch vụ điều phối gợi ý", "Thiết kế của tác giả, 2026")

    c.append(h_level1("4.3", "THIẾT KẾ CƠ SỞ DỮ LIỆU QUAN HỆ CHUẨN HÓA 3NF"))
    c.append(p_body("Lược đồ cơ sở dữ liệu được chuẩn hóa nghiêm ngặt từ dạng chuẩn 1NF (tách thuộc tính đa trị thể loại thành bảng movie_genres), đạt chuẩn 2NF (mọi thuộc tính phi khóa phụ thuộc đầy đủ vào khóa chính) và đạt chuẩn 3NF (tách bảng vai trò roles và bảng liên kết movie_links để khử toàn bộ phụ thuộc bắc cầu). Cấu trúc 14 bảng vật lý được tổng hợp tại Bảng 4.3 và sơ đồ liên kết tại Hình 4.5."))
    c.append(tbl_qd309(
        "4.3",
        "Thiết kế lược đồ vật lý 14 bảng chuẩn hóa 3NF trong PostgreSQL",
        ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) và Ràng buộc toàn vẹn", "Chức năng lưu trữ"],
        [
            ["1", "roles", "id", "UNIQUE(name)", "Danh mục vai trò phân quyền (user, admin)"],
            ["2", "users", "id", "FK(role_id), UNIQUE(email), UNIQUE(username)", "Tài khoản người dùng Web (web:<id>) và dấu thời gian sửa điểm"],
            ["3", "genres", "id", "UNIQUE(name)", "Danh mục thể loại điện ảnh chuẩn"],
            ["4", "movies", "id", "UNIQUE(movielens_id)", "Thông tin 9.742 bộ phim, năm phát hành, ảnh bìa và thống kê điểm"],
            ["5", "movie_genres", "(movie_id, genre_id)", "FK(movie_id), FK(genre_id)", "Bảng liên kết nhiều – nhiều giữa phim và thể loại"],
            ["6", "movie_links", "movie_id", "FK(movie_id -> movies.id)", "Liên kết mã định danh quốc tế IMDb và TMDB"],
            ["7", "ratings", "id", "FK(user_id), FK(movie_id), UNIQUE(user_id, movie_id), CHECK(0,5..5,0)", "Điểm đánh giá bước 0,5 sao và nhận xét của người dùng Web"],
            ["8", "watchlist_items", "id", "FK(user_id), FK(movie_id), UNIQUE(user_id, movie_id)", "Danh sách phim muốn xem kèm ghi chú cá nhân"],
            ["9", "dataset_versions", "id", "UNIQUE(file_sha256)", "Phiên bản gói dữ liệu MovieLens và mã băm SHA-256"],
            ["10", "dataset_ratings", "id", "FK(dataset_version_id), FK(movie_id)", "100.836 lượt đánh giá gốc từ MovieLens (ml:<source_user_id>)"],
            ["11", "import_jobs", "id", "FK(dataset_version_id), FK(created_by)", "Nhật ký tiến trình nạp và làm sạch dữ liệu"],
            ["12", "model_versions", "id", "UNIQUE(version)", "Kho phiên bản mô hình AI phục vụ kích hoạt và khôi phục"],
            ["13", "training_runs", "id", "FK(model_version_id), FK(created_by)", "Lịch sử các tiến trình huấn luyện mô hình chạy nền"],
            ["14", "evaluation_results & recommendation_events", "id", "FK(user_id), UNIQUE(run_id, method, split)", "Kết quả thực nghiệm định lượng và nhật ký phục vụ gợi ý trực tuyến"],
        ],
        source_text="Trích từ backend/app/models.py và backend/database/movierec_schema.dbml, 2026",
    ))
    register_img_fn(EDA_FIG_DIR / "erd_database_diagram.png", "4.5", "Lược đồ cơ sở dữ liệu quan hệ 14 bảng chuẩn hóa 3NF", "Thiết kế của tác giả, 2026")

    # --- CHƯƠNG 5 ---
    c.append(h_chapter(5, "KẾT QUẢ ĐỀ TÀI"))
    c.append(h_level1("5.1", "KẾT QUẢ THỰC NGHIỆM VÀ TỐI ƯU HÓA MÔ HÌNH TRÍ TUỆ NHÂN TẠO"))
    c.append(p_body("Đặc trưng phân phối điểm đánh giá và hiện tượng đuôi dài của bộ dữ liệu MovieLens sau tiền xử lý được thể hiện tại Hình 5.1 và Hình 5.2. Trên tập dữ liệu đã phân chia theo thời gian (70.580 mẫu huấn luyện, 15.145 mẫu xác thực và 15.111 mẫu kiểm tra), bốn thuật toán được quét lưới siêu tham số (18 cấu hình), kiểm định chéo 3-Fold và đo kiểm độc lập trên tập Test. Kết quả đối sánh bốn mô hình được trình bày tại Bảng 5.1 và Bảng 5.2."))

    register_img_fn(EDA_FIG_DIR / "rating_distribution.png", "5.1", "Phân bố tần suất điểm đánh giá từ 0,5 đến 5,0 sao trong bộ dữ liệu MovieLens", "Kết quả thực nghiệm của tác giả, 2026")
    register_img_fn(EDA_FIG_DIR / "long_tail.png", "5.2", "Phân phối đuôi dài của số lượt đánh giá theo từng bộ phim", "Kết quả thực nghiệm của tác giả, 2026")

    c.append(tbl_qd309(
        "5.1",
        "Kết quả đối sánh mô hình chính Biased SVD với ba thuật toán đối chứng trên tập kiểm tra",
        ["Phương pháp", "Vai trò", "Cấu hình tối ưu (Grid Search)", "RMSE ↓", "MAE ↓", "3-Fold CV RMSE", "Độ phủ (%)"],
        [
            ["Popularity WR", "Đối chứng 1 (Baseline)", "m = 5", "0,9743", "0,7545", "0,9726 ± 0,0005", "0,43"],
            ["User-based KNN", "Đối chứng 2 (User-CF)", "k = 40, β = 2,0", "0,9200", "0,7090", "0,9163 ± 0,0017", "4,42"],
            ["Item-based KNN", "Đối chứng 3 (Item-CF)", "k = 60, β = 2,0", "0,9120", "0,6969", "0,9036 ± 0,0029", "9,87"],
            ["Biased SVD", "Mô hình chính (Main)", "f = 15, E = 20, λ = 0,02", "0,8721", "0,6710", "0,8787 ± 0,0014", "2,03"],
        ],
        right_align_cols={3, 4, 5, 6},
        source_text="Trích từ artifacts/experiments/20261109-224136/test_results.csv và cv_results.csv, 2026",
    ))

    c.append(tbl_qd309(
        "5.2",
        "Kết quả so sánh trước và sau tối ưu siêu tham số kết hợp kiểm định chéo 3-Fold",
        ["Mô hình", "Cấu hình trước tối ưu", "RMSE trước", "RMSE sau ↓", "Cải thiện (%)", "Độ lệch quá khớp trước", "Độ lệch quá khớp sau ↓"],
        [
            ["Popularity WR", "m = 100", "1,0220", "0,9743", "+4,66", "0,0401", "0,0712"],
            ["User-based KNN", "k = 10, β = 0,0", "0,9666", "0,9200", "+4,81", "0,1063", "0,0734"],
            ["Item-based KNN", "k = 10, β = 0,0", "0,9710", "0,9120", "+6,07", "0,2871", "0,2856"],
            ["Biased SVD", "f = 80, E = 10, λ = 0,0", "0,8741", "0,8721", "+0,23", "0,3992", "0,1729"],
        ],
        right_align_cols={2, 3, 4, 5, 6},
        source_text="Trích từ artifacts/experiments/20261109-224136/before_after_optimization.csv, 2026",
    ))

    register_img_fn(EXP_FIG_DIR / "rating_metrics.png", "5.3", "So sánh sai số dự đoán điểm RMSE và MAE trên tập kiểm tra", "Kết quả thực nghiệm của tác giả, 2026")
    register_img_fn(EXP_FIG_DIR / "before_after_optimization.png", "5.4", "Đối sánh sai số RMSE và độ lệch quá khớp trước và sau khi tối ưu siêu tham số", "Kết quả thực nghiệm của tác giả, 2026")

    c.append(p_body("Kết quả thực nghiệm khẳng định mô hình chính Biased SVD đạt sai số thấp nhất trên cả hai độ đo (RMSE = 0,8721 sao, MAE = 0,6710 sao, độ lệch chuẩn kiểm định chéo 3-Fold rất nhỏ chỉ ± 0,0014) và việc bổ sung điều chuẩn L2 kết hợp thu gọn số nhân tố ẩn giúp giảm tới 56,7% độ lệch quá khớp (từ 0,3992 xuống 0,1729). Trong khi đó, Item-based KNN vượt trội hơn User-based KNN về độ chính xác dự đoán điểm (RMSE 0,9120 so với 0,9200) và đạt độ phủ danh mục cao nhất (9,87%, gấp 22 lần mô hình Popularity WR), chứng minh tính hợp lý của kiến trúc kết hợp Biased SVD và Item-based KNN trên ứng dụng Web."))

    c.append(h_level1("5.2", "KẾT QUẢ XÂY DỰNG WEBSITE VÀ KIỂM THỬ HỆ THỐNG"))
    c.append(p_body("Toàn bộ các phân hệ giao diện người dùng và quản trị viên đã được triển khai hoàn chỉnh theo chuẩn thiết kế tối giản biên tập điện ảnh (Warm Graphite & Projector Amber), đi kèm trung tâm thông báo điều phối AI trực tiếp trên thanh điều hướng. Danh mục chức năng và kết quả kiểm thử được tổng hợp tại Bảng 5.3 và Bảng 5.4."))
    c.append(tbl_qd309(
        "5.3",
        "Danh mục các chức năng ứng dụng Web đã triển khai hoàn chỉnh",
        ["STT", "Phân hệ", "Tên chức năng triển khai", "Đường dẫn giao diện và API chính"],
        [
            ["1", "Xác thực và Hồ sơ", "Đăng ký, đăng nhập JWT, chuyển nhanh tài khoản demo, thống kê gu cá nhân, sao lưu JSON", "/login, /register, /profile | /api/auth/*"],
            ["2", "Khám phá và Xếp hạng", "Tìm kiếm nhanh Ctrl+K, lọc đa tiêu chí, bảng xếp hạng trọng số Bayes tùy chỉnh tham số m", "/, /movies, /leaderboard | /api/movies, /api/leaderboard"],
            ["3", "Chi tiết và Đối chiếu", "Chi tiết phim, phòng chiếu trailer, bình luận có ẩn Spoiler, đối chiếu tương đồng hai bộ phim", "/movies/:id | /api/movies/{id}, /compare/{other}"],
            ["4", "Tương tác cá nhân", "Chấm/sửa/xóa điểm 0,5 – 5,0 sao, quản lý lịch sử đánh giá và danh sách phim muốn xem", "/my-ratings, /watchlist | /api/ratings/*, /api/watchlist/*"],
            ["5", "Gợi ý Trí tuệ nhân tạo", "Điều phối gợi ý 3 pha, thẻ định danh thuật toán, đối sánh song song 3 mô hình, trung tâm thông báo AI", "/recommendations | /api/recommendations"],
            ["6", "Quản trị hệ thống", "Thống kê KPI, quản lý phim/thể loại/người dùng (Chính – Phụ), nạp dữ liệu, huấn luyện nền & Rollback", "/admin/* | /api/admin/*"],
        ],
        source_text="Tổng hợp từ mã nguồn frontend/ và backend/ của đề tài, 2026",
    ))

    c.append(tbl_qd309(
        "5.4",
        "Kết quả kiểm thử phân vùng tương đương, giá trị biên và 18 kịch bản tự động",
        ["Hạng mục kiểm thử", "Các trường hợp và giá trị biên kiểm chứng", "Kết quả"],
        [
            ["Miền giá trị điểm chấm (score)", "Biên không hợp lệ: 0,0; 5,5; 3,7 (trả mã 422) — Biên hợp lệ: 0,5; 2,5; 5,0 (trả mã 200 OK)", "Đạt 100%"],
            ["Tham số số lượng gợi ý và Bayes", "n ∈ {0, 51} trả mã 422; n ∈ {1, 10, 50} và m ∈ [5,0; 500,0] trả mã 200 OK", "Đạt 100%"],
            ["Bảo mật JWT và Phân quyền RBAC", "Chặn tài khoản thường hoặc chưa đăng nhập truy cập /api/admin/* (trả mã 401/403)", "Đạt 100%"],
            ["Bộ 18 kịch bản tích hợp Pytest", "Bao phủ toàn bộ tiền xử lý, thuật toán AI, chuyển pha Cold-start, bình luận, huấn luyện và Rollback", "18/18 Đạt"],
        ],
        source_text="Kết quả thực thi pytest backend/tests/test_api.py, 2026",
    ))

    # --- CHƯƠNG 6 ---
    c.append(h_chapter(6, "KẾT LUẬN VÀ KIẾN NGHỊ"))
    c.append(h_level1("6.1", "KẾT LUẬN VỀ KẾT QUẢ ĐẠT ĐƯỢC"))
    c.append(p_body("Đề tài đã hoàn thành toàn diện các mục tiêu nghiên cứu và phát triển phần mềm đã đề ra trong đề cương: (1) Xây dựng quy trình tiền xử lý, trích xuất đặc trưng và chia tập theo thời gian không rò rỉ trên 100.836 lượt đánh giá của bộ dữ liệu chuẩn MovieLens; (2) Thực nghiệm, tinh chỉnh siêu tham số bằng Grid Search kết hợp kiểm định chéo 3-Fold đối sánh bốn thuật toán, trong đó mô hình chính Biased SVD đạt RMSE = 0,8721 sao và giảm 56,7% độ lệch quá khớp; (3) Thiết kế cơ sở dữ liệu PostgreSQL 14 bảng chuẩn hóa 3NF tách biệt không gian người dùng nghiên cứu và người dùng thực tế; và (4) Xây dựng hoàn chỉnh website ReactJS – FastAPI tích hợp điều phối gợi ý ba nhánh, giải thích kết quả AI, quản lý phiên bản mô hình không gián đoạn và vượt qua 100% (18/18) kịch bản kiểm thử tự động."))

    c.append(h_level1("6.2", "HẠN CHẾ CỦA ĐỀ TÀI"))
    c.append(p_body("Do các thuật toán lọc cộng tác thuần túy dựa trên lịch sử chấm điểm, đối với một bộ phim hoàn toàn mới vừa được Quản trị viên thêm thủ công vào hệ thống và chưa nhận được bất kỳ lượt đánh giá nào (bài toán khởi đầu lạnh phía mục mới – new-item cold-start), mô hình chưa có vector tương tác để đưa bộ phim đó vào nhóm láng giềng gần nhất."))

    c.append(h_level1("6.3", "KIẾN NGHỊ VÀ HƯỚNG PHÁT TRIỂN"))
    c.append(p_bullet("Tích hợp mô hình lai sâu (Hybrid Content-Collaborative): ", "Kết hợp vector nhúng văn bản từ tóm tắt nội dung phim, thể loại, đạo diễn và diễn viên với vector nhân tố tiềm ẩn của Biased SVD để gợi ý chính xác ngay cả các bộ phim mới phát hành chưa có lượt chấm điểm."))
    c.append(p_bullet("Cập nhật nhân tố tiềm ẩn trực tuyến (Online Fold-in SVD): ", "Bổ sung phép chiếu cập nhật nhanh vector người dùng p_u bằng một bước tối ưu cục bộ ngay sau mỗi lượt đánh giá mới nhằm giảm tần suất phải huấn luyện lại toàn bộ ma trận."))
    return c


# =============================================================================
# 7. DANH MỤC TÀI LIỆU THAM KHẢO CHUẨN MỤC 1.2.7 QĐ 309/QĐ-ĐHNCT
# =============================================================================
def _build_references_qd309() -> list[str]:
    r: list[str] = []
    r.append(h_front_title("TÀI LIỆU THAM KHẢO", page_break=True))

    # 1. Tài liệu tiếng Việt (Xếp ABC theo Tên tác giả/tổ chức, giữ nguyên thứ tự Họ Tên, không ghi học hàm/học vị)
    r.append(_p_runs(_r("Tài liệu tiếng Việt", bold=True, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=6, after_pt=4, keep_next=True))
    r.append(p_ref_runs(
        _r("Nguyễn Hải Châu (2021), ", size_pt=13)
        + _r("Nhập môn Học máy và Khai phá dữ liệu.", italic=True, size_pt=13)
        + _r(" Nhà xuất bản Đại học Quốc gia Hà Nội, Hà Nội.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Trường Đại học Nam Cần Thơ (2016), ", size_pt=13)
        + _r("Quy định về cách trình bày chuyên đề, tiểu luận, khóa luận tốt nghiệp, đồ án tốt nghiệp (Ban hành kèm theo Quyết định số 309/QĐ-ĐHNCT ngày 08/12/2016).", italic=True, size_pt=13)
        + _r(" Trường Đại học Nam Cần Thơ, Cần Thơ.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Vũ Hữu Tiệp (2020), ", size_pt=13)
        + _r("Học máy cơ bản.", italic=True, size_pt=13)
        + _r(" Nhà xuất bản Khoa học và Kỹ thuật, Hà Nội.", size_pt=13)
    ))

    # 2. Tài liệu tiếng Anh (Xếp ABC theo Họ tác giả đầu, giữ nguyên văn, hanging indent 1,0 cm)
    r.append(_p_runs(_r("Tài liệu tiếng Anh", bold=True, size_pt=13), align="left", first_line=0, line_spacing=240, before_pt=8, after_pt=4, keep_next=True))
    r.append(p_ref_runs(
        _r("Aggarwal C. C. (2016), ", size_pt=13)
        + _r("Recommender Systems: The Textbook.", italic=True, size_pt=13)
        + _r(" Springer International Publishing, Cham.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Harper F. M. and Konstan J. A. (2015), “The MovieLens datasets: History and context”, ", size_pt=13)
        + _r("ACM Transactions on Interactive Intelligent Systems,", italic=True, size_pt=13)
        + _r(" 5(4), 1-19.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Hug N. (2020), “Surprise: A Python library for recommender systems”, ", size_pt=13)
        + _r("Journal of Open Source Software,", italic=True, size_pt=13)
        + _r(" 5(52), 2174-2179.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Koren Y., Bell R. and Volinsky C. (2009), “Matrix factorization techniques for recommender systems”, ", size_pt=13)
        + _r("IEEE Computer,", italic=True, size_pt=13)
        + _r(" 42(8), 30-37.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O. and Duchesnay E. (2011), “Scikit-learn: Machine learning in Python”, ", size_pt=13)
        + _r("Journal of Machine Learning Research,", italic=True, size_pt=13)
        + _r(" 12, 2825-2830.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("PostgreSQL Global Development Group (2024), ", size_pt=13)
        + _r("PostgreSQL 16 Official Documentation.", italic=True, size_pt=13)
        + _r(" PostgreSQL Global Development Group, San Francisco.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Ramírez S. (2024), ", size_pt=13)
        + _r("FastAPI Framework Official Documentation.", italic=True, size_pt=13)
        + _r(" Tiangolo Open Source, Berlin.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Resnick P., Iacovou N., Suchak M., Bergstrom P. and Riedl J. (1994), “GroupLens: An open architecture for collaborative filtering of netnews”, ", size_pt=13)
        + _r("Proceedings of the 1994 ACM Conference on Computer Supported Cooperative Work,", italic=True, size_pt=13)
        + _r(" 175-186.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Ricci F., Rokach L. and Shapira B. (2015), ", size_pt=13)
        + _r("Recommender Systems Handbook.", italic=True, size_pt=13)
        + _r(" Springer, New York.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Sarwar B., Karypis G., Konstan J. and Riedl J. (2001), “Item-based collaborative filtering recommendation algorithms”, ", size_pt=13)
        + _r("Proceedings of the 10th International Conference on World Wide Web,", italic=True, size_pt=13)
        + _r(" 285-295.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Silberschatz A., Korth H. F. and Sudarshan S. (2019), ", size_pt=13)
        + _r("Database System Concepts.", italic=True, size_pt=13)
        + _r(" McGraw-Hill Education, New York.", size_pt=13)
    ))
    r.append(p_ref_runs(
        _r("Sommerville I. (2016), ", size_pt=13)
        + _r("Software Engineering.", italic=True, size_pt=13)
        + _r(" Pearson Education, London.", size_pt=13)
    ))
    return r


# =============================================================================
# 8. ĐÓNG GÓI TỆP OOXML (.DOCX) VỚI 3 SECTION ĐÁNH SỐ TRANG CHUẨN QĐ 309
# =============================================================================
def _footer_page_number_xml() -> str:
    """Footer chỉ chứa duy nhất số trang ở giữa trang, phông Times New Roman cỡ 13 pt (đúng mục 1.2.1 & 1.2.4.4 QĐ 309)."""
    rpr = (
        '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        '<w:color w:val="000000"/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr>'
    )
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        f'<w:r>{rpr}<w:fldChar w:fldCharType="begin"/></w:r>'
        f'<w:r>{rpr}<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
        f'<w:r>{rpr}<w:fldChar w:fldCharType="separate"/></w:r>'
        f'<w:r>{rpr}<w:t>1</w:t></w:r>'
        f'<w:r>{rpr}<w:fldChar w:fldCharType="end"/></w:r>'
        '</w:p></w:ftr>'
    )


def write_qd309_docx(out_path: Path, is_full: bool) -> Path:
    subtitle = (
        "Quyển báo cáo tổng kết toàn bộ đề tài (Chương 1 – Chương 6)"
        if is_full
        else "Báo cáo tiến độ thực hiện, Chương 1 và Chương 2 (Cơ sở lý luận)"
    )

    media_files: list[tuple[str, str, Path]] = []
    main_body: list[str] = []

    def register_img(path: Path | None, fig_num: str, fig_title: str, source_text: str = "") -> None:
        if path and path.exists():
            idx = len(media_files) + 1
            rel_id = f"rIdImg{idx}"
            media_name = f"media/fig_{idx}.png"
            media_files.append((rel_id, media_name, path))
            main_body.append(fig_qd309(rel_id, idx, fig_num, fig_title, source_text=source_text))

    # Section 1: Trang bìa chính + Trang bìa phụ (Không đánh số trang)
    sec1_xml = "".join(_build_cover_pages(subtitle)) + _section_break_paragraph(footer_rel_id=None, num_fmt=None)

    # Section 2: Phần đầu (Đánh số La-mã i, ii, iii... ở giữa cuối trang, cỡ 13)
    front_parts = _build_progress_section() + _build_abbreviations_and_lists(is_full=is_full)
    sec2_xml = "".join(front_parts) + _section_break_paragraph(footer_rel_id="rIdFtrRoman", num_fmt="lowerRoman", start_at=1)

    # Section 3: Nội dung chính từ Chương 1 đến Tài liệu tham khảo (Đánh số Á-rập 1, 2, 3... ở giữa cuối trang, cỡ 13)
    main_body.extend(_build_chapter_1())
    main_body.extend(_build_chapter_2(register_img))
    if is_full:
        main_body.extend(_build_chapters_3_to_6(register_img))
    main_body.extend(_build_references_qd309())

    final_sect_pr = _sect_pr(footer_rel_id="rIdFtrArabic", num_fmt="decimal", start_at=1)

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
        "<w:body>"
        + sec1_xml
        + sec2_xml
        + "".join(main_body)
        + final_sect_pr
        + "</w:body></w:document>"
    )

    content_types_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.footer+xml"/>'
        '<Override PartName="/word/footer2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.footer+xml"/>'
        "</Types>"
    )

    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        "</Relationships>"
    )

    doc_rels_items = (
        '<Relationship Id="rIdFtrRoman" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
        '<Relationship Id="rIdFtrArabic" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer2.xml"/>'
        + "".join(
            f'<Relationship Id="{rel_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{media_name}"/>'
            for rel_id, media_name, _ in media_files
        )
    )
    doc_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + doc_rels_items
        + "</Relationships>"
    )

    ftr_xml = _footer_page_number_xml()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("word/footer1.xml", ftr_xml)
        zf.writestr("word/footer2.xml", ftr_xml)
        zf.writestr("word/_rels/document.xml.rels", doc_rels_xml)
        for _, media_name, img_path in media_files:
            zf.write(img_path, f"word/{media_name}")

    return out_path


def main() -> None:
    # Gọi thêm hàm sinh sơ đồ hệ thống Chương 4 nếu chưa có
    try:
        from generate_report_docx import generate_system_diagrams
        generate_system_diagrams()
    except Exception:
        pass
    generate_vietnamese_diagrams()
    p_mid = write_qd309_docx(OUT_MIDTERM, is_full=False)
    p_full = write_qd309_docx(OUT_FULL, is_full=True)
    print(f"[OK] Đã xuất Báo cáo Tiến độ + Chương 1 + Chương 2 chuẩn QĐ 309: {p_mid} ({p_mid.stat().st_size:,} bytes)")
    print(f"[OK] Đã xuất Quyển Báo cáo 6 Chương đầy đủ chuẩn QĐ 309: {p_full} ({p_full.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
