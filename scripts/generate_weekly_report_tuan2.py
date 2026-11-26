"""Sinh file Word Báo cáo Tiến độ Tuần 2 (Giai đoạn 1 & 2: Chương 1, Chương 2, Chương 3 + EDA & Baseline)
tương ứng với 6 mục G1.1 -> G2.3 đã tick Hoàn thành trên sheet 08_235019_Duy."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "docs" / "DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx"
EDA_FIG_DIR = ROOT / "data" / "processed" / "figures"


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
    return _p(text, bold=True, size_half_pt=30, align="left", color="1E3A8A", space_after=160)


def _h2(text: str) -> str:
    return _p(text, bold=True, size_half_pt=28, align="left", color="0F172A", space_after=130)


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


def build_weekly_report() -> Path:
    body: list[str] = []
    media_files: list[tuple[str, str, Path]] = []

    def register_img(path: Path | None, caption: str) -> None:
        if path and path.exists():
            idx = len(media_files) + 1
            rel_id = f"rIdImg{idx}"
            media_name = f"media/fig_{idx}.png"
            media_files.append((rel_id, media_name, path))
            body.append(_img(rel_id, idx, caption))

    # Tiêu đề báo cáo tiến độ
    body.append(_p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, size_half_pt=26, align="center", space_after=40))
    body.append(_p("TRƯỜNG ĐẠI HỌC NAM CẦN THƠ — KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size_half_pt=26, align="center", space_after=180))
    body.append(_p("BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 (GIAI ĐOẠN 1 & GIAI ĐOẠN 2)", bold=True, size_half_pt=32, align="center", color="1E3A8A", space_after=120))
    body.append(_p("NỘI DUNG: CHƯƠNG 1, CHƯƠNG 2, CHƯƠNG 3 & KẾT QUẢ TIỀN XỬ LÝ DỮ LIỆU MOVIELENS", bold=True, size_half_pt=26, align="center", color="0F172A", space_after=180))

    body.append(_p("Tên đề tài: Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng.", bold=True, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Giảng viên hướng dẫn: Thầy Võ Văn Phúc", bold=True, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Sinh viên thực hiện: Phan Quốc Duy  —  MSSV: 235019  —  Lớp: DH23TIN05", bold=False, size_half_pt=26, align="left", space_after=80))
    body.append(_p("Kho mã nguồn GitHub: https://github.com/Phanquocduy-23/movierec-ai-recommender", bold=False, size_half_pt=26, align="left", color="1D4ED8", space_after=180))

    # Bảng tổng hợp các đầu việc đã hoàn thành trên Sheet 08_235019_Duy
    body.append(_h1("PHẦN MỞ ĐẦU: TỔNG HỢP TIẾN ĐỘ ĐÃ CẬP NHẬT TRÊN SỔ THEO DÕI (08_235019_Duy)"))
    body.append(_table(
        ["Mã CV", "Giai đoạn", "Nội dung công việc chi tiết", "Sản phẩm đầu ra đạt được", "Trạng thái"],
        [
            ["G1.1", "GĐ 1: Khởi động & Tổng quan", "Xác định bài toán, biến mục tiêu, chỉ số đánh giá và lập đề cương", "Đã nộp Đề cương Mẫu C1 & hoàn thiện Chương 1", "Hoàn thành (100%)"],
            ["G1.2", "GĐ 1: Khởi động & Tổng quan", "Nghiên cứu lý thuyết thuật toán (Popularity, Item-based KNN, SVD)", "Hoàn thành tài liệu tổng quan lý thuyết Chương 2", "Hoàn thành (100%)"],
            ["G1.3", "GĐ 1: Khởi động & Tổng quan", "Khảo sát nguồn dữ liệu, dựng môi trường Python/Jupyter và kho Git", "Môi trường chạy + Repo GitHub movierec-ai-recommender", "Hoàn thành (100%)"],
            ["G2.1", "GĐ 2: Dữ liệu & Tiền xử lý", "Thu thập dữ liệu MovieLens và phân tích khám phá dữ liệu (EDA)", "Notebook 01_EDA_and_Preprocessing_MovieLens.ipynb + 3 biểu đồ EDA", "Hoàn thành (100%)"],
            ["G2.2", "GĐ 2: Dữ liệu & Tiền xử lý", "Làm sạch dữ liệu, xử lý trùng lặp, chia tập theo thời gian 70/15/15", "Module recsys/data.py + Tập dữ liệu sạch train/val/test.csv", "Hoàn thành (100%)"],
            ["G2.3", "GĐ 2: Dữ liệu & Tiền xử lý", "Chuẩn hóa đặc trưng người dùng/phim & xây dựng mô hình Baseline", "Mô hình PopularityRecommender (Weighted Rating) trong recsys/algorithms.py", "Hoàn thành (100%)"],
        ],
    ))

    # =========================================================================
    # CHƯƠNG 1: GIỚI THIỆU
    # =========================================================================
    body.append(_h1("CHƯƠNG 1: GIỚI THIỆU"))
    body.append(_h2("1.1. Lý do chọn đề tài và nhu cầu thực tiễn"))
    body.append(_p("Khi muốn tìm một bộ phim để xem, người dùng có thể tìm theo tên, lọc theo thể loại hoặc tham khảo danh sách phim phổ biến. Tìm kiếm theo tên phù hợp khi người dùng đã biết phim cần tìm. Lọc theo thể loại giúp thu hẹp danh mục. Danh sách phổ biến giúp người dùng khám phá phim được nhiều người quan tâm, nhưng cùng một danh sách có thể phù hợp với người này và ít phù hợp với người khác."))
    body.append(_p("Website đề xuất cho phép người dùng chấm điểm các phim đã xem trên thang 0.5 – 5.0 sao. Hệ thống sử dụng các điểm đánh giá đó để xếp hạng những phim người dùng chưa chấm. Đối với người dùng mới chưa có lịch sử chấm điểm, website hiển thị danh sách phim phổ biến theo trọng số Bayes để họ bắt đầu khám phá danh mục."))

    body.append(_h2("1.2. Mục tiêu nghiên cứu"))
    body.append(_h3("1.2.1. Mục tiêu tổng quát"))
    body.append(_p("Xây dựng website gợi ý phim cá nhân hóa dựa trên đánh giá người dùng."))
    body.append(_h3("1.2.2. Mục tiêu cụ thể"))
    body.append(_bullet("Xây dựng cơ sở dữ liệu PostgreSQL lưu danh mục phim, thể loại, tài khoản, điểm đánh giá và danh sách muốn xem."))
    body.append(_bullet("Xây dựng chức năng tìm kiếm, lọc theo thể loại, xem chi tiết phim và xem danh sách phim phổ biến."))
    body.append(_bullet("Cho phép người dùng đăng ký, đăng nhập, chấm hoặc sửa điểm đánh giá, lưu phim muốn xem và nhận gợi ý."))
    body.append(_bullet("Xây dựng chức năng quản trị phim, thể loại và tài khoản; kiểm tra quyền truy cập theo vai trò người dùng và quản trị viên."))
    body.append(_bullet("Thực nghiệm KNN theo phim và SVD trên dữ liệu MovieLens; đánh giá dự đoán điểm bằng RMSE và MAE."))
    body.append(_bullet("So sánh danh sách gợi ý của hai mô hình với phương pháp theo độ phổ biến bằng Precision@10 và Recall@10."))
    body.append(_bullet("Tích hợp bộ gợi ý vào website và kiểm thử luồng chấm điểm, nhận gợi ý và xử lý người dùng mới."))

    body.append(_h2("1.3. Đối tượng và phạm vi nghiên cứu"))
    body.append(_bullet("Đối tượng nghiên cứu: Các phương pháp gợi ý phim dựa trên đánh giá người dùng gồm lọc cộng tác theo phim bằng KNN, phân rã ma trận SVD và phương pháp theo độ phổ biến; dữ liệu phim và dữ liệu đánh giá trong bộ MovieLens; quy trình xây dựng website và tích hợp bộ gợi ý."))
    body.append(_bullet("Phạm vi dữ liệu: Sử dụng bộ dữ liệu MovieLens latest-small do GroupLens Research cung cấp gồm 100.836 lượt đánh giá của 610 người dùng cho danh mục 9.742 bộ phim."))
    body.append(_bullet("Phạm vi kỹ thuật và ứng dụng: Website phục vụ ba nhóm đối tượng gồm khách truy cập, người dùng đã đăng nhập và quản trị viên. Tài khoản đăng ký trên website được quản lý riêng với định danh người dùng trong dữ liệu MovieLens."))

    body.append(_h2("1.4. Ý nghĩa khoa học và thực tiễn"))
    body.append(_p("Về mặt khoa học, đề tài xây dựng quy trình thực nghiệm có thể lặp lại để so sánh KNN theo phim, SVD và phương pháp gợi ý theo độ phổ biến trên dữ liệu MovieLens. Sai số dự đoán điểm (RMSE, MAE) được xem xét riêng với chất lượng danh sách gợi ý (Precision@10, Recall@10), giúp đánh giá khách quan từng khía cạnh của mô hình. Về mặt thực tiễn, đề tài minh họa cách đưa mô hình gợi ý vào ứng dụng web và xử lý trường hợp người dùng mới chưa có đủ đánh giá."))

    # =========================================================================
    # CHƯƠNG 2: CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU
    # =========================================================================
    body.append(_h1("CHƯƠNG 2: CƠ SỞ LÝ LUẬN VÀ PHƯƠNG PHÁP NGHIÊN CỨU"))
    body.append(_h2("2.1. Tổng quan tài liệu và các công trình nghiên cứu liên quan"))
    body.append(_bullet("Sarwar và cộng sự (2001) nghiên cứu phương pháp lọc cộng tác dựa trên mục (Item-based Collaborative Filtering). Phương pháp này xác định mức độ tương đồng giữa các bộ phim dựa trên đánh giá của người dùng đã trừ trung bình cá nhân (Adjusted Cosine), sau đó dùng các phim liên quan mà người dùng đã chấm để ước lượng mức độ phù hợp của phim mới."))
    body.append(_bullet("Koren, Bell và Volinsky (2009) trình bày phương pháp phân rã ma trận (Matrix Factorization) cho hệ thống gợi ý. Phương pháp biểu diễn người dùng và bộ phim bằng các vector đặc trưng tiềm ẩn học từ dữ liệu đánh giá thông qua mô hình SVD trong thư viện Scikit-surprise."))
    body.append(_bullet("Harper và Konstan (2015) giới thiệu lịch sử, bối cảnh và cấu trúc chuẩn của bộ dữ liệu MovieLens do GroupLens cung cấp, trong đó danh mục phim và dữ liệu đánh giá được liên kết qua mã phim (movieId)."))

    body.append(_h2("2.2. Phương pháp gợi ý theo độ phổ biến (Popularity Weighted Rating)"))
    body.append(_p("Phương pháp theo độ phổ biến tính điểm xếp hạng cho mỗi bộ phim i theo công thức trọng số Bayes (tương tự bảng xếp hạng IMDb): WR_i = (v_i / (v_i + m)) * R_i + (m / (v_i + m)) * C. Trong đó v_i là số lượt đánh giá của phim i, R_i là điểm trung bình của phim i, C là điểm trung bình toàn cục trên tập huấn luyện, và m là ngưỡng số lượt đánh giá tối thiểu. Công thức này giúp kéo điểm của những bộ phim có quá ít lượt chấm về gần mức trung bình toàn cục C, làm mốc cơ sở (Baseline) khách quan để đối sánh và phục vụ người dùng mới chưa có lịch sử."))

    body.append(_h2("2.3. Lọc cộng tác dựa trên phim bằng KNN (Item-based KNN với Adjusted Cosine)"))
    body.append(_p("Để khử sự khác biệt giữa người dùng có thói quen chấm điểm cao và người dùng chấm điểm khắt khe, điểm đánh giá r(u, i) của người dùng u cho phim i được trừ đi điểm trung bình mu_u của chính người dùng đó: r_tilde(u, i) = r(u, i) - mu_u. Độ tương đồng Adjusted Cosine s_ij giữa hai bộ phim i và j được tính bằng góc Cosine giữa hai vector điểm đã chuẩn hóa này."))
    body.append(_p("Với mỗi bộ phim i, thuật toán KNN giữ lại k bộ phim láng giềng có độ tương đồng dương cao nhất N_k(i). Điểm dự đoán của người dùng u cho phim i được tính theo công thức: r_hat(u, i) = mu_u + [sum_{j in N_k(i)} s_ij * (r_uj - mu_u)] / [sum_{j in N_k(i)} |s_ij| + shrink]. Ưu điểm lớn của phương pháp này là có thể chấm điểm trực tiếp từ hồ sơ đánh giá mới của người dùng trên web mà không cần chờ huấn luyện lại toàn bộ mô hình, đồng thời trích xuất được các bộ phim đóng góp lớn nhất để giải thích lý do gợi ý."))

    body.append(_h2("2.4. Phân rã ma trận SVD (Matrix Factorization)"))
    body.append(_p("Mô hình SVD biểu diễn mỗi người dùng u bằng một vector nhân tố tiềm ẩn p_u thuộc R^f và mỗi bộ phim i bằng một vector nhân tố tiềm ẩn q_i thuộc R^f. Điểm đánh giá được xấp xỉ bởi công thức: r_hat(u, i) = mu + b_u + b_i + p_u^T * q_i, trong đó mu là trung bình toàn cục, b_u là độ lệch của người dùng u và b_i là độ lệch của phim i. Các tham số được học bằng thuật toán Stochastic Gradient Descent (SGD) tối thiểu hóa tổng bình phương sai số có điều chuẩn L2 nhằm tránh hiện tượng quá khớp (Overfitting) trên ma trận thưa."))

    body.append(_h2("2.5. Các chỉ số đánh giá thực nghiệm"))
    body.append(_bullet("RMSE (Root Mean Squared Error) và MAE (Mean Absolute Error): Đo lường sai số dự đoán điểm số trên tập kiểm tra. RMSE phạt nặng các trường hợp dự đoán lệch xa điểm thật hơn so với MAE."))
    body.append(_bullet("Precision@10 và Recall@10: Đo lường chất lượng danh sách Top-10 phim được gợi ý cho từng người dùng. Một bộ phim được tính là phù hợp (relevant) nếu người dùng chấm từ 4.0/5.0 sao trở lên trong tập kiểm tra. Khi đánh giá xếp hạng, cả ba phương pháp đều sử dụng cùng tập phim ứng viên và loại bỏ các phim đã xuất hiện trong lịch sử huấn luyện của người dùng."))

    body.append(_h2("2.6. Công nghệ sử dụng trong đề tài"))
    body.append(_bullet("Frontend: ReactJS, HTML, CSS, JavaScript phục vụ xây dựng giao diện người dùng và trang quản trị."))
    body.append(_bullet("Backend & Cơ sở dữ liệu: Python, FastAPI giao tiếp qua REST API; cơ sở dữ liệu PostgreSQL kết hợp thư viện ORM SQLAlchemy; xác thực bằng token JWT và phân quyền theo vai trò người dùng, quản trị viên."))
    body.append(_bullet("AI & Xử lý dữ liệu: Pandas, NumPy, Scikit-learn, Scikit-surprise để chuẩn bị dữ liệu và thực nghiệm các mô hình; Matplotlib trực quan hóa kết quả; Git/GitHub quản lý mã nguồn."))

    # =========================================================================
    # CHƯƠNG 3: GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU (DỮ LIỆU & TIỀN XỬ LÝ)
    # =========================================================================
    body.append(_h1("CHƯƠNG 3: GIỚI THIỆU TỔNG QUAN ĐỀ TÀI NGHIÊN CỨU"))
    body.append(_h2("3.1. Phân tích, đánh giá và lựa chọn bộ dữ liệu đầu vào"))
    body.append(_p("Đề tài tiến hành khảo sát và so sánh các bộ dữ liệu đánh giá phim phổ biến để lựa chọn nguồn dữ liệu thực nghiệm phù hợp:"))
    body.append(_table(
        ["Bộ dữ liệu", "Nguồn cung cấp", "Đặc điểm chính", "Đánh giá tính hợp lý cho đề tài"],
        [
            ["MovieLens (ml-latest-small)", "GroupLens Research (Đại học Minnesota)", "100.836 lượt đánh giá (thang 0.5–5.0), 610 người dùng, 9.742 bộ phim, có thời gian chấm (timestamp), thể loại (genres) và mã IMDb/TMDB", "LỰA CHỌN SỬ DỤNG: Quy mô chuẩn mực để thực nghiệm lặp lại, có đầy đủ lịch sử thời gian của từng người dùng và liên kết mã IMDb để hiển thị thông tin phim trên website"],
            ["Dữ liệu tổng hợp IMDb / TMDB", "IMDb.com & TheMovieDB", "Cung cấp thông tin mô tả phim và điểm trung bình cộng đồng, không công khai lịch sử từng người dùng u chấm điểm phim i", "Không thể dùng riêng lẻ để huấn luyện lọc cộng tác vì thiếu ma trận tương tác người dùng – bộ phim"],
            ["Netflix Prize Dataset", "Netflix (2006–2009)", "Hơn 100 triệu lượt đánh giá trên thang 1–5 sao, không đi kèm thông tin thể loại hay mã liên kết quốc tế", "Dữ liệu quá cũ, thiếu thông tin danh mục thể loại để xây dựng chức năng lọc phim trên website"],
        ],
    ))

    body.append(_h2("3.2. Phân tích thuộc tính đặc trưng và giá trị biên của bộ dữ liệu MovieLens"))
    body.append(_p("Bộ dữ liệu MovieLens latest-small gồm các tệp CSV liên kết với nhau qua khóa movieId. Bảng dưới đây tổng hợp ý nghĩa, kiểu dữ liệu, giá trị biên lý thuyết và giá trị biên thực tế qua khảo sát bằng Pandas và NumPy:"))
    body.append(_table(
        ["Tệp & Tên thuộc tính", "Ý nghĩa thuộc tính", "Kiểu dữ liệu", "Giá trị biên lý thuyết", "Giá trị biên thực tế trong dữ liệu", "Đặc tính & Xử lý"],
        [
            ["ratings.userId", "Mã định danh người dùng trong MovieLens", "Số nguyên (int)", "[1, +∞)", "Min = 1, Max = 610 (610 người dùng)", "Mỗi người dùng có ít nhất 20 lượt chấm điểm, nhiều nhất 2.698 lượt"],
            ["ratings.movieId", "Mã định danh bộ phim", "Số nguyên (int)", "[1, +∞)", "Min = 1, Max = 193.609 (9.724 phim có đánh giá)", "Khóa liên kết giữa bảng đánh giá và bảng danh mục phim"],
            ["ratings.rating", "Điểm người dùng chấm cho phim", "Số thực (float)", "[0.5, 5.0], bước 0.5", "Min = 0.5, Max = 5.0, Trung bình = 3.5016, Độ lệch chuẩn = 1.0425", "10 mức giá trị rời rạc (0.5, 1.0, ..., 5.0); mức 4.0 và 3.0 chiếm tỷ lệ cao nhất"],
            ["ratings.timestamp", "Thời điểm chấm điểm (Unix epoch giây)", "Số nguyên (int64)", "[0, 2^63 - 1]", "Min = 828.124.615 (29/03/1996), Max = 1.537.799.250 (24/09/2018)", "Dùng để sắp xếp thứ tự thời gian khi chia tập Train / Validation / Test"],
            ["movies.title", "Tên phim kèm năm phát hành trong ngoặc đơn", "Chuỗi ký tự", "1 – 500 ký tự", "Độ dài 2 – 158 ký tự; Năm phát hành từ 1902 đến 2018", "Tách năm phát hành bằng biểu thức chính quy (Regex) sang cột year riêng"],
            ["movies.genres", "Danh sách thể loại phân cách bởi dấu '|'", "Chuỗi đa trị", "1 – 20 nhãn thể loại", "19 thể loại chuẩn + nhãn '(no genres listed)'", "Tách chuỗi đa trị để chuẩn hóa về dạng chuẩn 1NF trong cơ sở dữ liệu"],
            ["links.imdbId / tmdbId", "Mã liên kết tới IMDb và TMDB", "Chuỗi / Số nguyên", "7–8 chữ số", "9.742 bản ghi ánh xạ hợp lệ (ví dụ tt0114709)", "Chuẩn hóa định dạng ttXXXXXXX để liên kết ảnh bìa và thông tin phim"],
        ],
    ))

    body.append(_h2("3.3. Khảo sát khám phá dữ liệu (EDA) và trực quan hóa phân phối"))
    body.append(_p("Tổng số đánh giá hợp lệ là 100.836 bản ghi trên ma trận kích thước 610 x 9.742, tương ứng với mức độ thưa (sparsity) là 98.30% (chỉ 1.70% số ô trong ma trận người dùng – bộ phim có điểm đánh giá). Các biểu đồ dưới đây được trích xuất từ chương trình khám phá dữ liệu (ml/prepare_data.py và Notebook 01_EDA_and_Preprocessing_MovieLens.ipynb):"))
    register_img(EDA_FIG_DIR / "rating_distribution.png", "Hình 3.1: Biểu đồ phân bố điểm đánh giá (0.5 – 5.0 sao) trong bộ dữ liệu MovieLens.")
    register_img(EDA_FIG_DIR / "long_tail.png", "Hình 3.2: Biểu đồ phân phối đuôi dài (Long-tail) của số lượt đánh giá theo từng bộ phim.")
    register_img(EDA_FIG_DIR / "genre_ratings.png", "Hình 3.3: Thống kê số lượng đánh giá và điểm trung bình theo 20 thể loại phim.")

    body.append(_h2("3.4. Quy trình tiền xử lý dữ liệu và chia tập theo thời gian từng người dùng"))
    body.append(_bullet("Bước 1 — Kiểm tra mã băm và làm sạch dữ liệu: Kiểm tra mã SHA-256 của các tệp dữ liệu gốc tại data/raw/ml-latest-small/; loại bỏ các bản ghi rỗng, kiểm tra điểm nằm trong khoảng [0.5, 5.0] với bước 0.5, và khử trùng lặp cặp (userId, movieId) bằng cách giữ bản ghi có timestamp mới nhất."))
    body.append(_bullet("Bước 2 — Chia tập theo thời gian từng người dùng (Per-user Temporal Split 70/15/15): Với từng người dùng trong 610 người dùng, các đánh giá được sắp xếp tăng dần theo thời điểm chấm (timestamp). 70% đánh giá đầu tiên của mỗi người được đưa vào tập huấn luyện (Train = 70.580 dòng), 15% tiếp theo vào tập xác thực (Validation = 15.145 dòng) để chọn tham số, và 15% mới nhất vào tập kiểm tra (Test = 15.111 dòng). Cách chia này đảm bảo mô hình chỉ dùng dữ liệu quá khứ để dự đoán hành vi trong tương lai và không có bản ghi nào trùng nhau giữa ba tập (overlap = 0)."))
    body.append(_bullet("Bước 3 — Tách định danh khi đưa vào cơ sở dữ liệu: Khi lưu vào cơ sở dữ liệu phục vụ website, đánh giá gốc của MovieLens được gắn tiền tố 'ml:<userId>' và lưu tách biệt với đánh giá của tài khoản đăng ký trên website ('web:<user_id>') để tránh xung đột mã người dùng."))

    body.append(_h2("3.5. Đặc tả thư viện hàm giải thuật và kết quả mô hình Baseline"))
    body.append(_table(
        ["Thành phần / Mô hình", "Thư viện & Lớp cài đặt trong mã nguồn", "Tham số đầu vào", "Chức năng & Kết quả bước đầu"],
        [
            ["Tiền xử lý & Chia tập", "pandas, numpy — recsys.data (clean_ratings, temporal_user_split)", "train_ratio = 0.70, val_ratio = 0.15", "Sinh 3 tệp dữ liệu sạch data/processed/train.csv (70.580), val.csv (15.145), test.csv (15.111)"],
            ["Mô hình Baseline (Popularity)", "numpy, pandas — recsys.algorithms.PopularityRecommender", "Ngưỡng số lượt đánh giá tối thiểu m in {5, 10, 25, 50}", "Đã cài đặt hoàn chỉnh làm mốc cơ sở: trên tập Test với m = 50 đạt RMSE = 0.9613, MAE = 0.7460, Precision@10 = 0.0589, Recall@10 = 0.0537"],
            ["Lọc cộng tác theo phim (Item-based KNN)", "sklearn.neighbors.NearestNeighbors, scipy.sparse.csr_matrix — ItemKNNRecommender", "Số láng giềng k, metric='cosine' trên điểm đã trừ trung bình mu_u, tham số co rút shrink", "Xây dựng ma trận tương đồng phim thưa S, hỗ trợ dự đoán điểm, gợi ý Top-N trực tiếp từ hồ sơ và trích xuất lời giải thích"],
            ["Phân rã ma trận SVD", "surprise.SVD, surprise.Dataset, surprise.Reader — SVDRecommender", "Số nhân tố tiềm ẩn n_factors, n_epochs, lr_all, reg_all", "Huấn luyện vector nhân tố tiềm ẩn p_u, q_i và độ lệch b_u, b_i trên tập Train để đối sánh với KNN và Popularity ở giai đoạn tiếp theo"],
        ],
    ))

    # =========================================================================
    # TÀI LIỆU THAM KHẢO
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
    body.append(_bullet("[10] FastAPI, ReactJS, PostgreSQL & SQLAlchemy 2.0 Official Documentation."))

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
    out = build_weekly_report()
    print(f"[OK] Đã xuất Báo cáo Tiến độ Tuần 2 (Chương 1, 2, 3 + Biểu đồ EDA) tại: {out}")
