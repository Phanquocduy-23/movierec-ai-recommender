# ĐẶC TẢ 10 TIÊU CHÍ ĐỀ TÀI ĐỒ ÁN CƠ SỞ 2 (THEO MẪU THẦY VÕ VĂN PHÚC)

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` — **Ngày sinh:** `23/02/2005` — **Lớp:** `DH23TIN05`
- **Giảng viên hướng dẫn:** Thầy Võ Văn Phúc
- **Đơn vị:** Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ

---

## 1. Tên đề tài
**XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG**  
*(Building an AI-Powered Personalized Movie Recommendation Website Using Collaborative Filtering Based on User Ratings)*

---

## 2. Mục tiêu đề tài
- Xây dựng hoàn chỉnh ứng dụng Website khám phá, tra cứu và đánh giá phim trực tuyến theo kiến trúc Client – Server – AI Service.
- Ứng dụng Trí tuệ nhân tạo (Lọc cộng tác dựa trên phim bằng **Item-based KNN** và Phân rã ma trận **SVD**) để cá nhân hóa danh sách phim gợi ý theo sở thích riêng của từng người dùng.
- Xây dựng quy trình thực nghiệm khoa học có thể lặp lại trên bộ dữ liệu chuẩn **MovieLens (`ml-latest-small`)**, đối sánh khách quan với phương pháp gợi ý theo độ phổ biến (**Popularity Baseline**) bằng các độ đo dự đoán điểm (`RMSE`, `MAE`) và xếp hạng (`Precision@10`, `Recall@10`, `Coverage`).
- Giải quyết bài toán người dùng mới (**Cold-start**) và cập nhật gợi ý tức thời ngay khi người dùng chấm điểm trên website.

---

## 3. Yêu cầu chi tiết của đề tài
1. **Khảo sát & phân tích yêu cầu:** Khảo sát các nền tảng tra cứu/xem phim trực tuyến và phân tích bài toán gợi ý phim cá nhân hóa cho 3 tác nhân (Khách truy cập, Người dùng, Quản trị viên).
2. **Thiết kế kiến trúc tổng thể:** Thiết kế kiến trúc 3 tầng (*ReactJS Frontend – FastAPI Backend & RecSys AI Service – PostgreSQL Database*).
3. **Thiết kế Cơ sở dữ liệu quan hệ:** Thiết kế và chuẩn hóa 15 bảng CSDL đạt chuẩn 3NF (theo quy trình `CDM` $\rightarrow$ `LDM` $\rightarrow$ `PDM` & `Alembic Migration`), tách biệt dữ liệu MovieLens gốc (`ml:<id>`) và tài khoản thực trên web (`web:<id>`).
4. **Xây dựng hệ thống xác thực & phân quyền:** Đăng ký, đăng nhập xác thực bằng token **JWT**, băm mật khẩu một chiều bằng **Bcrypt**, phân quyền theo vai trò người dùng (`user`) và quản trị viên (`admin`).
5. **Quản lý danh mục phim & thể loại (CRUD):** Cho phép Quản trị viên thêm, sửa, ẩn an toàn bộ phim và quản lý 20 thể loại phim chuẩn.
6. **Quản lý tài khoản người dùng (Form Master–Detail):** Quản lý danh sách người dùng kết hợp tra cứu chi tiết lịch sử chấm điểm và danh sách muốn xem trên cùng giao diện Chính – Phụ.
7. **Tìm kiếm, lọc đa tiêu chí & bảng xếp hạng:** Tìm kiếm nhanh tức thời (`Ctrl + K`), lọc theo thể loại, khoảng năm phát hành, số lượt đánh giá tối thiểu và bảng xếp hạng Trọng số Bayes động (`/leaderboard`).
8. **Xem chi tiết phim & Phòng chiếu đa Server:** Hiển thị thông tin đạo diễn, diễn viên, tóm tắt, điểm IMDb, xem Trailer/Phòng chiếu 3 Server (hỗ trợ chế độ Tắt đèn rạp phim) và biểu đồ phân bố điểm cộng đồng.
9. **Thu thập đánh giá & bình luận cộng đồng:** Cho phép người dùng chấm/sửa/xóa điểm ($0.5 - 5.0$ sao, bước $0.5$), viết bình luận cảm nhận (có tính năng làm mờ chống Spoiler và vinh danh Fan cứng).
10. **Quản lý danh sách phim muốn xem (Watchlist) & lịch sử cá nhân:** Lưu phim muốn xem kèm ghi chú, theo dõi lịch sử đã xem, thống kê gu điện ảnh cá nhân và sao lưu/khôi phục dữ liệu bằng tệp `.JSON`.
11. **Tiền xử lý MovieLens.** Kiểm tra mã băm SHA-256 và làm sạch 100.836 lượt đánh giá. Chia theo thời gian của từng người dùng thành 70.580 lượt huấn luyện, 15.145 lượt xác thực và 15.111 lượt kiểm tra.
12. **Xây dựng mô hình gợi ý theo độ phổ biến (Popularity Baseline):** Cài đặt công thức Trọng số Bayes kiểu IMDb ($\text{WR}$) làm mốc đối sánh thực nghiệm và phục vụ khách vãng lai chưa có lịch sử chấm điểm.
13. **Xây dựng mô hình Lọc cộng tác theo phim (Item-based KNN):** Áp dụng độ tương đồng **Adjusted Cosine** (chuẩn hóa độ lệch trung bình người dùng) với `Scikit-learn`, hỗ trợ gợi ý tức thời cho tài khoản mới chấm điểm và sinh lời giải thích *"Vì bạn thích..."*.
14. **Biased SVD.** Ước lượng độ lệch của từng người dùng và phim rồi dùng hàm svds của SciPy trên ma trận phần dư.
15. **Đánh giá.** So sánh trọng số Bayes, User-KNN, Item-KNN và Biased SVD. Chọn tham số theo RMSE trên tập xác thực trong 18 cấu hình, kiểm định chéo ba phần và đánh giá trên tập kiểm tra.
16. **Gợi ý tự động.** Dùng độ phổ biến khi chưa có điểm, Item-KNN khi có điểm mới và Biased SVD khi mô hình đã học hồ sơ hiện tại.
17. **Quản lý vòng đời mô hình & huấn luyện nền:** Cho phép Quản trị viên kích hoạt huấn luyện lại mô hình bất đồng bộ (`BackgroundTasks`), tự động kiểm định đầu ra (`validate_bundle`) và hỗ trợ khôi phục (**Rollback**) phiên bản mô hình.
18. **Trực quan hóa dữ liệu & Dashboard thống kê:** Vẽ biểu đồ thực nghiệm bằng `Matplotlib` và hiển thị biểu đồ thống kê hệ thống, biểu đồ phân tích gu cá nhân trên giao diện Web.
19. **Ghi log hoạt động AI & xuất báo cáo (Report CSV):** Lưu nhật ký phục vụ gợi ý thời gian thực (`recommendation_events`), kiểm duyệt bình luận và xuất báo cáo CSV (danh mục phim, lịch sử đánh giá, danh sách gợi ý AI).
20. **Kiểm thử.** Bảng 5.5 ghi nhận 23/23 ca đạt trên PostgreSQL, gồm 13 ca API, 5 ca thuật toán gợi ý, 4 ca cấu hình và báo cáo, 1 ca chuyển dữ liệu.

---

## 4. Công cụ – công nghệ sử dụng
- **Frontend:** `ReactJS 18` (Vite), `HTML5`, `CSS3`, `JavaScript (ES6+)`
- **Backend:** `Python`, `FastAPI`; giao tiếp qua `RESTful API` (JSON)
- **Cơ sở dữ liệu.** MovieRec dùng PostgreSQL 17.11 với 15 bảng, kể cả bảng liên kết `movie_genres`. SQLAlchemy 2.0 ánh xạ dữ liệu và Alembic quản lý thay đổi lược đồ.
- **Bảo mật & Phân quyền:** Xác thực bằng token `JWT (HS256)`, băm mật khẩu `Bcrypt`, phân quyền theo vai trò (`Role-Based Access Control`: `user` / `admin`)
- Xử lý dữ liệu và huấn luyện bằng NumPy, pandas và SciPy. Vẽ biểu đồ bằng Matplotlib.
- **Dữ liệu thực nghiệm:** Bộ dữ liệu chuẩn **MovieLens (`ml-latest-small`)** của GroupLens Research
- **Trực quan hóa & Quản lý mã nguồn:** `Matplotlib`, `Pytest`, `Docker Compose`, `Git / GitHub`

---

## 5. Tài liệu tham khảo (12 tài liệu chuẩn quốc tế & kỹ thuật — ≥ 10)
1. **Sarwar, B., Karypis, G., Konstan, J., & Riedl, J. (2001).** *Item-based collaborative filtering recommendation algorithms.* Proceedings of the 10th International Conference on World Wide Web (WWW '01), 285–295.
2. **Koren, Y., Bell, R., & Volinsky, C. (2009).** *Matrix factorization techniques for recommender systems.* IEEE Computer, 42(8), 30–37.
3. **Harper, F. M., & Konstan, J. A. (2015).** *The MovieLens datasets: History and context.* ACM Transactions on Interactive Intelligent Systems (TiiS), 5(4), 1–19.
4. **Ricci, F., Rokach, L., & Shapira, B. (2015).** *Recommender Systems Handbook* (2nd ed.). Springer.
5. **Aggarwal, C. C. (2016).** *Recommender Systems: The Textbook.* Springer International Publishing.
6. **Hug, N. (2020).** *Surprise: A Python library for recommender systems.* Journal of Open Source Software, 5(52), 2174.
7. **Pedregosa, F., et al. (2011).** *Scikit-learn: Machine Learning in Python.* Journal of Machine Learning Research (JMLR), 12, 2825–2830.
8. **Sommerville, I. (2016).** *Software Engineering* (10th ed.). Pearson Education.
9. **Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019).** *Database System Concepts* (7th ed.). McGraw-Hill.
10. **FastAPI Official Documentation:** *Security, OAuth2 with Password (and hashing), Bearer with JWT tokens* — https://fastapi.tiangolo.com/tutorial/security/
11. **React Official Documentation:** *React 18 User Interface Library* — https://react.dev/
12. **PostgreSQL & SQLAlchemy 2.0 Official Documentation:** https://www.postgresql.org/docs/ & https://docs.sqlalchemy.org/

---

## 6. Phạm vi đề tài
- **Phạm vi ứng dụng:** Website khám phá, đánh giá và gợi ý phim trực tuyến quy mô nhỏ đến trung bình phục vụ học phần Đồ án Cơ sở 2; hỗ trợ 3 nhóm đối tượng: Khách truy cập (`Guest`), Người dùng đã đăng nhập (`User`) và Quản trị viên (`Admin`).
- **Phạm vi dữ liệu.** MovieLens `ml-latest-small` gồm 610 người dùng, 9.742 phim và 100.836 lượt đánh giá trên 9.724 phim. Tệp phim có 19 thể loại và nhãn `(no genres listed)` cho 34 phim chưa phân loại. Hệ thống tách định danh MovieLens (`ml:<id>`) khỏi tài khoản website (`web:<id>`).
- **Phạm vi đánh giá.** RMSE và MAE dùng 13.875 lượt đánh giá hợp lệ. Precision@10 và Recall@10 dùng 582 người có ít nhất một phim đạt từ 4 sao trong tập kiểm tra. Độ phủ phản ánh tỷ lệ phim được gợi ý trong danh mục dùng để xếp hạng.

---

## 7. Đối tượng nghiên cứu
- Bốn phương pháp thực nghiệm gồm trọng số Bayes, User-KNN, Item-KNN và Biased SVD. User-KNN là mô hình đối chứng ngoại tuyến. Website sử dụng ba phương pháp còn lại.
- Cấu trúc dữ liệu, phân phối điểm và tính chất độ thưa (`98.30%`), phân phối đuôi dài (`Long-tail`) của bộ dữ liệu **MovieLens**.
- Kiến trúc ứng dụng Web hiện đại tích hợp dịch vụ suy luận AI thời gian thực (`ReactJS + FastAPI + SQLAlchemy + PostgreSQL`), cơ chế điều phối gợi ý đa nhánh xử lý bài toán **Cold-start** và quản lý vòng đời mô hình (**Model Registry**).

---

## 8. Nơi áp dụng
- Các nền tảng tra cứu thông tin điện ảnh, đánh giá phim và cổng giải trí trực tuyến (VOD / Streaming Portals).
- Hệ thống gợi ý nội dung số cá nhân hóa (phim ảnh, video, âm nhạc, khóa học trực tuyến, thương mại điện tử) tại các doanh nghiệp công nghệ và startup.
- Làm học liệu thực hành trực quan về Hệ thống gợi ý (*Recommender Systems*) và phát triển ứng dụng Web tích hợp AI cho sinh viên ngành Công nghệ Thông tin.

---

## 9. Tính khả thi
- Website chạy trên máy cá nhân với Python, Node.js và PostgreSQL. Mở `run_web.bat` sau khi cấu hình theo [hướng dẫn cài đặt](../../README.md).
- **Tính dữ liệu (Rất cao):** Bộ dữ liệu **MovieLens** của GroupLens Research là dữ liệu thật, sạch, minh bạch, có sẵn mã ánh xạ `IMDb`/`TMDB` để hiển thị Poster và Trailer thực tế mà không cần thu thập thủ công.
- Các notebook tạo lại dữ liệu đã chia, mô hình và chỉ số từ MovieLens. Mỗi lần chạy có thư mục riêng.

---

## 10. Điểm mạnh của đề tài
- Có thể đối chiếu các bảng trong báo cáo với tệp kết quả, mô hình và giao diện quản trị.
- Người mới được gợi ý phim phổ biến và có thể nhận gợi ý theo lịch sử sau khi chấm phim.
- Item-KNN có thể nêu các phim tương tự mà người dùng đã chấm.
- Tách dữ liệu theo thời gian cho từng người dùng và kiểm tra các cặp trùng giữa ba tập.
