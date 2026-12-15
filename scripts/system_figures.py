"""Vẽ sơ đồ của Chương 4 ở đúng tỉ lệ khung hình trong bản Word."""
from io import BytesIO
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch

from report_data import FULL, ROOT


def diagram(number, height):
    fig = Figure(figsize=(10, height), dpi=160)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 100), ylim=(100, 0))
    ax.axis("off")
    edge = "#45596a"

    def panel(x, y, w, h, header, body, tint="#eff4fa", size=12.5):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=1.4",
                                    facecolor=tint, edgecolor=edge, lw=1.25))
        ax.text(x+w/2, y+h*0.25, header, ha="center", va="center", color="#162939",
                fontsize=size, fontweight="bold")
        ax.text(x+w/2, y+h*0.64, body, ha="center", va="center", color="#172734",
                fontsize=size-0.5, linespacing=1.42)

    def arrow(a, b, both=False):
        ax.annotate("", xy=b, xytext=a,
                    arrowprops=dict(arrowstyle="<->" if both else "->", lw=1.8, color=edge))

    if number == 4:
        for i, (role, group, detail) in enumerate([
            ("Khách", "Tra cứu", "UC01 Tìm phim     UC02 Xem chi tiết và xếp hạng\nUC03 Đăng ký, đăng nhập"),
            ("Người dùng", "Cá nhân hóa", "UC04 Chấm điểm và bình luận     UC05 Lưu phim\nUC06 Nhận gợi ý     UC07 Quản lý hồ sơ"),
            ("Quản trị viên", "Vận hành", "UC08 Quản lý danh mục     UC09 Nhập dữ liệu\nUC10 Huấn luyện và phát hành     UC11 Thống kê"),
        ]):
            y = 2 + i*33
            panel(1, y, 24, 29, role, group, "#fff4db")
            panel(32, y, 67, 29, "MovieRec", detail)
            arrow((25, y+14.5), (32, y+14.5))
    if number == 5:
        panel(1, 33, 26, 34, "Yêu cầu gợi ý", "Chế độ tự động", "#fff4db")
        for i, (label, rule) in enumerate([
            ("Phổ biến", "Chưa có mô hình hoặc chưa chấm điểm"),
            ("Item-KNN", "Hồ sơ mới hoặc điểm vừa thay đổi"),
            ("Biased SVD", "Đã học hồ sơ và điểm chưa thay đổi"),
        ]):
            y = 2+i*33
            panel(36, y, 63, 29, label, rule)
            arrow((27, 50), (36, y+14.5))
    if number == 6:
        for i, (title, text) in enumerate([
            ("Giao diện", "React và Vite\nTra cứu và chấm điểm\nXem gợi ý\nQuản trị mô hình"),
            ("Xử lý", "FastAPI\nĐiều phối gợi ý\nItem-KNN, SVD\nXếp hạng phổ biến"),
            ("Lưu trữ", "PostgreSQL\n15 bảng dữ liệu\nKho phiên bản mô hình\nKết quả thực nghiệm"),
        ]):
            x = 1+35*i
            panel(x, 10, 28, 80, title, text, "#fff4db" if i==1 else "#eff4fa")
            if i:
                arrow((x-7, 50), (x, 50), True)
    if number == 7:
        for x, label, body in [
            (1, "PopularityRecommender", "m, global_mean\nfit(df)\nrecommend()"),
            (34, "ItemKNNRecommender", "k, shrink, S\nfit(df)\nrecommend_profile()"),
            (67, "SVDRecommender", "n_factors, reg_all\nfit(df) với SciPy svds\nrecommend()"),
        ]:
            panel(x, 2, 32, 49, label, body, size=11.7)
            arrow((50+(x-34)*0.55, 68), (x+16, 51))
        panel(13, 68, 74, 30, "ModelRegistry và dịch vụ gợi ý",
              "get(db) nạp phiên bản đang hoạt động, recommend() chọn mô hình.", "#fff4db", 11.4)
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=160)
    return buf.getvalue()


def update_figures():
    """Chỉ thay bốn ảnh hệ thống. Không sửa trường TOC hay phân trang."""
    files = ("use_case_diagram", "cold_start_flow", "architecture_diagram", "class_sequence_diagram")
    with ZipFile(FULL) as source:
        parts = [(part, source.read(part)) for part in source.infolist()]
    doc = Document(FULL)
    paragraphs = doc.paragraphs
    targets = {}
    for p, caption in zip(paragraphs, paragraphs[1:]):
        links = p._p.xpath(".//a:blip")
        if not links or not caption.text.startswith("Hình 4."):
            continue
        part = doc.part.related_parts[links[0].get(qn("r:embed"))]
        targets[caption.text.split()[1]] = str(part.partname).lstrip("/")
    replacements = {targets[f"4.{n}"]: diagram(n + 3, height)
                    for n, height in enumerate((4.8, 4.4, 4.5, 4.6), 1)}
    if len(replacements) != 4 or not all(name.endswith(".png") for name in replacements):
        raise ValueError("Kiểm tra lại bốn hình đầu của Chương 4.")
    staged = FULL.with_suffix(".docx.tmp")
    with ZipFile(staged, "w") as output:
        for part, data in parts:
            output.writestr(part, replacements.get(part.filename, data))
    staged.replace(FULL)
    for name, png in zip(files, replacements.values()):
        (ROOT / f"data/processed/figures/{name}.png").write_bytes(png)


if __name__ == "__main__":
    update_figures()
