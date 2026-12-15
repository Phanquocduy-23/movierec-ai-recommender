"""Xuất bản Word sáu chương và đồng bộ hình minh họa từ bản QĐ 309."""
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

from generate_qd309_reports import EXPORT_DIR, write_qd309_docx
from report_data import FULL, ROOT


def generate_system_diagrams():
    """Ghép theo số hình, không phụ thuộc tên tệp media trong Word."""
    figures = {
        "2.1": "ch2_phan_loai_he_goi_y", "2.2": "ch2_nguyen_ly_knn_svd",
        "4.1": "use_case_diagram", "4.2": "cold_start_flow",
        "4.3": "architecture_diagram", "4.4": "class_sequence_diagram",
        "4.5": "erd_database_diagram",
    }
    doc = Document(FULL)
    target = ROOT / "data/processed/figures"
    target.mkdir(exist_ok=True, parents=True)
    paragraphs = doc.paragraphs
    for paragraph, caption in zip(paragraphs, paragraphs[1:]):
        images = paragraph._p.xpath(".//a:blip")
        if not images or not caption.text.startswith("Hình "):
            continue
        number = caption.text.split()[1]
        if number in figures:
            media = doc.part.related_parts[images[0].get(qn("r:embed"))]
            if media.content_type != "image/png":
                raise ValueError(f"Cần ảnh PNG cho hình {number}")
            (target / (figures.pop(number) + ".png")).write_bytes(media.blob)
    if figures:
        raise ValueError(f"Thiếu hình trong Word: {list(figures)}")


def build_report() -> Path:
    output = write_qd309_docx(EXPORT_DIR / FULL.name, is_full=True)
    generate_system_diagrams()
    return output


if __name__ == "__main__":
    print(build_report())
