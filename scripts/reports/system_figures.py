"""Trích các hình đã duyệt trong Word, giữ nguyên nội dung và phân trang của báo cáo."""
from docx import Document
from docx.oxml.ns import qn

from report_data import FULL, ROOT

FIGURES = {
    "2.1": "ch2_phan_loai_he_goi_y",
    "2.2": "ch2_nguyen_ly_knn_svd",
    "4.1": "use_case_diagram",
    "4.2": "use_case_guest",
    "4.3": "use_case_member",
    "4.4": "use_case_admin",
    "4.5": "use_case_recommendations",
    "4.6": "cold_start_flow",
    "4.7": "activity_rating",
    "4.8": "communication_rating",
    "4.9": "sequence_rating",
    "4.10": "sequence_training",
    "4.11": "state_training",
    "4.12": "state_model_version",
    "4.13": "deployment_diagram",
    "4.14": "architecture_diagram",
    "4.15": "class_sequence_diagram",
    "4.16": "class_accounts_movies_ratings",
    "4.17": "class_dataset_training",
    "4.18": "conceptual_data_model",
    "4.19": "erd_database_diagram",
    "4.20": "erd_training_diagram",
}
TARGET = ROOT / "data/processed/figures"


def diagram_images(doc):
    """Ghép theo số hình, không phụ thuộc tên tệp media do Word sinh ra."""
    images = {}
    paragraphs = doc.paragraphs
    for paragraph, caption in zip(paragraphs, paragraphs[1:]):
        if not caption.text.startswith(("Hình 2.", "Hình 4.")) or caption.style.name != "Tên hình":
            continue
        number = caption.text.split()[1]
        links = paragraph._p.xpath(".//a:blip")
        if number not in FIGURES or number in images or len(links) != 1:
            raise ValueError(f"Kiểm tra số và ảnh của Hình {number}.")
        media = doc.part.related_parts[links[0].get(qn("r:embed"))]
        if media.content_type != "image/png":
            raise ValueError(f"Cần ảnh PNG cho Hình {number}.")
        images[number] = media.blob
    if list(images) != list(FIGURES):
        raise ValueError("Thiếu hoặc sai thứ tự hình ở Chương 2 và 4.")
    return {TARGET / (FIGURES[num] + ".png"): png for num, png in images.items()}


def update_figures():
    images = diagram_images(Document(FULL))
    TARGET.mkdir(exist_ok=True, parents=True)
    for path, png in images.items():
        if not path.exists() or path.read_bytes() != png:
            path.write_bytes(png)


if __name__ == "__main__":
    update_figures()
