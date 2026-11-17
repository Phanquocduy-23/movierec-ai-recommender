# TỔNG HỢP TOÀN DIỆN ĐỒ ÁN CƠ SỞ 2 (`MovieRec`) & ĐẶC TẢ 10 TIÊU CHÍ CỦA THẦY VÕ VĂN PHÚC
**Cập nhật mới nhất: Ngày 17/11/2026**

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` — **Giới tính:** Nam — **Ngày sinh:** `23/02/2005` — **Lớp:** `DH23TIN05`
- **Giảng viên hướng dẫn:** Thầy Võ Văn Phúc
- **Đơn vị:** Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ
- **Kho lưu trữ GitHub:** https://github.com/Phanquocduy-23/movierec-ai-recommender
- **Báo cáo Word 6 Chương (`.docx`) nhúng 11 sơ đồ & biểu đồ:** `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx`
- **Slide Thuyết trình 12 trang Widescreen 16:9 (`.pdf`):** `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf`
- **Đặc tả 10 tiêu chí đề tài (`.md`):** `docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md`

---

## I. ĐẶC TẢ 10 TIÊU CHÍ ĐỀ TÀI (THEO MẪU THẦY VÕ VĂN PHÚC)

1. **Tên đề tài:** Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng (*Building an AI-Powered Personalized Movie Recommendation Website Using Collaborative Filtering Based on User Ratings*).
2. **Mục tiêu:**
   - Xây dựng ứng dụng Website khám phá, tra cứu và đánh giá phim theo kiến trúc Client – Server – AI Service.
   - Ứng dụng AI (Lọc cộng tác theo phim bằng **Item-based KNN** và **Phân rã ma trận SVD**) để cá nhân hóa gợi ý phim.
   - Thực nghiệm trên bộ dữ liệu chuẩn **MovieLens (`ml-latest-small`)**, so sánh với phương pháp gợi ý theo độ phổ biến (**Popularity Baseline**) bằng `RMSE`, `MAE`, `Precision@10`, `Recall@10`, `Coverage`.
   - Giải quyết bài toán người dùng mới (**Cold-start**) và cập nhật gợi ý tức thời.
3. **Yêu cầu chi tiết (20 yêu cầu — Hoàn thành 20/20):**
   1. Khảo sát & phân tích yêu cầu nghiệp vụ cho 3 tác nhân (`Guest`, `User`, `Admin`).
   2. Thiết kế kiến trúc tổng thể 3 tầng (*ReactJS – FastAPI & AI Service – PostgreSQL*).
   3. Thiết kế & chuẩn hóa 14 bảng CSDL đạt chuẩn 3NF (`CDM -> LDM -> PDM` & `Alembic Migration`).
   4. Đăng ký, đăng nhập bằng token **JWT**, băm mật khẩu **Bcrypt**, phân quyền `user` / `admin`.
   5. Quản lý danh mục phim (CRUD & ẩn an toàn khi đã có đánh giá).
   6. Quản lý danh mục 20 thể loại phim chuẩn (CRUD).
   7. Quản lý người dùng theo mô hình **Form Chính – Phụ (`Master–Detail`)**.
   8. Tìm kiếm tức thời (`Ctrl + K`), lọc đa tiêu chí và sắp xếp.
   9. Xem chi tiết phim, Phòng chiếu 3 Server (chế độ Tắt đèn rạp phim), xem Trailer và biểu đồ phân bố điểm.
   10. Bảng xếp hạng Trọng số Bayes động (`/leaderboard`), lọc *Hidden Gems* và quán quân 20 thể loại.
   11. Chấm/sửa/xóa điểm ($0.5 - 5.0$ sao) và bình luận cộng đồng (làm mờ chống Spoiler & vinh danh Fan cứng).
   12. Quản lý danh sách muốn xem (*Watchlist*), thống kê gu cá nhân và sao lưu/khôi phục tệp `.JSON`.
   13. Kiểm tra mã băm `SHA-256`, làm sạch `100.836` đánh giá **MovieLens** và chia tập theo thời gian (`70/15/15`).
   14. Xây dựng mô hình **Popularity Baseline** (Trọng số Bayes $\text{WR}$).
   15. Xây dựng mô hình **Item-based KNN** (*Adjusted Cosine* với `Scikit-learn`) kèm giải thích *"Vì bạn thích..."*.
   16. Xây dựng mô hình **Phân rã ma trận SVD** (`Scikit-surprise`).
   17. Đánh giá bằng `RMSE`, `MAE`, `Precision@10`, `Recall@10`, `Coverage` và trực quan hóa bằng `Matplotlib`.
   18. Tích hợp bộ điều phối gợi ý 3 nhánh, **Phòng thí nghiệm đối sánh 3 mô hình song song** và **Đối chiếu 2 bộ phim**.
   19. Huấn luyện nền (`BackgroundTasks`), **Rollback** mô hình, ghi log Telemetry AI và xuất báo cáo **CSV**.
   20. Kiểm thử phân vùng tương đương, giá trị biên và **18/18 kịch bản kiểm thử tự động `pytest` PASSED**.
4. **Công cụ sử dụng:**
   - Frontend: `ReactJS 18`, `HTML5`, `CSS3`, `JavaScript`
   - Backend: `Python`, `FastAPI`, `REST API`
   - CSDL & ORM: `PostgreSQL`, `SQLAlchemy 2.0`, `Alembic`
   - Bảo mật: `JWT`, `Bcrypt RBAC`
   - AI & Dữ liệu: `Pandas`, `NumPy`, `SciPy`, `Scikit-learn`, `Scikit-surprise`, `MovieLens`
   - Hỗ trợ: `Matplotlib`, `Pytest`, `Docker Compose`, `Git / GitHub`
5. **Tài liệu tham khảo:** 12 tài liệu chuẩn quốc tế & kỹ thuật ($\ge 10$, xem chi tiết trong `docs/DAC_TA_10_TIEU_CHI_DE_TAI_VO_VAN_PHUC.md`).
6. **Phạm vi đề tài:** Website gợi ý phim quy mô nhỏ–trung bình phục vụ học phần ĐA CS2; dữ liệu `MovieLens latest-small` (`100.836` đánh giá, `610` người dùng, `9.742` phim).
7. **Đối tượng nghiên cứu:** Thuật toán Item-based KNN, SVD, Popularity Bayes; dữ liệu MovieLens; kiến trúc Web tích hợp AI thời gian thực.
8. **Nơi áp dụng:** Website xem phim/tra cứu điện ảnh, nền tảng gợi ý nội dung số, học liệu thực hành CNTT.
9. **Tính khả thi:** Rất cao (công nghệ chuẩn mở, dữ liệu thật từ GroupLens, đã hoàn thiện 100% code & vượt qua 18/18 bài test `pytest`).
10. **Điểm mạnh của đề tài:** Kết hợp Web Full-Stack + AI + Data; xử lý triệt để Cold-Start & cập nhật tức thời nhờ điều phối 3 nhánh; AI có giải thích lý do gợi ý; chuẩn hóa CSDL 14 bảng 3NF và có cơ chế Retrain/Rollback mô hình.

---

## II. HẠNG MỤC TÙY CHỌN KHI DEMO TRÊN PGADMIN 4

- **[ ] Chuyển đổi CSDL từ SQLite sang PostgreSQL (`pgAdmin 4`):**
  ```powershell
  C:\Users\phanq\AppData\Local\Python\pythoncore-3.14-64\python.exe scripts\switch_to_postgres.py --password <MAT_KHAU_POSTGRES>
  ```
