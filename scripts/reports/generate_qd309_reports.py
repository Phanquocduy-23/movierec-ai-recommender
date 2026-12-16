"""Xuất hai bản QĐ 309 đã duyệt sau khi kiểm tra số liệu và mục lục."""
import csv
from pathlib import Path
import re
import shutil
import zipfile

from docx import Document
from report_data import CHANGE, CV, DOCS, FULL, SHORT, METHODS, ROOT, RUN, postgres_score, test_rows, variation, vn

EXPORT_DIR = ROOT / "exports"


def table_by_header(doc, heading):
    return next(t for t in doc.tables if heading in (c.text for c in t.rows[0].cells))


def chapter_text(doc):
    text = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    start = next(i for i, line in enumerate(text) if line.startswith("CHƯƠNG 1\n"))
    end = next(i for i, line in enumerate(text[start:], start)
               if line.startswith("CHƯƠNG 3\n") or line == "TÀI LIỆU THAM KHẢO")
    return text[start:end]


def verify_data_tables(doc):
    """Đối chiếu dữ liệu gốc và lược đồ trước khi xuất báo cáo."""
    with (ROOT / "data/raw/ml-latest-small/movies.csv").open(encoding="utf-8-sig", newline="") as fp:
        movies = list(csv.DictReader(fp))
    lengths = [len(row["title"]) for row in movies]
    genres = {g for row in movies for g in row["genres"].split("|")} - {"(no genres listed)"}
    attributes = table_by_header(doc, "Miền giá trị thực tế quan sát")
    bounds = {row.cells[0].text: row.cells[3].text for row in attributes.rows[1:]}
    if f"{min(lengths)} – {max(lengths)} ký tự" not in bounds["movies.title"]:
        raise ValueError("Bảng 3.2 chưa đúng độ dài tiêu đề trong movies.csv.")
    unclassified = sum(row["genres"] == "(no genres listed)" for row in movies)
    if (f"{len(genres)} thể loại" not in bounds["movies.genres"]
            or f"{unclassified} phim chưa phân loại" not in bounds["movies.genres"]):
        raise ValueError("Kiểm tra số thể loại và phim chưa phân loại ở Bảng 3.2.")

    split = table_by_header(doc, "Số lượt đánh giá")
    counts = [RUN["split"]["counts"][part] for part in ("train", "val", "test")]
    recorded = [int(row.cells[1].text.replace(".", "")) for row in split.rows[1:]]
    if recorded != [*counts, sum(counts)]:
        raise ValueError("Số lượt đánh giá theo tập không khớp với lần chạy trong Chương 5.")

    schema = table_by_header(doc, "FK và ràng buộc chính")
    tables = [row.cells[1].text.strip() for row in schema.rows[1:]]
    for filename, pattern in [("schema_movierec.sql", r"(?im)^CREATE TABLE IF NOT EXISTS (\w+)"),
                              ("movierec_schema.dbml", r"(?im)^Table (\w+)")]:
        source = (ROOT / "backend/database" / filename).read_text(encoding="utf-8")
        if sorted(tables) != sorted(re.findall(pattern, source)):
            raise ValueError(f"Danh sách bảng trong Bảng 4.3 khác {filename}.")

    design = (DOCS / "design/SYSTEM_DESIGN_UML_AND_DB.md").read_text(encoding="utf-8")
    erd = design.split("erDiagram", 1)[-1].split("```", 1)[0]
    entities = re.findall(r"(?m)^\s*([A-Z_]+)\s*\{\s*$", erd)
    if sorted(tables) != sorted(name.lower() for name in entities):
        raise ValueError("Các bảng trong sơ đồ ERD chưa khớp Bảng 4.3.")


def verify_test_totals(doc):
    """Tách số ca JavaScript khỏi tổng pytest khi kiểm tra tài liệu đi kèm."""
    expected = postgres_score(doc)
    paths = [ROOT / "README.md", ROOT / "PROGRESS.md", *DOCS.rglob("*.md")]
    for path in paths:
        for line in path.read_text(encoding="utf-8").splitlines():
            if "PostgreSQL" in line or "Bảng 5.5" in line:
                for score in re.findall(r"\b(\d+/\d+)\s+ca\b(?!\s+JavaScript)", line):
                    if score != expected:
                        raise ValueError(f"{path.name} ghi {score}, Bảng 5.5 ghi {expected}.")
    for path in (DOCS / "weekly").glob("*BaoCaoTuan6.docx"):
        text = "\n".join(p.text for p in Document(path).paragraphs)
        if re.findall(r"\b(\d+/\d+)\s+ca pytest\b", text) != [expected]:
            raise ValueError(f"Tổng số ca pytest của {path.name} chưa khớp Bảng 5.5.")


def verify():
    docs = [Document(p) for p in [FULL, SHORT]]
    for file in (FULL, SHORT):
        with zipfile.ZipFile(file) as archive:
            if b" TOC " not in archive.read("word/document.xml"):
                raise ValueError(f"Thiếu mục lục tự động trong {file.name}")
    if chapter_text(docs[0]) != chapter_text(docs[1]):
        raise ValueError("Nội dung Chương 1 và 2 chưa đồng nhất.")
    verify_data_tables(docs[0])
    verify_test_totals(docs[0])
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
