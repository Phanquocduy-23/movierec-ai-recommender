"""Tự động vẽ 5 sơ đồ hệ thống/UML/CSDL & sinh Báo cáo Đồ án cơ sở 2 (.docx) chuẩn 6 Chương của Trường ĐH Nam Cần Thơ."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "docs" / "Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx"
EDA_FIG_DIR = ROOT / "data" / "processed" / "figures"
EXP_DIR = ROOT / "artifacts" / "experiments"


def generate_system_diagrams() -> None:
    """Vẽ 5 sơ đồ chuẩn cho Chương 4 (Use Case, Activity/Cold-start, Kiến trúc 3 tầng, Class & Sequence, ERD 14 bảng)."""
    EDA_FIG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Sơ đồ Use Case Tổng thể (Hình 4.1)
    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.8)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    actors = [
        (0.4, 3.5, 1.8, 0.85, "#EFF6FF", "#2563EB", "TÁC NHÂN:\nKhách truy cập\n(Guest)"),
        (0.4, 2.0, 1.8, 0.85, "#ECFDF5", "#059669", "TÁC NHÂN:\nNgười dùng\n(User - Kế thừa Guest)"),
        (0.4, 0.5, 1.8, 0.85, "#FEF2F2", "#DC2626", "TÁC NHÂN:\nQuản trị viên\n(Admin)"),
    ]
    for x, y, w, h, fc, ec, txt in actors:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", facecolor=fc, edgecolor=ec, linewidth=2))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0F172A")

    sys_box = patches.FancyBboxPatch((2.9, 0.3), 6.7, 4.1, boxstyle="round,pad=0.12", facecolor="#F8FAFC", edgecolor="#475569", linewidth=1.8)
    ax.add_patch(sys_box)
    ax.text(6.25, 4.2, "HỆ THỐNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA (MOVIEREC)", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1E3A8A")

    ucs = [
        (3.3, 3.35, 6.0, 0.65, "#DBEAFE", "#2563EB", "UC01: Tìm kiếm, Lọc phim  |  UC02: Xem chi tiết & Bảng xếp hạng Bayes  |  UC03: Đăng ký / Đăng nhập", 3.9),
        (3.3, 2.45, 6.0, 0.65, "#D1FAE5", "#059669", "UC04: Chấm/Sửa/Xóa điểm & Bình luận  |  UC05: Quản lý Muốn xem  |  UC07: Hồ sơ & Sao lưu JSON", 2.4),
        (3.3, 1.55, 6.0, 0.65, "#EDE9FE", "#7C3AED", "UC06: Nhận gợi ý cá nhân hóa (SVD / Item-KNN / Popularity) & Đối chiếu 3 mô hình", 2.4),
        (3.3, 0.55, 6.0, 0.72, "#FEE2E2", "#DC2626", "UC08: Quản trị Phim, Thể loại, User (Master-Detail)  |  UC09: Nạp MovieLens\nUC10: Huấn luyện & Rollback mô hình AI  |  UC11: Thống kê, Telemetry & Xuất Report CSV", 0.9),
    ]
    for x, y, w, h, fc, ec, txt, ay in ucs:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", facecolor=fc, edgecolor=ec, linewidth=1.5))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.2, fontweight="bold", color="#0F172A")
        ax.annotate("", xy=(x - 0.05, y + h / 2), xytext=(2.25, ay), arrowprops=dict(arrowstyle="->", lw=1.6, color=ec))

    ax.set_title("Sơ đồ Use Case Tổng quát của Hệ thống MovieRec", fontsize=11.5, fontweight="bold", color="#1E3A8A")
    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "use_case_diagram.png", dpi=160)
    plt.close(fig)

    # 2. Sơ đồ Hoạt động (Activity Diagram) Luồng Gợi ý 3 nhánh & Cold-start (Hình 4.2)
    fig, ax = plt.subplots(figsize=(10, 4.6), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    start_box = patches.FancyBboxPatch((0.3, 1.7), 2.1, 1.2, boxstyle="round,pad=0.12", facecolor="#F1F5F9", edgecolor="#475569", linewidth=2)
    ax.add_patch(start_box)
    ax.text(1.35, 2.3, "Yêu cầu Gợi ý\nGET /api/recommendations\n(Guest / User)", ha="center", va="center", fontsize=9, fontweight="bold")

    branches = [
        (3.4, 3.2, 6.2, 1.0, "#FEF3C7", "#D97706", "NHÁNH 1: COLD-START (Khách / Tài khoản mới chưa có đánh giá)\n→ Xếp hạng theo Trọng số Bayes (Popularity WR) + Khung chấm nhanh 12 phim"),
        (3.4, 1.8, 6.2, 1.0, "#DCFCE7", "#16A34A", "NHÁNH 2: CẬP NHẬT TỨC THỜI (Vừa chấm/sửa điểm mới sau lần train SVD)\n→ Lọc cộng tác Item-based KNN (Adjusted Cosine) + Giải thích 'Vì bạn thích...'"),
        (3.4, 0.4, 6.2, 1.0, "#EDE9FE", "#7C3AED", "NHÁNH 3: CÁ NHÂN HÓA SÂU (Tài khoản đã có vector ẩn p_u trong SVD Active)\n→ Dự đoán điểm bằng SVD Matrix Factorization + Giải thích láng giềng Item-KNN"),
    ]
    for x, y, w, h, fc, ec, text in branches:
        r = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12", facecolor=fc, edgecolor=ec, linewidth=1.8)
        ax.add_patch(r)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.8, color="#0F172A", fontweight="bold")
        ax.annotate("", xy=(x - 0.05, y + h / 2), xytext=(2.45, 2.3), arrowprops=dict(arrowstyle="->", lw=1.8, color=ec))

    ax.set_title("Sơ đồ Hoạt động (Activity Diagram) Luồng Gợi ý 3 Nhánh & Xử lý Cold-Start", fontsize=11.5, fontweight="bold", pad=8, color="#1E3A8A")
    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "cold_start_flow.png", dpi=160)
    plt.close(fig)

    # 3. Sơ đồ Kiến trúc 3 tầng (Hình 4.3)
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.5)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    boxes = [
        (0.4, 1.0, 2.6, 2.6, "#EEF2FF", "#4F46E5", "TẦNG GIAO DIỆN\n(Presentation Tier)\n\n• ReactJS 18 + Vite SPA\n• 12 Form Đối tượng\n• 3 Form Quy trình & Master-Detail\n• Phòng thí nghiệm 3 mô hình"),
        (3.7, 1.0, 2.6, 2.6, "#ECFDF5", "#059669", "TẦNG XỬ LÝ & AI\n(Application & AI Tier)\n\n• Python FastAPI + JWT RBAC\n• Popularity (Weighted Bayes)\n• Item-KNN (Scikit-learn)\n• SVD (Scikit-surprise)"),
        (7.0, 1.0, 2.6, 2.6, "#FFFBEB", "#D97706", "TẦNG DỮ LIỆU\n(Data & Persistence Tier)\n\n• PostgreSQL + SQLAlchemy 2.0\n• 14 bảng chuẩn hóa 3NF\n• MovieLens (100.836 ratings)\n• Model Registry (.joblib)"),
    ]
    for x, y, w, h, fc, ec, text in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", facecolor=fc, edgecolor=ec, linewidth=2)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9.2, color="#0F172A", fontweight="bold")

    ax.annotate("", xy=(3.65, 2.5), xytext=(3.05, 2.5), arrowprops=dict(arrowstyle="<->", lw=2, color="#334155"))
    ax.text(3.35, 2.75, "REST API\n(JSON/JWT)", ha="center", va="bottom", fontsize=8.5, color="#334155")
    ax.annotate("", xy=(6.95, 2.5), xytext=(6.35, 2.5), arrowprops=dict(arrowstyle="<->", lw=2, color="#334155"))
    ax.text(6.65, 2.75, "SQLAlchemy\nORM & Joblib", ha="center", va="bottom", fontsize=8.5, color="#334155")
    ax.set_title("Sơ đồ Kiến trúc Tổng thể 3 Tầng (3-Tier Architecture) của Hệ thống MovieRec", fontsize=11.5, fontweight="bold", pad=10, color="#1E3A8A")
    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "architecture_diagram.png", dpi=160)
    plt.close(fig)

    # 4. Sơ đồ Lớp (Class Diagram) Lõi AI & Dịch vụ (Hình 4.4)
    fig, ax = plt.subplots(figsize=(10, 4.6), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    cls_boxes = [
        (0.3, 2.3, 2.9, 1.8, "#EFF6FF", "#2563EB", "PopularityRecommender\n────────────────────\n+ m: float\n+ global_mean: float\n+ item_score: Series\n────────────────────\n+ fit(df)\n+ predict_many(users, items)\n+ recommend(exclude, n)"),
        (3.55, 2.3, 2.9, 1.8, "#ECFDF5", "#059669", "ItemKNNRecommender\n────────────────────\n+ k: int, shrink: float\n+ S: csr_matrix (Adjusted Cosine)\n────────────────────\n+ fit(df)\n+ recommend_profile(profile, n)\n+ explain(profile, item)\n+ similar_items(item, n)"),
        (6.8, 2.3, 2.9, 1.8, "#EDE9FE", "#7C3AED", "SVDRecommender\n────────────────────\n+ n_factors: int, reg_all: float\n+ mu, bu, bi, pu, qi: ndarray\n────────────────────\n+ fit(df) [Scikit-surprise]\n+ predict_many(users, items)\n+ recommend(user, n)"),
        (2.0, 0.25, 6.0, 1.45, "#FEF3C7", "#D97706", "ModelRegistry & RecommenderService (Đóng gói & Điều phối)\n────────────────────────────────────────────────────\n- _cache: OrderedDict (LRU Cache)    - _active_version: str\n+ get(db) -> (bundle, version)       + recommend(db, user, method, n) -> RecommendationOut"),
    ]
    for x, y, w, h, fc, ec, txt in cls_boxes:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", facecolor=fc, edgecolor=ec, linewidth=1.8))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.0, color="#0F172A", fontweight="bold")

    ax.annotate("", xy=(1.75, 2.25), xytext=(3.8, 1.75), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
    ax.annotate("", xy=(5.0, 2.25), xytext=(5.0, 1.75), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
    ax.annotate("", xy=(8.25, 2.25), xytext=(6.2, 1.75), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
    ax.set_title("Sơ đồ Lớp (Class Diagram) các Mô hình AI & Dịch vụ Điều phối Gợi ý", fontsize=11.5, fontweight="bold", color="#1E3A8A")
    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "class_sequence_diagram.png", dpi=160)
    plt.close(fig)

    # 5. Sơ đồ Quan hệ Cơ sở dữ liệu (Database Diagram / ERD 14 bảng) (Hình 4.5)
    fig, ax = plt.subplots(figsize=(10, 5.0), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.0)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    db_groups = [
        (0.3, 2.7, 2.8, 1.8, "#EFF6FF", "#2563EB", "NHÓM TÀI KHOẢN (2 bảng)\n──────────────────\n1. roles (id PK, name UK)\n2. users (id PK, username UK,\n   email UK, password_hash,\n   role_id FK, ratings_updated_at)"),
        (3.6, 2.7, 2.8, 1.8, "#ECFDF5", "#059669", "NHÓM TƯƠNG TÁC (2 bảng)\n──────────────────\n3. ratings (id PK, user_id FK,\n   movie_id FK, score CHECK,\n   comment, UNIQUE(user,movie))\n4. watchlist_items (id PK,\n   user_id FK, movie_id FK, note)"),
        (6.9, 2.7, 2.8, 1.8, "#FEF3C7", "#D97706", "NHÓM DANH MỤC PHIM (4 bảng)\n──────────────────\n5. movies (id PK, movielens_id UK,\n   title, year, rating_count, rating_sum)\n6. genres (id PK, name UK)\n7. movie_genres (movie_id, genre_id)\n8. movie_links (movie_id, imdb_id)"),
        (0.8, 0.35, 4.0, 1.75, "#F3E8FF", "#7C3AED", "NHÓM DỮ LIỆU MOVIELENS (3 bảng)\n──────────────────────────────\n9. dataset_versions (id PK, file_sha256 UK)\n10. dataset_ratings (id PK, dataset_version_id FK,\n    source_user_id, movie_id FK, score)\n11. import_jobs (id PK, created_by FK, status)"),
        (5.3, 0.35, 4.1, 1.75, "#FEE2E2", "#DC2626", "NHÓM MÔ HÌNH AI & THỰC NGHIỆM (3 bảng)\n──────────────────────────────\n12. model_versions (id PK, version UK, status)\n13. training_runs (id PK, model_version_id FK)\n14. evaluation_results & recommendation_events"),
    ]
    for x, y, w, h, fc, ec, txt in db_groups:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", facecolor=fc, edgecolor=ec, linewidth=1.8))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.0, color="#0F172A", fontweight="bold")

    ax.annotate("", xy=(3.55, 3.6), xytext=(3.15, 3.6), arrowprops=dict(arrowstyle="->", lw=1.8, color="#1E293B"))
    ax.text(3.35, 3.75, "1:N", ha="center", fontsize=8, fontweight="bold")
    ax.annotate("", xy=(6.45, 3.6), xytext=(6.85, 3.6), arrowprops=dict(arrowstyle="<-", lw=1.8, color="#1E293B"))
    ax.text(6.65, 3.75, "N:1", ha="center", fontsize=8, fontweight="bold")
    ax.annotate("", xy=(8.3, 2.65), xytext=(4.5, 2.1), arrowprops=dict(arrowstyle="<-", lw=1.5, color="#475569"))
    ax.annotate("", xy=(1.7, 2.65), xytext=(6.5, 2.1), arrowprops=dict(arrowstyle="<-", lw=1.5, color="#475569"))
    ax.set_title("Sơ đồ Lược đồ Cơ sở Dữ liệu Quan hệ 14 Bảng (Database Diagram / PDM)", fontsize=11.5, fontweight="bold", color="#1E3A8A")
    fig.tight_layout()
    fig.savefig(EDA_FIG_DIR / "erd_database_diagram.png", dpi=160)
    plt.close(fig)


def find_latest_exp_fig_dir() -> Path | None:
    if not EXP_DIR.exists():
        return None
    runs = sorted([d for d in EXP_DIR.iterdir() if d.is_dir()], reverse=True)
    for r in runs:
        fdir = r / "figures"
        if fdir.exists():
            return fdir
    return None


def _p(text: str, bold: bool = False, italic: bool = False, size_half_pt: int = 26,
       align: str = "both", color: str = "000000", space_after: int = 120) -> str:
    b_tag = "<w:b/>" if bold else ""
    i_tag = "<w:i/>" if italic else ""
    return (
        f'<w:p><w:pPr><w:jc w:val="{align}"/><w:spacing w:after="{space_after}" w:line="360" w:lineRule="auto"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>{b_tag}{i_tag}'
        f'<w:color w:val="{color}"/><w:sz w:val="{size_half_pt}"/><w:szCs w:val="{size_half_pt}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'
    )


def _h1(text: str) -> str:
    return _p(text, bold=True, size_half_pt=32, align="left", color="1E3A8A", space_after=180)


def _h2(text: str) -> str:
    return _p(text, bold=True, size_half_pt=28, align="left", color="0F172A", space_after=140)


def _h3(text: str) -> str:
    return _p(text, bold=True, italic=True, size_half_pt=26, align="left", color="1E293B", space_after=100)


def _bullet(text: str) -> str:
    return _p(f"•  {text}", bold=False, size_half_pt=26, align="both", space_after=90)


def _img(rel_id: str, doc_pr_id: int, caption: str, cx: int = 5120640, cy: int = 2643200) -> str:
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
    cap = _p(caption, italic=True, size_half_pt=24, align="center", color="334155", space_after=160)
    return drawing + cap


def _table(headers: list[str], rows: list[list[str]]) -> str:
    xml = [
        '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders></w:tblPr>'
    ]
    xml.append("<w:tr>")
    for h in headers:
        xml.append(
            '<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="E2E8F0"/></w:tcPr>'
            + _p(h, bold=True, size_half_pt=24, align="center", space_after=60)
            + "</w:tc>"
        )
    xml.append("</w:tr>")
    for r in rows:
        xml.append("<w:tr>")
        for cell in r:
            xml.append("<w:tc>" + _p(str(cell), bold=False, size_half_pt=24, align="left", space_after=60) + "</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>" + _p("", space_after=80))
    return "".join(xml)


def build_report() -> Path:
    generate_system_diagrams()
    body = []
    media_files: list[tuple[str, str, Path]] = []

    def register_img(path: Path | None, caption: str) -> None:
        if path and path.exists():
            idx = len(media_files) + 1
            rel_id = f"rIdImg{idx}"
            media_name = f"media/fig_{idx}.png"
            media_files.append((rel_id, media_name, path))
            body.append(_img(rel_id, idx, caption))

    # =========================================================================
    # TRANG BÌA CHUẨN TRƯỜNG ĐẠI HỌC NAM CẦN THƠ
    # =========================================================================
    body.append(_p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, size_half_pt=28, align="center", space_after=60))
    body.append(_p("TRƯỜNG ĐẠI HỌC NAM CẦN THƠ — KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size_half_pt=28, align="center", space_after=220))
    body.append(_p("BÁO CÁO ĐỒ ÁN CƠ SỞ 2", bold=True, size_half_pt=36, align="center", color="1E3A8A", space_after=200))
    body.append(_p("ĐỀ TÀI: XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG", bold=True, size_half_pt=30, align="center", color="0F172A", space_after=260))
    body.append(_p("Giảng viên hướng dẫn: Thầy Võ Văn Phúc", bold=True, size_half_pt=28, align="center", space_after=100))
    body.append(_p("Sinh viên thực hiện: Phan Quốc Duy", bold=True, size_half_pt=28, align="center", space_after=80))
    body.append(_p("Mã số sinh viên: 235019  |  Ngày sinh: 23/02/2005  |  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="center", space_after=80))
    body.append(_p("Ngành: Công nghệ thông tin  —  Cần Thơ, Năm 2026", bold=False, size_half_pt=26, align="center", space_after=300))

    # =========================================================================
    # MỤC LỤC BÁO CÁO (6 CHƯƠNG THEO ĐỀ CƯƠNG MẪU C1)
    # =========================================================================
    body.append(_h1("MỤC LỤC"))
    body.append(_bullet("Chương 1. Giới thiệu (Lý do chọn đề tài, mục tiêu, đối tượng và phạm vi nghiên cứu)"))
    body.append(_bullet("Chương 2. Cơ sở lý luận và phương pháp nghiên cứu (Hệ thống gợi ý, lọc cộng tác, KNN theo phim, SVD và phương pháp đánh giá)"))
    body.append(_bullet("Chương 3. Giới thiệu tổng quan đề tài nghiên cứu (Mô tả bài toán, dữ liệu MovieLens và giải pháp đề xuất)"))
    body.append(_bullet("Chương 4. Phân tích và thiết kế hệ thống (Yêu cầu, mô hình UML, thiết kế cơ sở dữ liệu, kiến trúc và giao diện)"))
    body.append(_bullet("Chương 5. Kết quả đề tài (Website, kết quả kiểm thử, kết quả thực nghiệm và nhận xét)"))
    body.append(_bullet("Chương 6. Kết luận (Đánh giá mức độ đạt mục tiêu, hạn chế và hướng phát triển)"))
    body.append(_bullet("Tài liệu tham khảo"))

    # =========================================================================
    # CHƯƠNG 1: GIỚI THIỆU
    # =========================================================================
    body.append(_h1("CHƯƠNG 1: GIỚI THIỆU"))
    body.append(_h2("1.1. Lý do chọn đề tài và nhu cầu thực tiễn"))
    body.append(_p("Khi muốn tìm một bộ phim để xem trên các nền tảng trực tuyến, người dùng có thể tìm theo tên, lọc theo thể loại hoặc tham khảo danh sách phim phổ biến. Tìm kiếm theo tên phù hợp khi người dùng đã biết rõ phim cần tìm; lọc theo thể loại giúp thu hẹp danh mục; danh sách phổ biến giúp khám phá phim được nhiều người quan tâm, nhưng cùng một danh sách tĩnh không thể phù hợp với sở thích riêng biệt của từng cá nhân."))
    body.append(_p("Website đề xuất cho phép người dùng chấm điểm các bộ phim đã xem trên thang 0.5 – 5.0 sao. Hệ thống sử dụng các điểm đánh giá đó để huấn luyện mô hình Trí tuệ nhân tạo xếp hạng những phim người dùng chưa chấm và đưa ra gợi ý cá nhân hóa, đồng thời hỗ trợ danh sách phim phổ biến theo trọng số Bayes cho người dùng mới (Cold-start)."))

    body.append(_h2("1.2. Mục tiêu nghiên cứu"))
    body.append(_h3("1.2.1. Mục tiêu tổng quát"))
    body.append(_p("Xây dựng hoàn chỉnh website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng."))
    body.append(_h3("1.2.2. Mục tiêu cụ thể"))
    body.append(_bullet("Xây dựng cơ sở dữ liệu PostgreSQL (14 bảng chuẩn hóa 3NF qua SQLAlchemy ORM) lưu danh mục phim, thể loại, tài khoản, điểm đánh giá, danh sách muốn xem và phiên bản mô hình."))
    body.append(_bullet("Xây dựng chức năng tìm kiếm, lọc theo thể loại, năm phát hành, xem chi tiết phim, bảng xếp hạng và xem danh sách phim phổ biến."))
    body.append(_bullet("Cho phép người dùng đăng ký, đăng nhập (JWT + Bcrypt), chấm hoặc sửa/xóa điểm đánh giá, viết bình luận, lưu phim muốn xem và nhận gợi ý cá nhân hóa."))
    body.append(_bullet("Xây dựng phân hệ Quản trị viên quản lý phim, thể loại, tài khoản (Form Master-Detail), nạp dữ liệu và huấn luyện mô hình; kiểm soát quyền truy cập theo vai trò user và admin."))
    body.append(_bullet("Thực nghiệm Lọc cộng tác dựa trên phim (Item-based KNN) và Phân rã ma trận SVD trên dữ liệu MovieLens; đánh giá sai số dự đoán điểm bằng RMSE và MAE."))
    body.append(_bullet("So sánh danh sách gợi ý Top-10 của hai mô hình với phương pháp gợi ý theo độ phổ biến bằng Precision@10, Recall@10 và Catalog Coverage."))
    body.append(_bullet("Tích hợp bộ gợi ý 3 nhánh vào website và kiểm thử toàn diện luồng chấm điểm, nhận gợi ý và xử lý người dùng mới."))

    body.append(_h2("1.3. Đối tượng và phạm vi nghiên cứu"))
    body.append(_bullet("Đối tượng nghiên cứu: Phương pháp gợi ý theo độ phổ biến (Weighted Rating), Lọc cộng tác theo phim bằng KNN (Adjusted Cosine) và Phân rã ma trận SVD; dữ liệu MovieLens và kiến trúc Web Client-Server (ReactJS + FastAPI + PostgreSQL)."))
    body.append(_bullet("Phạm vi dữ liệu: Bộ dữ liệu chuẩn MovieLens latest-small do GroupLens Research (Đại học Minnesota) cung cấp gồm 100.836 lượt đánh giá của 610 người dùng cho 9.742 bộ phim."))
    body.append(_bullet("Phạm vi kỹ thuật: Website phục vụ 3 tác nhân (Khách truy cập, Người dùng đã đăng nhập, Quản trị viên); tách biệt hoàn toàn định danh người dùng MovieLens (ml:<id>) và tài khoản đăng ký trên website (web:<id>)."))

    # =========================================================================
    # CHƯƠNG 2: CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU
    # =========================================================================
    body.append(_h1("CHƯƠNG 2: CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU"))
    body.append(_h2("2.1. Tổng quan về Hệ thống gợi ý và Tài liệu nghiên cứu liên quan"))
    body.append(_bullet("Sarwar và cộng sự (2001) — Item-based Collaborative Filtering Recommendation Algorithms: Đề xuất xác định mức độ tương đồng giữa các mục (phim) dựa trên vector đánh giá đã trừ trung bình của người dùng (Adjusted Cosine), giúp ma trận tương đồng ổn định và giải thích được lý do gợi ý."))
    body.append(_bullet("Koren, Bell và Volinsky (2009) — Matrix Factorization Techniques for Recommender Systems: Biểu diễn người dùng và phim bằng các vector nhân tố tiềm ẩn (Latent Factors) học từ dữ liệu đánh giá thông qua mô hình SVD có điều chuẩn L2."))
    body.append(_bullet("Harper và Konstan (2015) — The MovieLens Datasets: History and Context: Trình bày cấu trúc, quy chuẩn thu thập và vai trò của bộ dữ liệu chuẩn MovieLens trong nghiên cứu hệ thống gợi ý."))

    body.append(_h2("2.2. Phương pháp gợi ý theo độ phổ biến (Popularity Weighted Rating)"))
    body.append(_p("Để tránh hiện tượng một bộ phim chỉ có 1–2 lượt chấm 5.0 sao đứng đầu bảng xếp hạng, hệ thống áp dụng công thức Trọng số Bayes (IMDb Weighted Rating): WR_i = (v_i / (v_i + m)) * R_i + (m / (v_i + m)) * C. Trong đó v_i là số lượt đánh giá của phim i, R_i là điểm trung bình của phim i, C là điểm trung bình toàn cục trên tập huấn luyện, và m là ngưỡng số lượt đánh giá tối thiểu."))

    body.append(_h2("2.3. Lọc cộng tác dựa trên phim (Item-based Collaborative Filtering sử dụng KNN)"))
    body.append(_p("Mỗi bộ phim i được biểu diễn bởi vector điểm đánh giá đã chuẩn hóa theo trung bình của từng người dùng u: r_tilde(u, i) = r(u, i) - mu_u. Độ tương đồng Adjusted Cosine giữa hai phim i và j được tính trên tập người dùng U_ij cùng đánh giá cả hai phim. Mô hình sử dụng KNN để chọn k láng giềng gần nhất và dự đoán điểm theo công thức: r_hat(u, i) = mu_u + [sum_{j in N_k(i)} s_ij * (r_uj - mu_u)] / [sum_{j in N_k(i)} |s_ij| + shrink]."))

    body.append(_h2("2.4. Phân rã ma trận SVD (Matrix Factorization trong Scikit-surprise)"))
    body.append(_p("Mô hình SVD chiếu người dùng u và bộ phim i vào không gian nhân tố tiềm ẩn số chiều f với công thức dự đoán: r_hat(u, i) = mu + b_u + b_i + p_u^T * q_i. Các tham số độ lệch (b_u, b_i) và vector tiềm ẩn (p_u, q_i) được tối ưu bằng thuật toán Stochastic Gradient Descent (SGD) tối thiểu hóa hàm mất mát bình phương có điều chuẩn L2 (lambda): min sum (r_ui - r_hat_ui)^2 + lambda * (b_u^2 + b_i^2 + ||p_u||^2 + ||q_i||^2)."))

    body.append(_h2("2.5. Các chỉ số đánh giá chất lượng mô hình"))
    body.append(_bullet("Nhóm chỉ số sai số dự đoán điểm (Rating Prediction): RMSE = sqrt((1/|T|) * sum (r_ui - r_hat_ui)^2) và MAE = (1/|T|) * sum |r_ui - r_hat_ui|. RMSE phạt nặng các sai số lớn hơn MAE."))
    body.append(_bullet("Nhóm chỉ số chất lượng danh sách gợi ý Top-10 (Top-N Ranking): Với ngưỡng phim phù hợp là r_ui >= 4.0 trong tập kiểm tra, Precision@10 = |Top10(u) giao Rel(u)| / 10 đo tỷ lệ phim gợi ý đúng sở thích; Recall@10 = |Top10(u) giao Rel(u)| / |Rel(u)| đo tỷ lệ thu hồi các phim người dùng yêu thích."))
    body.append(_bullet("Độ phủ danh mục (Catalog Coverage): Tỷ lệ phần trăm số bộ phim khác nhau xuất hiện trong danh sách Top-10 của toàn bộ người dùng trên tổng số phim của hệ thống."))

    # =========================================================================
    # CHƯƠNG 3: GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU (DỮ LIỆU & GIẢI THUẬT)
    # =========================================================================
    body.append(_h1("CHƯƠNG 3: GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU"))
    body.append(_h2("3.1. Phân tích, đánh giá và lựa chọn tập dữ liệu đầu vào"))
    body.append(_p("Để lựa chọn tập dữ liệu phù hợp cho bài toán lọc cộng tác dựa trên đánh giá người dùng, đề tài tiến hành đối sánh các bộ dữ liệu chuẩn quốc tế trong lĩnh vực Recommender Systems:"))
    body.append(_table(
        ["Bộ dữ liệu", "Nguồn phát hành", "Đặc điểm chính", "Lý do chọn / Không chọn"],
        [
            ["MovieLens (ml-latest-small)", "GroupLens Research (ĐH Minnesota)", "100.836 đánh giá (0.5–5.0 sao), 610 người dùng, 9.742 phim, có timestamp, genres và mã IMDb/TMDB", "ĐƯỢC CHỌN: Chuẩn mực học thuật, có đầy đủ lịch sử theo thời gian và ánh xạ IMDb để hiển thị Poster/Trailer thực tế"],
            ["IMDb / TMDB Metadata", "IMDb.com & TheMovieDB", "Chỉ cung cấp điểm trung bình tổng hợp của từng bộ phim, không công khai ma trận người dùng u chấm phim i", "Không thể dùng đơn lẻ để huấn luyện Collaborative Filtering vì thiếu lịch sử cá nhân (chỉ dùng bổ sung Poster/Trailer)"],
            ["Netflix Prize Dataset", "Netflix (2006–2009)", "100 triệu đánh giá (1–5 sao), dung lượng lớn, không có thông tin thể loại hay liên kết IMDb", "Dữ liệu quá cũ (tới 2005), thiếu metadata thể loại và quá nặng cho triển khai thực nghiệm lặp lại trên máy cá nhân"],
        ],
    ))

    body.append(_h2("3.2. Phân tích thuộc tính đặc trưng và giá trị biên của dữ liệu đầu vào"))
    body.append(_p("Bảng dưới đây phân tích chi tiết tên thuộc tính, ý nghĩa, giá trị biên lý thuyết (theo quy ước miền giá trị) và giá trị biên thực tế quan sát được trên bộ dữ liệu MovieLens latest-small:"))
    body.append(_table(
        ["Tệp / Thuộc tính", "Ý nghĩa thuộc tính", "Kiểu dữ liệu", "Giá trị biên lý thuyết", "Giá trị biên thực tế trong dữ liệu", "Đặc tính dữ liệu"],
        [
            ["ratings.userId", "Mã định danh ẩn danh của người dùng", "Số nguyên (int)", "[1, +∞)", "Min = 1, Max = 610 (610 người dùng duy nhất)", "Mỗi người dùng có tối thiểu 20 đánh giá, nhiều nhất 2.698 đánh giá"],
            ["ratings.movieId", "Mã định danh bộ phim trong MovieLens", "Số nguyên (int)", "[1, +∞)", "Min = 1, Max = 193.609 (9.724 phim có điểm)", "Không liên tục do một số mã phim cũ trong kho GroupLens đã ngừng sử dụng"],
            ["ratings.rating", "Điểm đánh giá của người dùng cho phim", "Số thực (float)", "[0.5, 5.0], bước nhảy 0.5", "Min = 0.5, Max = 5.0, Trung bình = 3.5016, Độ lệch chuẩn = 1.0425", "Phân phối lệch trái nhẹ (người dùng có xu hướng chấm 3.5 – 4.0 sao nhiều nhất)"],
            ["ratings.timestamp", "Thời điểm chấm điểm (Unix epoch giây)", "Số nguyên (int64)", "[0, 2^63 - 1]", "Min = 828.124.615 (29/03/1996), Max = 1.537.799.250 (24/09/2018)", "Dùng để sắp xếp lịch sử theo thời gian cho từng người dùng (Temporal Split)"],
            ["movies.title", "Tên bộ phim kèm năm phát hành trong ngoặc", "Chuỗi (string)", "Độ dài 1 – 500 ký tự", "Độ dài 2 – 158 ký tự; Năm phát hành từ 1902 đến 2018", "Cần tách biểu thức chính quy (Regex) để trích xuất cột year (năm phát hành)"],
            ["movies.genres", "Danh sách thể loại phân cách bởi dấu '|'", "Chuỗi đa trị", "1 – 20 thể loại chuẩn", "19 thể loại chuẩn + '(no genres listed)' (tổng 20 nhãn)", "Thuộc tính đa trị, cần chuẩn hóa về 1NF thành bảng genres và movie_genres"],
            ["links.imdbId / tmdbId", "Mã ánh xạ sang IMDb và TMDB quốc tế", "Chuỗi / Số nguyên", "7–8 chữ số", "9.742 dòng ánh xạ hợp lệ (ví dụ tt0114709)", "Dùng để đồng bộ Poster, Trailer YouTube, đạo diễn và diễn viên thực tế"],
        ],
    ))

    body.append(_h2("3.3. Tiến trình tiền xử lý dữ liệu và quy ước chia tập thực nghiệm"))
    body.append(_bullet("Kiểm tra toàn vẹn dữ liệu đầu vào: Tính mã băm SHA-256 của từng tệp CSV gốc lưu tại data/raw/ml-latest-small/ để đảm bảo tính tái lập khoa học."))
    body.append(_bullet("Làm sạch và khử trùng lặp: Loại bỏ các dòng thiếu khóa, kiểm tra ràng buộc miền giá trị rating thuộc [0.5, 5.0], nếu một người dùng chấm cùng một bộ phim nhiều lần thì giữ lại bản ghi có timestamp mới nhất."))
    body.append(_bullet("Chia tập theo thời gian từng người dùng (Per-user Temporal Split 70/15/15): Với mỗi người dùng u, sắp xếp các đánh giá tăng dần theo (timestamp, movieId), đưa 70% đầu (70.580 dòng) vào tập Train, 15% tiếp theo (15.145 dòng) vào tập Validation để chọn siêu tham số, và 15% mới nhất (15.111 dòng) vào tập Test. Kiểm tra giao thoa giữa 3 tập bằng 0 (không rò rỉ dữ liệu từ tương lai về quá khứ)."))

    body.append(_h2("3.4. Đặc tả giải thuật, thư viện hàm và kịch bản kỹ thuật"))
    body.append(_table(
        ["Giải thuật / Kỹ thuật", "Thư viện & Hàm / Lớp sử dụng", "Tham số đầu vào chính", "Cơ chế vận hành & Đầu ra"],
        [
            ["Tiền xử lý & Thống kê dữ liệu", "pandas.DataFrame, numpy.bincount, scipy.sparse.csr_matrix", "DataFrame (user, item, rating, timestamp)", "Vector hóa phép trừ trung bình người dùng và nén ma trận thưa CSR (độ thưa 98.30%)"],
            ["Popularity (Weighted Rating)", "recsys.algorithms.PopularityRecommender (NumPy + Pandas)", "m in {5, 10, 25, 50} (chọn m = 5 trên tập Val cho dự đoán điểm, m = 50 cho bảng xếp hạng)", "Tính điểm trọng số Bayes WR_i cho từng phim; trả về mảng dự đoán hoặc danh sách Top-N"],
            ["Item-based KNN (Adjusted Cosine)", "sklearn.neighbors.NearestNeighbors + ItemKNNRecommender", "k in {20, 40}, metric='cosine', algorithm='brute', shrink in {0.0, 10.0}", "Tìm k phim láng giềng gần nhất trên ma trận điểm đã trừ trung bình mu_u; hỗ trợ chấm điểm trực tiếp từ hồ sơ mới (recommend_profile) và giải thích (explain)"],
            ["Phân rã ma trận SVD", "surprise.SVD, surprise.Dataset, surprise.Reader (kèm fallback scipy.sparse.linalg.svds)", "n_factors in {20, 50}, n_epochs = 20, lr_all = 0.005, reg_all = 0.02", "Tối ưu SGD tìm mu, b_u, b_i, P, Q; trích xuất ma trận NumPy để phục vụ dự đoán Top-N thời gian thực trong < 5ms"],
        ],
    ))

    # =========================================================================
    # CHƯƠNG 4: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG (CHUẨN SƠ ĐỒ THẦY PHÚC)
    # =========================================================================
    body.append(_h1("CHƯƠNG 4: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG"))
    body.append(_h2("4.1. Phân tích hệ thống"))
    body.append(_h3("4.1.1. Khảo sát hiện trạng và mô tả bài toán"))
    body.append(_p("Các trang tra cứu phim truyền thống thường chỉ cung cấp bộ lọc tĩnh theo thể loại hoặc năm phát hành. Khi danh mục lên tới gần 10.000 bộ phim, người dùng mất nhiều thời gian tìm kiếm mà vẫn khó chọn được phim hợp sở thích. Hệ thống MovieRec giải quyết bài toán này bằng cách kết hợp cổng thông tin điện ảnh trực tuyến với bộ máy suy luận Lọc cộng tác 3 nhánh."))

    body.append(_h3("4.1.2. Xác định các tác nhân (Actors)"))
    body.append(_table(
        ["Tác nhân (Actor)", "Vai trò trong hệ thống", "Các chức năng được phép thực hiện"],
        [
            ["Khách truy cập (Guest)", "Người dùng chưa đăng nhập", "Tìm kiếm, lọc phim đa tiêu chí, xem chi tiết phim, xem phòng chiếu/trailer, xem bảng xếp hạng Bayes, đối chiếu 2 bộ phim và xem gợi ý theo độ phổ biến"],
            ["Người dùng (User)", "Tài khoản thành viên (kế thừa Guest)", "Đăng nhập JWT, chấm/sửa/xóa điểm (0.5–5.0 sao), viết bình luận (có cảnh báo Spoiler), lưu danh sách Muốn xem, nhận gợi ý cá nhân hóa (SVD / Item-KNN), đối sánh 3 mô hình song song, thống kê gu cá nhân và sao lưu/khôi phục JSON"],
            ["Quản trị viên (Admin)", "Tài khoản quản trị hệ thống", "Toàn quyền quản lý Phim, Thể loại, Người dùng (Form Master-Detail), nạp dữ liệu MovieLens (SHA-256), kích hoạt huấn luyện mô hình nền, phát hành/rollback mô hình, xem nhật ký Telemetry AI, kiểm duyệt bình luận và xuất báo cáo CSV"],
        ],
    ))

    body.append(_h3("4.1.3. Xác định yêu cầu chức năng và phi chức năng"))
    body.append(_bullet("Yêu cầu chức năng: Đảm bảo đầy đủ các nhóm chức năng Tra cứu & Khám phá, Đánh giá & Bình luận cộng đồng, Gợi ý cá nhân hóa 3 nhánh, Hồ sơ cá nhân & Danh sách muốn xem, và Quản trị hệ thống 7 phân hệ."))
    body.append(_bullet("Yêu cầu phi chức năng: (1) Hiệu năng: Thời gian phản hồi API gợi ý Top-10 < 100ms nhờ lưu sẵn ma trận NumPy/CSR trong bộ nhớ và LRU Cache; (2) Bảo mật: Mật khẩu băm Bcrypt, xác thực JWT HS256, chống lỗi IDOR bằng cách luôn lấy user_id từ token; (3) Độ tin cậy: Huấn luyện mô hình chạy bất đồng bộ ở nền (BackgroundTasks), có bước kiểm định validate_bundle() trước khi kích hoạt."))

    body.append(_h3("4.1.4. Sơ đồ Use Case tổng quát"))
    register_img(EDA_FIG_DIR / "use_case_diagram.png", "Hình 4.1: Sơ đồ Use Case tổng quát của hệ thống gợi ý phim cá nhân hóa MovieRec.")

    body.append(_h3("4.1.5. Đặc tả các Use Case chính"))
    body.append(_table(
        ["Mã & Tên Use Case", "Tác nhân", "Tiền điều kiện", "Luồng sự kiện chính", "Luồng ngoại lệ & Hậu điều kiện"],
        [
            ["UC04: Chấm, sửa, xóa điểm & bình luận", "User", "Đã đăng nhập JWT; phim đang hoạt động (is_active=true)", "1. User chọn điểm s in [0.5, 5.0] và nhập bình luận.\n2. Gửi PUT /api/ratings/{movie_id}.\n3. Backend kiểm tra 2*s là số nguyên, upsert bảng ratings, cập nhật movie.rating_count, rating_sum và user.ratings_updated_at.", "Nếu điểm ngoài [0.5, 5.0] trả mã 422. Hậu điều kiện: Hồ sơ điểm cập nhật tức thời cho nhánh Item-KNN."],
            ["UC06: Nhận gợi ý phim cá nhân hóa", "Guest / User", "Đã nạp danh mục phim và gói mô hình active", "1. Gửi GET /api/recommendations.\n2. Nếu chưa có đánh giá -> Nhánh Popularity WR.\n3. Nếu mới chấm/sửa điểm sau trained_at -> Nhánh Item-KNN trực tiếp từ hồ sơ.\n4. Nếu đã có trong SVD -> Nhánh SVD + giải thích Item-KNN.\n5. Loại bỏ phim đã xem & ghi nhận RecommendationEvent.", "Nếu thiếu láng giềng thì bù bằng phim Popularity (fallback=true)."],
            ["UC10: Huấn luyện & Phát hành mô hình AI", "Admin", "Đăng nhập quyền Admin; không có tiến trình train khác đang chạy", "1. Admin gửi POST /api/admin/train.\n2. Backend tạo bản ghi TrainingRun(running) và chạy nền.\n3. Gộp dataset_ratings (ml:id) + ratings (web:id), huấn luyện Popularity, ItemKNN, SVD.\n4. Kiểm định validate_bundle() rồi kích hoạt ModelVersion mới.", "Nếu đang có job chạy trả 409 Conflict; nếu lỗi giữ nguyên mô hình active hiện tại."],
        ],
    ))

    body.append(_h3("4.1.6. Sơ đồ Hoạt động (Activity Diagram)"))
    register_img(EDA_FIG_DIR / "cold_start_flow.png", "Hình 4.2: Sơ đồ hoạt động (Activity Diagram) quy trình điều phối gợi ý 3 nhánh và xử lý Cold-Start.")

    body.append(_h2("4.2. Thiết kế hệ thống"))
    body.append(_h3("4.2.1. Thiết kế kiến trúc tổng thể (3-Tier Architecture)"))
    body.append(_p("Hệ thống được thiết kế theo kiến trúc 3 tầng tách biệt: Tầng Giao diện (ReactJS 18 SPA), Tầng Dịch vụ & Suy luận AI (FastAPI + RecSys Engine), và Tầng Dữ liệu (PostgreSQL + SQLAlchemy 2.0 ORM + Kho lưu trữ mô hình Joblib)."))
    register_img(EDA_FIG_DIR / "architecture_diagram.png", "Hình 4.3: Sơ đồ kiến trúc tổng thể 3 tầng (Presentation – Application/AI – Data Tier).")

    body.append(_h3("4.2.2. Thiết kế xử lý hướng đối tượng (OOP & Class Diagram)"))
    body.append(_p("Hệ thống áp dụng chặt chẽ 4 nguyên lý Lập trình Hướng đối tượng (OOP): (1) Đóng gói (Encapsulation): ModelRegistry đóng gói khóa luồng (_lock), bộ nhớ đệm LRU (_cache) và trạng thái mô hình; (2) Đa hình (Polymorphism): Cả 3 lớp PopularityRecommender, ItemKNNRecommender, SVDRecommender đều cài đặt giao diện thống nhất fit(), predict_many(), recommend() giúp bộ điều phối gọi linh hoạt; (3) Kế thừa (Inheritance): Các lớp thực thể ORM kế thừa từ lớp cơ sở DeclarativeBase và các lược đồ dữ liệu kế thừa từ pydantic.BaseModel."))
    register_img(EDA_FIG_DIR / "class_sequence_diagram.png", "Hình 4.4: Sơ đồ Lớp (Class Diagram) các mô hình gợi ý AI và dịch vụ điều phối.")

    body.append(_h2("4.3. Phân tích và Thiết kế Cơ sở dữ liệu (CSDL)"))
    body.append(_h3("4.3.1. Phân tích yêu cầu dữ liệu & Mô hình dữ liệu Khái niệm (CDM)"))
    body.append(_p("Dữ liệu của hệ thống được chia thành 5 nhóm thực thể nghiệp vụ chính: (1) Tài khoản & Vai trò (Roles, Users); (2) Danh mục Phim & Thể loại (Movies, Genres, MovieLinks); (3) Tương tác Người dùng (Ratings, WatchlistItems); (4) Dữ liệu huấn luyện MovieLens gốc (DatasetVersions, DatasetRatings, ImportJobs); và (5) Quản lý Mô hình AI & Thực nghiệm (ModelVersions, TrainingRuns, EvaluationResults, RecommendationEvents)."))

    body.append(_h3("4.3.2. Chuẩn hóa Cơ sở dữ liệu (1NF -> 2NF -> 3NF)"))
    body.append(_bullet("Chuẩn 1NF (Nguyên tố hóa thuộc tính đa trị): Trong tệp movies.csv gốc, cột genres lưu chuỗi đa trị 'Action|Adventure|Sci-Fi'. Hệ thống tách thành bảng genres(id, name) và bảng liên kết movie_genres(movie_id, genre_id). Mọi cột trong 14 bảng đều chứa giá trị nguyên tố -> Đạt 1NF."))
    body.append(_bullet("Chuẩn 2NF (Loại bỏ phụ thuộc hàm bộ phận): Ở bảng khóa ghép movie_genres(movie_id, genre_id), các thuộc tính mô tả tên phim nằm ở bảng movies và tên thể loại nằm ở bảng genres, không có thuộc tính phi khóa phụ thuộc vào một phần khóa chính -> Đạt 2NF."))
    body.append(_bullet("Chuẩn 3NF (Loại bỏ phụ thuộc bắc cầu): Thông tin tên vai trò và mô tả quyền được tách sang bảng roles(id, name, description), bảng users chỉ giữ khóa ngoại role_id. Thông tin mã IMDb/TMDB được tách sang bảng movie_links(movie_id, imdb_id, tmdb_id) -> Đạt 3NF."))

    body.append(_h3("4.3.3. Thiết kế Mô hình dữ liệu Logic (LDM) & Vật lý (PDM)"))
    body.append(_p("Lược đồ quan hệ 14 bảng của hệ thống được triển khai thông qua SQLAlchemy 2.0 và quản lý phiên bản bằng Alembic Migration:"))
    body.append(_table(
        ["STT", "Tên bảng vật lý", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc UNIQUE / CHECK", "Mô tả vai trò"],
        [
            ["1", "roles", "id (SERIAL)", "UNIQUE(name)", "Lưu vai trò hệ thống (user, admin)"],
            ["2", "users", "id (SERIAL)", "FK(role_id -> roles.id), UNIQUE(email), UNIQUE(username)", "Lưu tài khoản, mật khẩu Bcrypt và thời điểm sửa điểm"],
            ["3", "movies", "id (SERIAL)", "UNIQUE(movielens_id)", "Lưu 9.742 bộ phim, năm phát hành, poster và bộ đếm điểm"],
            ["4", "genres", "id (SERIAL)", "UNIQUE(name)", "Lưu 20 thể loại phim chuẩn"],
            ["5", "movie_genres", "(movie_id, genre_id)", "FK(movie_id -> movies.id), FK(genre_id -> genres.id)", "Bảng trung gian liên kết N-N giữa phim và thể loại"],
            ["6", "movie_links", "movie_id (INT)", "FK(movie_id -> movies.id)", "Lưu mã định danh quốc tế imdb_id (ttXXXXXXX) và tmdb_id"],
            ["7", "ratings", "id (SERIAL)", "FK(user_id), FK(movie_id), UNIQUE(user_id, movie_id), CHECK(0.5..5.0)", "Lưu điểm chấm (bước 0.5) và bình luận văn bản (comment) trên web"],
            ["8", "watchlist_items", "id (SERIAL)", "FK(user_id), FK(movie_id), UNIQUE(user_id, movie_id)", "Lưu danh sách phim muốn xem và ghi chú cá nhân"],
            ["9", "dataset_versions", "id (SERIAL)", "UNIQUE(file_sha256)", "Quản lý phiên bản bộ dữ liệu MovieLens và mã kiểm tra SHA-256"],
            ["10", "dataset_ratings", "id (SERIAL)", "FK(dataset_version_id), FK(movie_id)", "Lưu 100.836 lượt đánh giá gốc từ MovieLens (source_user_id)"],
            ["11", "import_jobs", "id (SERIAL)", "FK(dataset_version_id), FK(created_by -> users.id)", "Nhật ký các lần nạp dữ liệu CSV của Quản trị viên"],
            ["12", "model_versions", "id (SERIAL)", "UNIQUE(version)", "Quản lý các phiên bản gói mô hình AI (ready / active / archived)"],
            ["13", "training_runs", "id (SERIAL)", "FK(model_version_id), FK(triggered_by -> users.id)", "Nhật ký các tiến trình huấn luyện nền (BackgroundTasks)"],
            ["14", "evaluation_results & recommendation_events", "id (SERIAL)", "FK(user_id -> users.id)", "Lưu kết quả thực nghiệm RMSE/MAE/P@10/R@10 và nhật ký phục vụ gợi ý"],
        ],
    ))

    register_img(EDA_FIG_DIR / "erd_database_diagram.png", "Hình 4.5: Sơ đồ Lược đồ Cơ sở dữ liệu 14 bảng (Database Diagram / PDM).")

    body.append(_h3("4.3.4. Trích đoạn Script SQL khởi tạo bảng và ràng buộc"))
    body.append(_p("Trích đoạn câu lệnh DDL chuẩn PostgreSQL khởi tạo bảng movies và bảng ratings kèm ràng buộc khóa ngoại, ràng buộc duy nhất và kiểm tra miền giá trị điểm:"))
    body.append(_p(
        "CREATE TABLE movies (id SERIAL PRIMARY KEY, movielens_id INT UNIQUE, title VARCHAR(300) NOT NULL, "
        "year INT, overview TEXT, poster_url VARCHAR(500), is_active BOOLEAN DEFAULT TRUE, "
        "rating_count INT DEFAULT 0, rating_sum FLOAT DEFAULT 0.0);\n"
        "CREATE TABLE ratings (id SERIAL PRIMARY KEY, user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE, "
        "movie_id INT NOT NULL REFERENCES movies(id) ON DELETE CASCADE, score FLOAT NOT NULL CHECK (score >= 0.5 AND score <= 5.0), "
        "comment VARCHAR(1500), updated_at TIMESTAMP, CONSTRAINT uq_user_movie_rating UNIQUE (user_id, movie_id));",
        size_half_pt=22, align="left", color="1E293B", space_after=160
    ))

    # =========================================================================
    # CHƯƠNG 5: KẾT QUẢ ĐỀ TÀI (THỰC NGHIỆM AI, DEMO WEB & KIỂM THỬ)
    # =========================================================================
    body.append(_h1("CHƯƠNG 5: KẾT QUẢ ĐỀ TÀI"))
    body.append(_h2("5.1. Kết quả xử lý dữ liệu và Thực nghiệm mô hình AI"))
    body.append(_p("Quá trình xử lý bộ dữ liệu MovieLens latest-small đã làm sạch và chuẩn hóa 100.836 bản ghi đánh giá của 610 người dùng trên 9.742 bộ phim (độ thưa ma trận đạt 98.30%). Ba biểu đồ dưới đây trực quan hóa đặc trưng phân phối của dữ liệu sau xử lý:"))
    register_img(EDA_FIG_DIR / "rating_distribution.png", "Hình 5.1: Phân bố điểm đánh giá từ 0.5 đến 5.0 sao trong bộ dữ liệu MovieLens.")
    register_img(EDA_FIG_DIR / "long_tail.png", "Hình 5.2: Phân phối đuôi dài (Long-tail) của số lượt đánh giá theo từng bộ phim.")
    register_img(EDA_FIG_DIR / "genre_ratings.png", "Hình 5.3: Thống kê số lượng đánh giá và điểm trung bình theo 20 thể loại phim.")

    body.append(_h3("5.1.1. Bảng đối sánh kết quả thực nghiệm trên tập kiểm tra (Test Set)"))
    body.append(_p("Cả 3 phương pháp Popularity, Item-based KNN và SVD được huấn luyện trên cùng tập Train (70.580 mẫu), tinh chỉnh siêu tham số trên tập Validation (15.145 mẫu) và đánh giá độc lập một lần duy nhất trên tập Test (15.111 mẫu):"))
    body.append(_table(
        ["Phương pháp / Mô hình", "Tham số chọn từ tập Val", "RMSE (↓)", "MAE (↓)", "Precision@10 (↑)", "Recall@10 (↑)", "Coverage (↑)"],
        [
            ["Popularity (Baseline)", "min_votes m = 50", "0.9613", "0.7460", "0.0589", "0.0537", "0.45%"],
            ["Item-based KNN (Adjusted Cosine)", "k = 40, shrinkage = 15", "0.8926", "0.6772", "0.0369", "0.0258", "13.71%"],
            ["SVD (Phân rã ma trận - Tốt nhất)", "n_factors = 50, reg = 0.05", "0.8884", "0.6762", "0.0680", "0.0566", "7.36%"],
        ],
    ))

    exp_fig_dir = find_latest_exp_fig_dir()
    if exp_fig_dir:
        register_img(exp_fig_dir / "rating_metrics.png", "Hình 5.4: So sánh sai số dự đoán điểm RMSE và MAE trên tập Test giữa 3 phương pháp.")
        register_img(exp_fig_dir / "ranking_metrics.png", "Hình 5.5: So sánh chất lượng danh sách gợi ý Top-10 (Precision@10 và Recall@10) trên tập Test.")
        register_img(exp_fig_dir / "validation_grid.png", "Hình 5.6: Biểu đồ kết quả tìm kiếm lưới siêu tham số (Grid Search) trên tập Validation.")

    body.append(_h3("5.1.2. Giải thích ý nghĩa và các hiện tượng trong kết quả thực nghiệm"))
    body.append(_bullet("Hiện tượng 1 — Vì sao SVD đạt cả RMSE thấp nhất (0.8884) lẫn Precision@10 cao nhất (0.0680)? Do ma trận đánh giá có độ thưa lên tới 98.30%, hai bộ phim cùng thuộc một gu thưởng thức có thể có rất ít người dùng chấm chung. Bằng cách chiếu người dùng và phim vào không gian nhân tố tiềm ẩn 50 chiều (p_u và q_i), SVD nắm bắt được mối liên hệ ngữ nghĩa bậc cao ngay cả khi hai phim ít giao nhau trực tiếp."))
    body.append(_bullet("Hiện tượng 2 — Vì sao Item-based KNN cải thiện mạnh RMSE (từ 0.9613 xuống 0.8926) và đạt độ phủ Coverage cao nhất (13.71%), nhưng Precision@10 thấp hơn SVD? Khi dự đoán điểm cho một cặp (u, i) đã biết trong tập Test, phép chuẩn hóa trung bình mu_u của Adjusted Cosine khử rất tốt thiên lệch người dùng khó tính/dễ tính. Tuy nhiên, khi xếp hạng trên toàn bộ hơn 9.700 bộ phim ứng viên để lấy Top-10, những bộ phim ngách (niche movies) ở phần đuôi dài (Long-tail) có ít láng giềng giao với hồ sơ người dùng dễ nhận điểm dự đoán cao cục bộ. Điều này giúp Item-KNN mở rộng độ phủ danh mục lên 13.71% (gấp 30 lần Popularity), đồng thời lý giải vì sao hệ thống kết hợp cả SVD (xếp hạng chính xác) và Item-KNN (phản hồi tức thời cho người mới + giải thích lý do gợi ý)."))
    body.append(_bullet("Hiện tượng 3 — Vì sao Popularity có Coverage chỉ 0.45%? Do Popularity không cá nhân hóa nên mọi người dùng đều nhận cùng một tập các bộ phim bom tấn đứng đầu bảng (chỉ khác nhau ở các phim đã xem bị loại trừ)."))

    body.append(_h2("5.2. Kết quả xây dựng các chức năng của website"))
    body.append(_p("Các màn hình và chức năng của website được xây dựng phục vụ ba nhóm tác nhân gồm khách truy cập, người dùng đã đăng nhập và quản trị viên:"))
    body.append(_table(
        ["STT", "Nhóm chức năng", "Tên màn hình / chức năng", "Đường dẫn UI & REST API", "Mô tả hoạt động"],
        [
            ["1", "Xác thực tài khoản", "Đăng ký & Đăng nhập tài khoản", "/login, /register  |  POST /api/auth/*", "Xác thực bằng token JWT, băm mật khẩu Bcrypt, kiểm tra dữ liệu đầu vào"],
            ["2", "Tài khoản cá nhân", "Hồ sơ cá nhân, Đổi mật khẩu & Sao lưu dữ liệu", "/profile  |  GET,PUT /api/auth/me", "Thống kê đánh giá cá nhân, đổi mật khẩu, xuất CSV và sao lưu/khôi phục tệp JSON"],
            ["3", "Tra cứu & Khám phá", "Trang chủ, Lọc theo tâm trạng & Chọn phim ngẫu nhiên", "/  |  GET /api/movies, /api/genres", "Hiển thị phim nổi bật, lọc nhanh theo tâm trạng, chọn phim ngẫu nhiên và lịch sử vừa xem"],
            ["4", "Tra cứu & Khám phá", "Tìm kiếm và lọc phim theo nhiều tiêu chí", "/movies  |  GET /api/movies", "Tìm theo tên phim, lọc theo thể loại, khoảng năm phát hành, số lượt chấm tối thiểu và sắp xếp"],
            ["5", "Tra cứu & Xếp hạng", "Bảng xếp hạng theo trọng số Bayes", "/leaderboard  |  GET /api/leaderboard", "Xếp hạng theo công thức trọng số Bayes với ngưỡng m tùy chọn, lọc phim điểm cao ít người biết"],
            ["6", "Chi tiết & Xem phim", "Chi tiết phim, Phòng chiếu & Bình luận cộng đồng", "/movies/:id  |  GET /api/movies/{id}", "Xem thông tin phim, trailer/phòng chiếu, biểu đồ phân bố điểm, bình luận (hỗ trợ ẩn Spoiler) và phim tương tự"],
            ["7", "Đánh giá cá nhân", "Quản lý lịch sử chấm điểm và nhận xét", "/my-ratings  |  GET,PUT,DELETE /api/ratings/*", "Lọc theo mức sao, chấm hoặc sửa điểm (0.5–5.0 sao), cập nhật nhận xét hoặc xóa đánh giá"],
            ["8", "Danh sách muốn xem", "Quản lý danh sách phim muốn xem (Watchlist)", "/watchlist  |  GET,POST,DELETE /api/watchlist/*", "Lưu phim muốn xem, thêm ghi chú cá nhân và chấm điểm nhanh sau khi xem"],
            ["9", "Quản trị danh mục", "Quản trị thông tin phim (CRUD & ẩn phim)", "/admin/movies  |  /api/admin/movies/*", "Thêm mới, cập nhật thông tin phim, gán thể loại và ẩn phim khi đã có dữ liệu đánh giá"],
            ["10", "Quản trị danh mục", "Quản trị thể loại phim (CRUD)", "/admin/genres  |  /api/admin/genres/*", "Thêm, sửa tên và xóa thể loại phim kèm kiểm tra trùng tên"],
            ["11", "Quản trị tài khoản (Chính – Phụ)", "Quản trị người dùng và tra cứu lịch sử chi tiết", "/admin/users  |  /api/admin/users/*", "Danh sách tài khoản (bảng chính) kết nối trực tiếp lịch sử chấm điểm và danh sách muốn xem (bảng phụ)"],
            ["12", "Quản trị mô hình (Chính – Phụ)", "Quản lý phiên bản mô hình và kết quả thực nghiệm", "/admin/models, /admin/experiments", "Danh sách phiên bản mô hình (bảng chính) kèm thông số huấn luyện, chỉ số RMSE, MAE, P@10, R@10 và biểu đồ (bảng phụ)"],
            ["13", "Quy trình gợi ý", "Nhận gợi ý phim cá nhân hóa & So sánh ba phương pháp", "/recommendations  |  GET /api/recommendations", "Điều phối gợi ý cho người dùng mới và người dùng đã có lịch sử; đối chiếu kết quả KNN theo phim, SVD và độ phổ biến"],
            ["14", "Quy trình đối chiếu", "Đối chiếu hai bộ phim và tìm phim giao thoa", "/movies/:id  |  /api/movies/{id}/compare/{other}", "Tính độ tương đồng giữa hai phim, số người cùng chấm và gợi ý các phim liên quan chung"],
            ["15", "Quy trình dữ liệu & AI", "Nhập dữ liệu MovieLens và huấn luyện mô hình", "/admin/data, /admin/models  |  /api/admin/train", "Kiểm tra mã băm SHA-256, nạp dữ liệu, chạy huấn luyện nền, kiểm tra đầu ra và phát hành hoặc khôi phục mô hình"],
            ["16", "Báo cáo & Thống kê", "Bảng điều khiển thống kê, nhật ký gợi ý & xuất CSV", "/admin  |  /api/admin/stats, /report/movies.csv", "Thống kê số lượng phim, đánh giá, nhật ký phục vụ gợi ý, kiểm duyệt bình luận và xuất tệp báo cáo CSV"],
        ],
    ))

    body.append(_h2("5.3. Kết quả Kiểm thử hệ thống (Phân vùng tương đương, Giá trị biên & 18 Pytest)"))
    body.append(_h3("5.3.1. Kiểm thử Phân vùng tương đương và Phân tích giá trị biên"))
    body.append(_table(
        ["Trường dữ liệu", "Phân vùng hợp lệ", "Phân vùng không hợp lệ", "Các giá trị biên kiểm thử", "Kết quả thực tế"],
        [
            ["Điểm đánh giá (score)", "s thuộc [0.5, 5.0] và 2*s là số nguyên", "s < 0.5, s > 5.0, hoặc bước lẻ (ví dụ 3.3)", "0.0 (biên dưới - lỗi 422), 0.5 (biên dưới hợp lệ - 200), 5.0 (biên trên hợp lệ - 200), 5.5 (biên trên - lỗi 422), 3.7 (bước sai - lỗi 422)", "ĐẠT 100%"],
            ["Số lượng gợi ý (n)", "Số nguyên n thuộc [1, 50]", "n <= 0 hoặc n > 50", "n = 0 (422), n = 1 (200 OK), n = 10 (mặc định - 200 OK), n = 50 (200 OK), n = 51 (422)", "ĐẠT 100%"],
            ["Ngưỡng Bayes (m)", "Số thực m thuộc [5.0, 500.0]", "m < 5.0 hoặc m > 500.0", "m = 4.9 (422), m = 5.0 (200 OK), m = 50.0 (200 OK), m = 500.0 (200 OK), m = 501.0 (422)", "ĐẠT 100%"],
            ["Mật khẩu đăng ký", "Độ dài >= 6 ký tự", "Độ dài < 6 ký tự", "5 ký tự (422 Unprocessable Entity), 6 ký tự (201 Created)", "ĐẠT 100%"],
        ],
    ))

    body.append(_h3("5.3.2. Kết quả 18 kịch bản kiểm thử tích hợp tự động (18/18 Pytest Passed)"))
    body.append(_table(
        ["Nhóm kiểm thử", "Kịch bản kiểm thử tự động trong backend/tests/test_api.py", "Kết quả"],
        [
            ["Kiểm thử dữ liệu & chia tập", "Kiểm tra làm sạch dữ liệu, loại bỏ trùng lặp và Per-user Temporal Split (overlap = 0)", "PASSED"],
            ["Kiểm thử thuật toán AI", "Kiểm tra Popularity, Item-KNN (Adjusted Cosine + explain), SVD và độ đo RMSE/MAE/P@10/R@10", "PASSED"],
            ["Kiểm thử Xác thực & Phân quyền", "Đăng ký, đăng nhập JWT, chặn truy cập trái phép vào các API /api/admin/* (401/403)", "PASSED"],
            ["Kiểm thử Cá nhân hóa & Cold-start", "Kiểm chứng 2 người dùng khác gu nhận gợi ý khác nhau, loại trừ phim đã xem, tự động chuyển nhánh", "PASSED"],
            ["Kiểm thử Bình luận Cộng đồng", "Lưu đồng thời điểm đánh giá + bình luận văn bản và truy xuất danh sách review theo phim", "PASSED"],
            ["Kiểm thử Bảng xếp hạng Bayes & Đối chiếu 2 phim", "Kiểm tra API /api/leaderboard tùy biến tham số m và API /api/movies/{id}/compare/{other_id}", "PASSED"],
            ["Kiểm thử Nhật ký Telemetry AI & Kiểm duyệt", "Kiểm tra ghi nhận lịch sử phục vụ gợi ý /api/admin/recommendation-logs và gỡ bình luận vi phạm", "PASSED"],
            ["Kiểm thử Quản trị & Huấn luyện lại", "Kích hoạt huấn luyện mô hình mới từ Admin và khôi phục (Rollback) phiên bản mô hình cũ", "PASSED"],
        ],
    ))

    # =========================================================================
    # CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
    # =========================================================================
    body.append(_h1("CHƯƠNG 6: KẾT LUẬN"))
    body.append(_h2("6.1. Đánh giá mức độ đạt mục tiêu nghiên cứu"))
    body.append(_bullet("Đã xây dựng cơ sở dữ liệu PostgreSQL gồm 14 bảng chuẩn hóa 3NF thông qua SQLAlchemy 2.0 và Alembic Migration, tách biệt định danh người dùng trong dữ liệu MovieLens với tài khoản đăng ký trên website."))
    body.append(_bullet("Đã thực hiện quy trình thực nghiệm có thể lặp lại trên bộ dữ liệu MovieLens (100.836 lượt đánh giá), so sánh KNN theo phim, SVD và phương pháp theo độ phổ biến bằng cả hai nhóm chỉ số dự đoán điểm (RMSE, MAE) và xếp hạng (Precision@10, Recall@10, Coverage)."))
    body.append(_bullet("Đã tích hợp bộ gợi ý vào website ReactJS + FastAPI, xử lý trường hợp người dùng mới chưa có đủ đánh giá và cập nhật gợi ý tức thời từ hồ sơ chấm điểm của người dùng."))
    body.append(_bullet("Đã kiểm thử các chức năng theo phân vùng tương đương, phân tích giá trị biên và 18 kịch bản kiểm thử tích hợp tự động."))

    body.append(_h2("6.2. Hạn chế của đề tài"))
    body.append(_bullet("Các mô hình Lọc cộng tác thuần túy phụ thuộc vào ma trận tương tác người dùng – bộ phim; đối với một bộ phim hoàn toàn mới vừa được Quản trị viên thêm vào và chưa có bất kỳ lượt chấm điểm nào (New-Item Cold-start), mô hình chưa thể tính được độ tương đồng đánh giá."))

    body.append(_h2("6.3. Hướng phát triển mở rộng"))
    body.append(_bullet("Kết hợp Lọc dựa trên nội dung (Content-based Filtering) sử dụng vector đặc trưng thể loại, đạo diễn, diễn viên và tóm tắt phim (TF-IDF / Sentence Embeddings) với Lọc cộng tác để giải quyết triệt để bài toán phim mới chưa có lượt chấm."))
    body.append(_bullet("Bổ sung thuật toán cập nhật vector nhân tố ẩn trực tuyến (Online Incremental SVD / Fold-in) để cập nhật biểu diễn của mô hình SVD ngay sau mỗi lượt đánh giá mới."))

    # =========================================================================
    # TÀI LIỆU THAM KHẢO (12 TÀI LIỆU >= 10)
    # =========================================================================
    body.append(_h1("TÀI LIỆU THAM KHẢO"))
    body.append(_bullet("[1] Sarwar, B., Karypis, G., Konstan, J., & Riedl, J. (2001). Item-based collaborative filtering recommendation algorithms. Proceedings of the 10th International Conference on World Wide Web (WWW '01), 285–295."))
    body.append(_bullet("[2] Koren, Y., Bell, R., & Volinsky, C. (2009). Matrix factorization techniques for recommender systems. IEEE Computer, 42(8), 30–37."))
    body.append(_bullet("[3] Harper, F. M., & Konstan, J. A. (2015). The MovieLens datasets: History and context. ACM Transactions on Interactive Intelligent Systems (TiiS), 5(4), 1–19."))
    body.append(_bullet("[4] Ricci, F., Rokach, L., & Shapira, B. (2015). Recommender Systems Handbook (2nd ed.). Springer."))
    body.append(_bullet("[5] Aggarwal, C. C. (2016). Recommender Systems: The Textbook. Springer International Publishing."))
    body.append(_bullet("[6] Hug, N. (2020). Surprise: A Python library for recommender systems. Journal of Open Source Software, 5(52), 2174."))
    body.append(_bullet("[7] Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research (JMLR), 12, 2825–2830."))
    body.append(_bullet("[8] Sommerville, I. (2016). Software Engineering (10th ed.). Pearson Education."))
    body.append(_bullet("[9] Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). Database System Concepts (7th ed.). McGraw-Hill."))
    body.append(_bullet("[10] FastAPI Official Documentation — Security, OAuth2 with Password and JWT Bearer Tokens (https://fastapi.tiangolo.com)."))
    body.append(_bullet("[11] ReactJS Official Documentation — React 18 User Interface Library (https://react.dev)."))
    body.append(_bullet("[12] PostgreSQL & SQLAlchemy 2.0 Official Documentation (https://www.postgresql.org/docs/ & https://docs.sqlalchemy.org/)."))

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

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("word/_rels/document.xml.rels", doc_rels_xml)
        for _, media_name, img_path in media_files:
            zf.write(img_path, f"word/{media_name}")

    return OUT_DOCX


if __name__ == "__main__":
    out = build_report()
    print(f"[OK] Đã xuất Báo cáo Word chuẩn 6 Chương ĐH Nam Cần Thơ (kèm 11 sơ đồ & biểu đồ) tại: {out}")
