"""Xuất bản Word sáu chương và đồng bộ hình minh họa từ bản QĐ 309."""
from pathlib import Path

from generate_qd309_reports import EXPORT_DIR, write_qd309_docx
from report_data import FULL
from system_figures import update_figures


def build_report() -> Path:
    update_figures()
    return write_qd309_docx(EXPORT_DIR / FULL.name, is_full=True)


if __name__ == "__main__":
    print(build_report())
