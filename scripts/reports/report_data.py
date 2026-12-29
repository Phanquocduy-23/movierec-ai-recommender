"""Số liệu dùng chung cho Chương 5, báo cáo tuần và slide."""
import csv
import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
FULL = DOCS / "Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx"
SHORT = DOCS / "progress" / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx"
# Published benchmark. Do not silently switch to the latest local or quick run.
SOURCE = ROOT / "artifacts/experiments/20261109-224136/run_info.json"
RUN = json.loads(SOURCE.read_text("utf-8"))
METHODS = {"popular": "Trọng số Bayes", "user_knn": "User-KNN", "item_knn": "Item-KNN", "svd": "Biased SVD"}


def postgres_table(doc=None):
    """Đối chiếu tổng số ca pytest với từng nhóm trong Bảng 5.5."""
    if doc is None:
        from docx import Document
        doc = Document(FULL)

    def score(row):
        passed, total = map(int, row.cells[-1].text.strip().split("/"))
        if total <= 0 or not 0 <= passed <= total:
            raise ValueError("Số ca kiểm thử không hợp lệ trong Bảng 5.5.")
        return passed, total

    for table in doc.tables:
        rows = table.rows
        if [c.text.strip() for c in rows[0].cells] != ["Nhóm kiểm thử", "Nội dung kiểm tra", "Số ca đạt"]:
            continue
        if len(rows) < 3 or rows[-1].cells[0].text.strip() != "Tổng cộng":
            break
        passed, total = map(sum, zip(*(score(row) for row in rows[1:-1])))
        if (passed, total) != score(rows[-1]):
            raise ValueError("Tổng số ca ở Bảng 5.5 không khớp với các nhóm kiểm thử.")
        return table
    raise ValueError("Không tìm thấy tổng số ca kiểm thử trong Bảng 5.5.")


def postgres_score(doc=None):
    return postgres_table(doc).rows[-1].cells[-1].text.strip()


@lru_cache(maxsize=1)
def chapter5():
    """Đọc đúng bảng sau chú thích trong báo cáo, bỏ qua mục lục và danh sách bảng."""
    from docx import Document
    from docx.table import Table

    doc = Document(FULL)
    tables = {}
    dates = set()
    supplement = []
    for p in doc.paragraphs:
        if p.style.name != "Tên bảng":
            continue
        if p.text.startswith("Bảng G.1 "):
            element = p._p.getnext()
            if element is None or not element.tag.endswith("}tbl") or supplement:
                raise ValueError("Kiểm tra vị trí Bảng G.1.")
            supplement = [[c.text.strip() for c in r.cells] for r in Table(element, doc).rows[1:]]
            continue
        match = re.match(r"Bảng 5\.(\d+) ", p.text)
        if not match or not 5 <= int(match[1]) <= 15:
            continue
        number = int(match[1])
        element = p._p.getnext()
        if number in tables or element is None or not element.tag.endswith("}tbl"):
            raise ValueError(f"Kiểm tra vị trí Bảng 5.{number}.")
        tables[number] = [[c.text.strip() for c in r.cells] for r in Table(element, doc).rows]
        if number <= 11:
            source = element.getnext()
            credit = "".join(source.xpath(".//w:t/text()")) if source is not None else ""
            date = re.search(r"\d{2}/\d{2}/\d{4}", credit)
            if not date:
                raise ValueError(f"Thiếu ngày kiểm thử dưới Bảng 5.{number}.")
            dates.add(date[0])
    if set(tables) != set(range(5, 16)) or len(dates) != 1:
        raise ValueError("Thiếu bảng hoặc ngày kiểm thử ở Bảng 5.5–5.11 không thống nhất.")
    cases = [row for n in range(6, 11) for row in tables[n][1:]] + supplement + tables[11][1:]
    python_total = int(postgres_score(doc).split("/")[1])
    js_total = len(tables[11]) - 1
    expected = [f"TC{i:02}" for i in range(1, python_total + 1)]
    expected.extend(f"JS{i:02}" for i in range(1, js_total + 1))
    if [r[0] for r in cases] != expected or any(r[-1] != "Đạt" for r in cases):
        raise ValueError("Cần đối chiếu lại mã ca và kết quả trong Bảng 5.6–5.11 và G.1.")
    eligible = TEST["svd"]["n_pairs_eligible"]
    for n, col in ((12, 2), (13, 1), (14, 1)):
        counts = [[int(v.replace(".", "")) for v in row[col:col + (3 if n == 12 else 1)]]
                  for row in tables[n][1:]]
        totals = [sum(r) for r in counts] if n == 12 else [sum(r[0] for r in counts)]
        if not totals or any(total != eligible for total in totals):
            raise ValueError(f"Bảng 5.{n} không khớp số cặp tính sai số trong Bảng 5.1.")
    return tables, dates.pop()


def js_score():
    tables, _ = chapter5()
    total = len(tables[11]) - 1
    return f"{total}/{total}"


def by_method(key):
    rows = {row["method"]: row for row in RUN[key]}
    if RUN["quick"] or rows.keys() != METHODS.keys():
        raise ValueError(f"Thiếu cấu hình đầy đủ trong {key}")
    return rows


TEST = by_method("test_results")
CV = by_method("cv_results")
CHANGE = by_method("before_after_optimization")


def vn(value, places=4):
    return f"{float(value):.{places}f}".replace(".", ",")


def pct(value):
    return vn(float(value) * 100, 2) + "%"


def test_rows():
    return [[name, vn(t["rmse"]), vn(t["mae"]), pct(t["precision@10"]), pct(t["recall@10"]), pct(t["coverage"])]
            for m, name in METHODS.items() for t in [TEST[m]]]


def variation(row, metric):
    return vn(row[f"cv_{metric}_mean"]) + " ± " + vn(row[f"cv_{metric}_std"])


def tuning_rows():
    return [[name, vn(c["rmse_before"]), vn(c["rmse_after"]), vn(c["rmse_improvement_pct"], 2) + "%",
             variation(CV[m], "rmse")] for m, name in METHODS.items() for c in [CHANGE[m]]]


def baseline_rows():
    path = ROOT / "artifacts/baseline/baseline_grid_results.csv"
    with path.open(encoding="utf-8-sig", newline="") as fp:
        return [["Xác thực" if r["split"] == "validation" else "Kiểm tra", r["m"], vn(r["rmse"]),
                 vn(r["mae"]), pct(r["precision@10"]), pct(r["recall@10"])]
                for r in csv.DictReader(fp) if int(r["m"]) in (5, 10)]
