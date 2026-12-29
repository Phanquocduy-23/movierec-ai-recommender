"""Dàn trang chung cho sáu báo cáo tiến độ cá nhân."""
from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from report_data import DOCS, ROOT

TITLE = ("Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo "
         "sử dụng lọc cộng tác dựa trên đánh giá người dùng")
REPO = "https://github.com/Phanquocduy-23/movierec-ai-recommender"
FIGURES = ROOT / "data/processed/figures"
PERIODS = ("20/11 – 26/11", "27/11 – 03/12", "04/12 – 10/12",
           "11/12 – 17/12", "18/12 – 24/12", "25/12 – 31/12")


def line(container, text, bold=False, size=13, align=Align.JUSTIFY, before=6,
         first=None, single=False, italic=False, keep=False):
    p = first if first is not None else container.add_paragraph()
    p.alignment = align
    fmt = p.paragraph_format
    fmt.space_before, fmt.space_after = Pt(before), Pt(0)
    fmt.line_spacing = 1 if single or size < 13 else 1.2
    fmt.keep_with_next = keep
    fmt.keep_together = True
    if align == Align.JUSTIFY:
        fmt.first_line_indent = Cm(1)
    run = p.add_run(text)
    run.font.name, run.font.size = "Times New Roman", Pt(size)
    run.bold, run.italic = bold, italic
    return p


def heading(doc, text, new_page=False):
    p = line(doc, text, True, align=Align.LEFT, keep=True)
    p.paragraph_format.page_break_before = new_page


def source(doc, text):
    line(doc, text, size=11, align=Align.CENTER, before=3, italic=True)


def table(doc, title, headers, rows, widths, numeric=(), credit=None):
    if abs(sum(widths) - 15.5) > 0.01 or len(widths) != len(headers):
        raise ValueError(title)
    line(doc, title, align=Align.LEFT, single=True, keep=True)
    t = doc.add_table(rows=0, cols=len(widths))
    t.style = "Table Grid"
    t.autofit = False
    for col, width in zip(t.columns, widths):
        col.width = Cm(width)
    for i, values in enumerate([headers, *rows]):
        if len(values) != len(widths):
            raise ValueError(f"Sai số cột ở {title}")
        r = t.add_row()
        tr = r._tr.get_or_add_trPr()
        tr.append(OxmlElement("w:cantSplit"))
        if not i:
            tr.append(OxmlElement("w:tblHeader"))
        for j, (cell, value, width) in enumerate(zip(r.cells, values, widths)):
            cell.width = Cm(width)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            align = Align.CENTER if not i else (Align.RIGHT if j in numeric else Align.LEFT)
            par = line(cell, str(value), not i, 12, align, 3, cell.paragraphs[0],
                       keep=i < len(rows) or bool(credit))
            par.paragraph_format.space_after = Pt(3)
            if not i:
                shade = OxmlElement("w:shd")
                shade.set(qn("w:fill"), "F0F0F0")
                cell._tc.get_or_add_tcPr().append(shade)
    if credit:
        source(doc, credit)


def figure(doc, name, caption, credit, width=15.4):
    p = line(doc, "", align=Align.CENTER, single=True, keep=True)
    p.runs[0].add_picture(str(FIGURES / (name + ".png")), width=Cm(width))
    line(doc, caption, align=Align.CENTER, before=3, single=True, keep=True)
    source(doc, credit)


def start(week):
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Times New Roman", Pt(13)
    page = doc.sections[0]
    page.page_height, page.page_width = Cm(29.7), Cm(21)
    page.left_margin, page.right_margin = Cm(3.5), Cm(2)
    page.top_margin = page.bottom_margin = Cm(2.5)
    page.header_distance = page.footer_distance = Cm(1)
    footer = page.footer.paragraphs[0]
    line(doc, "", align=Align.CENTER, single=True, before=0, first=footer)
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    head = doc.add_table(rows=1, cols=2)
    head.autofit = False
    for col, cell, width, texts in zip(head.columns, head.rows[0].cells, (7.1, 8.4), [
        ("BỘ GIÁO DỤC VÀ ĐÀO TẠO", "TRƯỜNG ĐẠI HỌC NAM CẦN THƠ"),
        ("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", "Độc lập – Tự do – Hạnh phúc"),
    ]):
        col.width = cell.width = Cm(width)
        for i, text in enumerate(texts):
            line(cell, text, bool(i), 11, Align.CENTER, 0, None if i else cell.paragraphs[0])
    name = f"BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 – TUẦN {week}"
    doc.core_properties.title = name
    doc.core_properties.author = "Phan Quốc Duy"
    doc.core_properties.subject = TITLE
    doc.core_properties.comments = ""
    line(doc, name, True, 14, Align.CENTER, 12)
    line(doc, TITLE, True, align=Align.CENTER)
    line(doc, "Sinh viên Phan Quốc Duy, MSSV 235019, lớp DH23TIN05", align=Align.LEFT)
    line(doc, "Giảng viên hướng dẫn ThS. Võ Văn Phúc", align=Align.LEFT, before=0)
    begin, end = PERIODS[week - 1].split(" – ")
    period = f"Tuần {week} theo lịch lớp từ {begin}/2026 đến {end}/2026"
    if week == 6:
        period = f"Lịch tuần 6 từ {begin} đến {end}/2026. Đối chiếu báo cáo ngày 29/12/2026."
    elif week in (4, 5):
        period = f"Lịch tuần {week} từ {begin} đến {end}/2026. Số liệu cập nhật ngày 24/12/2026."
    line(doc, period, align=Align.LEFT, before=0, italic=True)
    return doc


def finish(doc, week):
    line(doc, "Sinh viên thực hiện", True, 13, Align.RIGHT, 10, keep=True)
    line(doc, "Phan Quốc Duy", True, 13, Align.RIGHT)
    suffix = "1_GD1" if week == 1 else str(week)
    output = DOCS / "weekly" / f"DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan{suffix}.docx"
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return output
