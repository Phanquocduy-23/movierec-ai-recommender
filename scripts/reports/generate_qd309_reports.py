"""Xuất hai bản QĐ 309 đã duyệt sau khi kiểm tra số liệu và mục lục."""
from pathlib import Path
import shutil
import zipfile

from docx import Document
from report_data import CHANGE, CV, FULL, SHORT, METHODS, ROOT, test_rows, variation, vn

EXPORT_DIR = ROOT / "exports"


def table_by_header(doc, heading):
    return next(t for t in doc.tables if heading in (c.text for c in t.rows[0].cells))


def chapter_text(doc):
    text = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    start = next(i for i, line in enumerate(text) if line.startswith("CHƯƠNG 1\n"))
    end = next(i for i, line in enumerate(text[start:], start)
               if line.startswith("CHƯƠNG 3\n") or line == "TÀI LIỆU THAM KHẢO")
    return text[start:end]


def verify():
    docs = [Document(p) for p in [FULL, SHORT]]
    for file in (FULL, SHORT):
        with zipfile.ZipFile(file) as archive:
            if b" TOC " not in archive.read("word/document.xml"):
                raise ValueError(f"Thiếu mục lục tự động trong {file.name}")
    if chapter_text(docs[0]) != chapter_text(docs[1]):
        raise ValueError("Nội dung Chương 1 và 2 chưa đồng nhất.")
    first = table_by_header(docs[0], "RMSE (sao)")
    second = table_by_header(docs[0], "CV RMSE (sao)")
    third = table_by_header(docs[0], "RMSE trước")
    for table in (first, second, third):
        if len(table.rows) != 5:
            raise ValueError("Thiếu hàng trong bảng kết quả Chương 5.")
    for i, (key, row) in enumerate(zip(METHODS, test_rows()), 1):
        c = CHANGE[key]
        expected = [
            (first, [s.rstrip("%") for s in row]),
            (second, [variation(CV[key], "rmse"), variation(CV[key], "mae")]),
            (third, [vn(c["rmse_before"]), vn(c["rmse_after"]), vn(c["rmse_improvement_pct"], 2),
                     vn(c["overfit_gap_before"]), vn(c["overfit_gap_after"])]),
        ]
        for table, values in expected:
            cells = [cell.text.strip() for cell in table.rows[i].cells]
            if cells[0] != row[0] or cells[-len(values):] != values:
                raise ValueError(f"Kiểm tra lại Chương 5, dòng {key}: {cells} / {values}")


def write_qd309_docx(out_path: Path, is_full: bool) -> Path:
    """Bảo toàn hai bìa, trường TOC, hình ảnh và phân trang của bản gốc."""
    verify()
    original = FULL if is_full else SHORT
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.resolve() != original.resolve():
        shutil.copyfile(original, out_path)
    return out_path


if __name__ == "__main__":
    for doc, is_full in [(FULL, True), (SHORT, False)]:
        print(write_qd309_docx(EXPORT_DIR / doc.name, is_full))
