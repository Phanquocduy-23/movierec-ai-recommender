"""Xuất hai bản QĐ 309 đã duyệt sau khi kiểm tra số liệu và mục lục."""
import csv
from pathlib import Path
import re
import shutil
import zipfile

from docx import Document
from system_figures import diagram_images
from report_data import (CHANGE, CV, DOCS, FULL, SHORT, METHODS, ROOT, RUN, chapter5,
                         js_score, postgres_score, test_rows, variation, vn)

EXPORT_DIR = ROOT / "exports"


def table_by_header(doc, heading):
    return next(t for t in doc.tables if heading in (c.text for c in t.rows[0].cells))


def chapter_sections(doc):
    """Nhóm đoạn văn theo đề mục, bỏ qua phần mục lục và danh sách hình."""
    sections = {}
    current = None
    for p in doc.paragraphs:
        if p.style.name == "Heading 1":
            if not p.text.startswith(("CHƯƠNG 1\n", "CHƯƠNG 2\n")):
                if current:
                    break
                continue
        elif current is None:
            continue
        if p.style.name in ("Heading 1", "Heading 2", "Heading 3"):
            current = p.text.strip()
            if current in sections:
                raise ValueError(f"Trùng đề mục {current}")
            sections[current] = []
        elif p.text.strip():
            sections[current].append(p.text.strip())
    return sections


def verify_chapters(full, submitted):
    """Bản tiến độ đã gửi giữ lịch cũ. Bản đầy đủ bổ sung mục cài đặt."""
    current, original = chapter_sections(full), chapter_sections(submitted)
    implementation = "2.2.4 Cách cài đặt các thuật toán gợi ý"
    if not original or list(current) != [*original, implementation]:
        raise ValueError("Kiểm tra lại đề mục Chương 1 và 2 của hai bản Word.")
    updates = {
        "1.2.2": ("ca sử dụng", "ràng buộc toàn vẹn"),
        "1.3.2": ("31/12/2026", "04/01/2027", "11/01/2027"),
        "1.5": ("Phân tích và xử lý dữ liệu", "Phân tích và thiết kế hệ thống"),
        "2.2.2": ("UML", "movie_genres", "khóa chính"),
        "2.2.3": ("85.725", "57.150", "28.575", "ngẫu nhiên 42", "theo thời gian"),
        "2.2.4": ("PopularityRecommender", "Item-KNN", "Biased SVD", "svds"),
    }
    # Bản Chương 1–2 đã gửi không có các ký hiệu bổ sung theo mục 2.9 QĐ 309.
    # Chỉ chấp nhận đúng ba thay đổi này khi so sánh các đoạn văn còn lại.
    terms = {
        "1.1": ("lọc cộng tác theo người dùng", "lọc cộng tác (CF) theo người dùng"),
        "1.3.3": ("cơ sở dữ liệu PostgreSQL", "cơ sở dữ liệu (CSDL) PostgreSQL"),
        "2.1.2": ("điểm xếp hạng theo trọng số Bayes",
                  "điểm xếp hạng có trọng số (WR) theo phương pháp Bayes"),
    }
    for heading, paragraphs in current.items():
        number = heading.split()[0]
        if number in updates:
            text = "\n".join(paragraphs)
            if not all(term in text for term in updates[number]):
                raise ValueError(f"Thiếu nội dung cập nhật ở mục {number}.")
            continue

        expected = original[heading]
        if number in terms:
            old, new = terms[number]
            expected = [paragraph.replace(old, new) for paragraph in expected]
        if paragraphs != expected:
            raise ValueError(f"Nội dung chung chưa đồng nhất ở {heading}.")


def verify_dictionary(doc, tables):
    """Đối chiếu năm bảng minh họa và từ điển đầy đủ ở Phụ lục A với DDL PostgreSQL."""
    ddl = (ROOT / "backend/database/schema_movierec.sql").read_text(encoding="utf-8")
    definitions = dict(re.findall(r"CREATE TABLE IF NOT EXISTS (\w+) \((.*?)\n\);", ddl, re.S))
    unique_indexes = set(re.findall(
        r"CREATE UNIQUE INDEX IF NOT EXISTS \w+ ON (\w+)\((\w+)\);", ddl))
    expected = {("users", "email"), ("users", "username"), ("movies", "movielens_id")}
    if unique_indexes != expected:
        raise ValueError("Kiểm tra ba chỉ mục duy nhất độc lập của MovieRec.")
    examples = ["users", "movies", "ratings", "recommendation_events", "training_runs"]
    seen = {"4": [], "A": []}
    for table in doc.tables:
        if table.cell(0, 0).text != "Tên cột":
            continue
        caption = "".join(table._tbl.getprevious().xpath(".//w:t/text()"))
        match = re.fullmatch(r"Bảng ([4A])\.(\d+) .+ \((\w+)\)", caption)
        if not match:
            raise ValueError(f"Sai chú thích bảng từ điển dữ liệu: {caption}")
        part, number, name = match.groups()
        first = 5 if part == "4" else 1
        if int(number) != first + len(seen[part]) or name in seen[part] or name not in definitions:
            raise ValueError(f"Sai tên hoặc thứ tự bảng: {caption}")
        seen[part].append(name)
        columns = {}
        composite = re.search(r"PRIMARY KEY \(([^)]+)\)", definitions[name])
        pk = {col.strip() for col in composite[1].split(",")} if composite else set()
        for line in definitions[name].splitlines():
            line = line.strip()
            if not line or line.startswith(("CONSTRAINT ", "PRIMARY KEY ")):
                continue
            ref = re.search(r"REFERENCES (\w+)\((\w+)\)", line)
            col, dtype = line.replace("DOUBLE PRECISION", "FLOAT8").split()[:2]
            dtype = dtype.rstrip(",").lower()
            primary = col in pk or "PRIMARY KEY" in line
            columns[col] = (
                "integer" if dtype == "serial" else dtype, primary or "NOT NULL" in line,
                primary, "UNIQUE" in line or (name, col) in unique_indexes,
                f"{ref[1]}.{ref[2]}" if ref else "",
            )
        recorded = {}
        for row in table.rows[1:]:
            col, dtype, required, keys, meaning = (cell.text.strip() for cell in row.cells)
            if col in recorded or not dtype or required not in ("Có", "Không") or not meaning:
                raise ValueError(f"Kiểm tra lại cột {name}.{col}.")
            fk = re.search(r"FK → (\w+\.\w+)", keys)
            recorded[col] = (dtype, required == "Có", "PK" in keys, "UQ" in keys, fk[1] if fk else "")
        if recorded != columns:
            raise ValueError(f"Cột hoặc ràng buộc trong bảng {name} khác lược đồ SQL.")
    if seen["4"] != examples:
        raise ValueError("Kiểm tra năm bảng tiêu biểu ở Bảng 4.5–4.9.")
    if sorted(seen["A"]) != sorted(tables):
        raise ValueError("Từ điển dữ liệu ở Phụ lục A chưa khớp Phụ lục C.")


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

    # Mục lục 2.6 chỉ có một dòng PHỤ LỤC. Các phần A–H dùng kiểu riêng.
    def appendix_paragraphs(letter):
        active = False
        for paragraph in doc.paragraphs:
            if paragraph.style.name in ("Heading 1", "Tiêu đề phụ lục"):
                if active:
                    break
                active = paragraph.text.startswith(f"PHỤ LỤC {letter}\n")
            elif active:
                yield paragraph.text

    sql = list(appendix_paragraphs("C"))
    tables = re.findall(r"(?m)^CREATE TABLE (\w+) \(", "\n".join(sql))
    if len(tables) != 15 or len(set(tables)) != len(tables):
        raise ValueError("Phụ lục C phải có 15 lệnh tạo bảng khác nhau.")
    for filename, pattern in [("schema_movierec.sql", r"(?im)^CREATE TABLE IF NOT EXISTS (\w+)"),
                              ("movierec_schema.dbml", r"(?im)^Table (\w+)")]:
        source = (ROOT / "backend/database" / filename).read_text(encoding="utf-8")
        if sorted(tables) != sorted(re.findall(pattern, source)):
            raise ValueError(f"Danh sách bảng trong Phụ lục C khác {filename}.")

    # So sánh theo bảng, cột và biểu thức. Bỏ qua ngắt dòng do dàn trang.
    def defaults(text):
        tables = re.findall(r"CREATE TABLE (?:IF NOT EXISTS )?(\w+) \((.*?)\n\);", text, re.S)
        pattern = r"(?m)^ +(\w+) [^\n]*?NOT NULL\s+DEFAULT ([^\n]+)"
        return {(name, col): expr.rstrip(", ") for name, body in tables
                for col, expr in re.findall(pattern, body)}

    schema = (ROOT / "backend/database/schema_movierec.sql").read_text(encoding="utf-8")
    expected = defaults(schema)
    if len(expected) != 30 or defaults("\n".join(sql)) != expected:
        raise ValueError("Giá trị mặc định trong Phụ lục C khác lược đồ SQL.")
    # Sáu câu lệnh trong Word và tệp dùng để trình diễn phải đồng nhất.
    appendix = [text for text in appendix_paragraphs("F") if text.startswith(("WITH ", "SELECT "))]
    queries = (ROOT / "backend/database/verify_movierec.sql").read_text(encoding="utf-8")
    queries = re.sub(r"(?m)^--.*$", "", queries)
    if len(appendix) != 6 or " ".join(" ".join(appendix).split()) != " ".join(queries.split()):
        raise ValueError("Sáu truy vấn trong Phụ lục F khác verify_movierec.sql.")
    verify_dictionary(doc, tables)
    design = (DOCS / "design/SYSTEM_DESIGN_UML_AND_DB.md").read_text(encoding="utf-8")
    erd = design.split("erDiagram", 1)[-1].split("```", 1)[0]
    entities = re.findall(r"(?m)^\s*([A-Z_]+)\s*\{\s*$", erd)
    if sorted(tables) != sorted(name.lower() for name in entities):
        raise ValueError("Các bảng trong sơ đồ ERD chưa khớp Phụ lục C.")


def verify_test_totals(doc):
    """Đối chiếu riêng hai bộ kiểm thử và ngày chạy với Chương 5."""
    tables, date = chapter5()
    scores = {"pytest": postgres_score(doc), "JavaScript": js_score()}
    score_pattern = re.compile(r"\b(\d+/\d+)\s+ca\b(?:\s+(pytest|Python|JavaScript))?")

    def check_scores(path, text):
        found = set()
        for line in text.splitlines():
            for match in score_pattern.finditer(line):
                value, label = match.groups()
                if not label and not ("PostgreSQL" in line or "Bảng 5.5" in line):
                    continue
                suite = "JavaScript" if label == "JavaScript" else "pytest"
                if value != scores[suite]:
                    raise ValueError(f"{path.name}: {suite} ghi {value}, cần {scores[suite]}.")
                found.add(suite)
                sentence = line[:match.start()].rsplit(". ", 1)[-1]
                for stamp in re.findall(r"\b\d{2}/\d{2}/\d{4}\b", sentence):
                    if stamp != date:
                        raise ValueError(f"{path.name}: kiểm thử ghi ngày {stamp}, cần {date}.")
        return found

    paths = sorted({ROOT / "README.md", DOCS / "progress" / "PROGRESS.md", *DOCS.rglob("*.md")})
    for path in paths:
        check_scores(path, path.read_text(encoding="utf-8"))

    cases = {r[0]: r for n in range(6, 12) for r in tables[n][1:]}
    for week, numbers in [(4, [12]), (5, [13, 15]), (6, [5])]:
        path, = (DOCS / "weekly").glob(f"*BaoCaoTuan{week}.docx")
        weekly = Document(path)
        text = "\n".join(p.text for p in weekly.paragraphs)
        rows = [[[c.text.strip() for c in r.cells] for r in t.rows] for t in weekly.tables]
        for n in numbers:
            if tables[n] not in rows:
                raise ValueError(f"Tuần {week} khác Bảng 5.{n}.")
        if week == 6:
            if check_scores(path, text) != set(scores) or date not in text:
                raise ValueError("Tuần 6 thiếu kết quả hoặc ngày kiểm thử.")
            samples = table_by_header(weekly, "Mã ca")
            seen = set()
            for row in samples.rows[1:]:
                cells = [c.text.strip() for c in row.cells]
                if cells[0] in seen or cases.get(cells[0]) != cells:
                    raise ValueError(f"Tuần 6 khác Chương 5 ở ca {cells[0]}.")
                seen.add(cells[0])
            if {code[:2] for code in seen} != {"TC", "JS"}:
                raise ValueError("Tuần 6 cần có ví dụ của cả hai bộ kiểm thử.")


def verify():
    docs = [Document(p) for p in [FULL, SHORT]]
    for doc, file, count in zip(docs, (FULL, SHORT), (6, 2)):
        chapters = [p.text.splitlines()[0] for p in doc.paragraphs
                    if p.style.name == "Heading 1" and p.text.startswith("CHƯƠNG ")]
        if chapters != [f"CHƯƠNG {i}" for i in range(1, count + 1)]:
            raise ValueError(f"Thiếu hoặc sai thứ tự chương trong {file.name}.")
        with zipfile.ZipFile(file) as archive:
            if archive.read("word/document.xml").count(b" TOC ") != 3:
                raise ValueError(f"Thiếu mục lục tự động trong {file.name}")
    verify_chapters(*docs)
    for image, png in diagram_images(docs[0]).items():
        if not image.is_file() or image.read_bytes() != png:
            raise ValueError(f"{image.name} khác bản Word. Chạy python scripts/reports/system_figures.py.")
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
