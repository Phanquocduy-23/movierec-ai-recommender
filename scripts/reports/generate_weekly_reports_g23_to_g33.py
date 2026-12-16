"""Báo cáo cá nhân tuần 3–6, dùng đúng kết quả của Chương 5."""
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.shared import Cm, Pt
from report_data import DOCS, FULL, baseline_rows, test_rows, tuning_rows


def postgres_score():
    """Lấy kết quả pytest từ Bảng 5.5, tách riêng kiểm thử JavaScript."""
    for t in Document(FULL).tables:
        if [cell.text.strip() for cell in t.rows[0].cells] != ["Nhóm kiểm thử", "Nội dung kiểm tra", "Số ca đạt"]:
            continue
        if t.rows[-1].cells[0].text.strip() == "Tổng cộng":
            return t.rows[-1].cells[-1].text.strip()
    raise ValueError("Không tìm thấy tổng số ca kiểm thử trong Bảng 5.5 của báo cáo sáu chương.")


def line(container, text, bold=False, size=13, align=Align.JUSTIFY, before=6, first=None):
    p = container.add_paragraph() if first is None else first
    p.alignment = align
    fmt = p.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(0)
    fmt.line_spacing = 1 if size <= 12 else 1.2
    fmt.keep_with_next = bold and align == Align.LEFT
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    return p


def table(doc, headers, rows, widths, numeric=True):
    t = doc.add_table(rows=0, cols=len(widths))
    t.style = "Table Grid"
    t.autofit = False
    for col, width in zip(t.columns, widths):
        col.width = Cm(width)
    for i, values in enumerate([headers, *rows]):
        r = t.add_row()
        r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for j, (cell, value, width) in enumerate(zip(r.cells, values, widths)):
            cell.width = Cm(width)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            align = Align.CENTER if not i else (Align.RIGHT if j and numeric else Align.LEFT)
            par = line(cell, str(value), i == 0, 12, align, 4, cell.paragraphs[0])
            par.paragraph_format.space_after = Pt(4)


def build(week):
    doc = Document()
    page = doc.sections[0]
    page.page_height, page.page_width = Cm(29.7), Cm(21)
    page.left_margin, page.right_margin = Cm(3.5), Cm(2)
    page.top_margin = page.bottom_margin = Cm(2.5)
    head = doc.add_table(rows=1, cols=2)
    head.autofit = False
    for cell, width, texts in zip(head.rows[0].cells, (7.15, 8.35), [
        ["BỘ GIÁO DỤC VÀ ĐÀO TẠO", "TRƯỜNG ĐẠI HỌC NAM CẦN THƠ"],
        ["CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", "Độc lập – Tự do – Hạnh phúc"],
    ]):
        cell.width = Cm(width)
        for i, text in enumerate(texts):
            line(cell, text, bool(i), 11, Align.CENTER, 0, None if i else cell.paragraphs[0])
    line(doc, f"BÁO CÁO TIẾN ĐỘ ĐỒ ÁN CƠ SỞ 2 – TUẦN {week}", True, 14, Align.CENTER, 15)
    line(doc, "Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng", True, 13, Align.CENTER)
    line(doc, "Sinh viên Phan Quốc Duy, MSSV 235019, lớp DH23TIN05", align=Align.LEFT)
    line(doc, f"GVHD ThS. Võ Văn Phúc. Hạn báo cáo ngày {10 + (week - 3) * 7}/12/2026.", align=Align.LEFT)

    def heading(text):
        line(doc, text, True, 13, Align.LEFT, 10)

    if week == 3:
        heading("1. Trích xuất đặc trưng và xây dựng mô hình cơ sở (G2.3)")
        line(doc, "Tôi tổng hợp 26 trường mô tả cho mỗi phim trong danh mục 9.742 phim, gồm tên, năm phát hành, thể loại và thống kê điểm. Để khảo sát đặc trưng ẩn, tôi tạo vectơ 25 chiều cho 610 người dùng và 8.604 phim có lượt chấm trong tập huấn luyện hoặc tập xác thực.")
        line(doc, "Mô hình cơ sở xếp hạng phim theo điểm trung bình có trọng số Bayes. Với phim có ít lượt chấm, khi tăng m, điểm xếp hạng tiến gần hơn đến điểm trung bình chung.")
        heading("2. So sánh hai giá trị của tham số m")
        table(doc, ["Tập dữ liệu", "m", "RMSE", "MAE", "Precision@10", "Recall@10"],
              baseline_rows(), [2.8, 1.1, 2.5, 2.4, 3.5, 3.2])
        line(doc, "Tôi thử bốn giá trị của m gồm 5, 10, 25 và 50. Bảng trên trình bày hai cấu hình có RMSE thấp nhất trên tập xác thực. Tôi chọn m = 5 vì RMSE đạt 0,9688, dù m = 10 cho Precision@10 và Recall@10 cao hơn.")
    elif week == 4:
        heading("1. Huấn luyện mô hình và lựa chọn cấu hình (G3.1)")
        line(doc, "Tôi dùng 70.580 lượt đánh giá để huấn luyện và 15.145 lượt để chọn tham số. Tôi gộp hai tập này để huấn luyện lại bốn mô hình trên 85.725 lượt đánh giá. Với Biased SVD, tôi ước lượng độ lệch của từng người dùng và từng phim trước khi phân rã ma trận phần dư bằng SciPy.")
        heading("2. So sánh trên tập kiểm tra")
        table(doc, ["Phương pháp", "RMSE", "MAE", "Precision@10", "Recall@10", "Độ phủ"],
              test_rows(), [3.1, 2.0, 2.0, 3.35, 2.85, 2.2])
        line(doc, "Trong 15.111 lượt kiểm tra, có 1.236 lượt chấm các phim chưa xuất hiện ở hai tập đầu. Tôi tính RMSE và MAE trên 13.875 lượt còn lại. Tôi tính Precision@10 và Recall@10 cho 582 người dùng đã chấm ít nhất một phim từ 4,0 sao trở lên trong tập kiểm tra.")
        line(doc, "Biased SVD dự đoán điểm sát nhất. User-KNN tìm được nhiều phim phù hợp nhất trong 10 vị trí đầu. Item-KNN đưa được nhiều phim khác nhau vào các danh sách gợi ý nhất.")
        line(doc, "Notebook 02 lưu bốn tệp mô hình cùng cấu hình đã chọn. Tuần 5 tập trung đánh giá độ ổn định của các cấu hình này.")
    elif week == 5:
        heading("1. Tinh chỉnh tham số và kiểm định chéo (G3.2)")
        line(doc, "Tôi so sánh 18 cấu hình trên tập xác thực. Cấu hình được chọn dùng m = 5 cho mô hình Bayes, 40 láng giềng cho User-KNN và 60 cho Item-KNN. Hai mô hình KNN cùng dùng hệ số co bằng 2. Biased SVD sử dụng 15 nhân tố ẩn, tham số lặp 20 và hệ số điều chuẩn 0,02.")
        heading("2. Sai số trước và sau tối ưu")
        table(doc, ["Phương pháp", "RMSE trước", "RMSE sau", "Mức giảm", "RMSE kiểm định chéo"],
              tuning_rows(), [3.1, 2.55, 2.45, 2.4, 5.0])
        line(doc, "Hai cột RMSE đầu ghi sai số trên tập kiểm tra. Tôi chia 85.725 lượt đánh giá của tập huấn luyện và tập xác thực thành ba phần để kiểm định chéo. Cột cuối ghi trung bình và độ lệch chuẩn của RMSE qua ba lượt kiểm định.")
        line(doc, "Item-KNN có mức giảm RMSE lớn nhất (6,08%). Với Biased SVD, RMSE trên tập kiểm tra chỉ giảm 0,23%, nhưng chênh lệch RMSE giữa tập kiểm tra và tập huấn luyện giảm từ 0,3992 xuống 0,1729, tương ứng 56,7%.")
        line(doc, "Tôi lưu kết quả từng lần chạy để đối chiếu các bảng và biểu đồ trên trang quản trị trong buổi trình diễn.")
    else:
        heading("1. Tích hợp mô hình vào website (G3.3)")
        line(doc, "React gửi yêu cầu đến mô-đun gợi ý trong FastAPI. PostgreSQL 17.11 có 15 bảng. Điểm MovieLens và điểm thành viên được lưu riêng.")
        heading("2. Kiểm tra cách chọn thuật toán ở chế độ tự động")
        table(doc, ["Tình huống", "Phương pháp", "Lý do"], [
            ["Chưa chấm phim", "Phổ biến", "Chưa có dữ liệu về sở thích."],
            ["Vừa chấm phim", "Item-KNN", "Điểm mới chưa có trong mô hình SVD."],
            ["Đã huấn luyện lại", "Biased SVD", "Mô hình đã học hồ sơ hiện tại."],
            ["Sửa một điểm", "Item-KNN", "Hồ sơ đã thay đổi sau khi học."],
        ], [4.5, 3.2, 7.8], numeric=False)
        line(doc, "Khi tôi sửa điểm, hệ thống chuyển từ SVD sang Item-KNN. Mỗi phim đều có lý do gợi ý, kể cả phim phổ biến được bổ sung khi thiếu láng giềng.")
        heading("3. Kết quả kiểm thử và đối chiếu dữ liệu")
        line(doc, f"Ngày 16/12/2026, MovieRec đạt {postgres_score()} ca pytest trên PostgreSQL 17.11 (Bảng 5.5), gồm ba ca mới về thể loại, danh sách muốn xem và lý do gợi ý.")
        line(doc, "Phần sao lưu và khôi phục đạt 5/5 ca JavaScript. Trên Chrome, tôi khôi phục và xuất lại 201 đánh giá, 101 phim muốn xem và một phim gần đây. Hệ thống báo một mục lỗi và bỏ qua hai mục.")
        line(doc, "Sau khi chuyển và phục hồi dữ liệu, cả 142.519 dòng đều khớp với nguồn, gồm 100.836 lượt chấm MovieLens và 38 lượt trên web, trong đó 20 lượt kèm bình luận.")
        line(doc, "Tôi đối chiếu ba bảng và bốn biểu đồ trên trang quản trị với Chương 5.")
    if week < 6:
        line(doc, "Nguồn dữ liệu MovieLens Latest Small, GroupLens. Kết quả thực nghiệm của tác giả.", size=11, align=Align.CENTER)
    line(doc, "Sinh viên thực hiện", True, 12, Align.RIGHT, 12)
    line(doc, "Phan Quốc Duy", True, 12, Align.RIGHT)
    output = DOCS / "weekly" / f"DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan{week}.docx"
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return output


if __name__ == "__main__":
    for number in range(3, 7):
        print(build(number))
