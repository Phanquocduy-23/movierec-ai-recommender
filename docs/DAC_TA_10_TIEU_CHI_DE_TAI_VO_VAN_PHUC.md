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

## 3. Yêu cầu chi tiết của đề tài (20 yêu cầu — Đã hoàn thành 20/20 trong đồ án)
1. **Khảo sát & phân tích yêu cầu:** Khảo sát các nền tảng tra cứu/xem phim trực tuyến và phân tích bài toán gợi ý phim cá nhân hóa cho 3 tác nhân (Khách truy cập, Người dùng, Quản trị viên).
2. **Thiết kế kiến trúc tổng thể:** Thiết kế kiến trúc 3 tầng (*ReactJS Frontend – FastAPI Backend & RecSys AI Service – PostgreSQL Database*).
3. **Thiết kế Cơ sở dữ liệu quan hệ:** Thiết kế và chuẩn hóa 14 bảng CSDL đạt chuẩn 3NF (theo quy trình `CDM` $\rightarrow$ `LDM` $\rightarrow$ `PDM` & `Alembic Migration`), tách biệt dữ liệu MovieLens gốc (`ml:<id>`) và tài khoản thực trên web (`web:<id>`).
4. **Xây dựng hệ thống xác thực & phân quyền:** Đăng ký, đăng nhập xác thực bằng token **JWT**, băm mật khẩu một chiều bằng **Bcrypt**, phân quyền theo vai trò người dùng (`user`) và quản trị viên (`admin`).
5. **Quản lý danh mục phim & thể loại (CRUD):** Cho phép Quản trị viên thêm, sửa, ẩn an toàn bộ phim và quản lý 20 thể loại phim chuẩn.
6. **Quản lý tài khoản người dùng (Form Master–Detail):** Quản lý danh sách người dùng kết hợp tra cứu chi tiết lịch sử chấm điểm và danh sách muốn xem trên cùng giao diện Chính – Phụ.
7. **Tìm kiếm, lọc đa tiêu chí & bảng xếp hạng:** Tìm kiếm nhanh tức thời (`Ctrl + K`), lọc theo thể loại, khoảng năm phát hành, số lượt đánh giá tối thiểu và bảng xếp hạng Trọng số Bayes động (`/leaderboard`).
8. **Xem chi tiết phim & Phòng chiếu đa Server:** Hiển thị thông tin đạo diễn, diễn viên, tóm tắt, điểm IMDb, xem Trailer/Phòng chiếu 3 Server (hỗ trợ chế độ Tắt đèn rạp phim) và biểu đồ phân bố điểm cộng đồng.
9. **Thu thập đánh giá & bình luận cộng đồng:** Cho phép người dùng chấm/sửa/xóa điểm ($0.5 - 5.0$ sao, bước $0.5$), viết bình luận cảm nhận (có tính năng làm mờ chống Spoiler và vinh danh Fan cứng).
10. **Quản lý danh sách phim muốn xem (Watchlist) & lịch sử cá nhân:** Lưu phim muốn xem kèm ghi chú, theo dõi lịch sử đã xem, thống kê gu điện ảnh cá nhân và sao lưu/khôi phục dữ liệu bằng tệp `.JSON`.
11. **Chuẩn hóa & tiền xử lý dữ liệu MovieLens:** Kiểm tra mã băm toàn vẹn `SHA-256`, làm sạch `100.836` lượt đánh giá trên `9.742` bộ phim và chia tập dữ liệu theo thời gian từng người dùng (`70% Train / 15% Validation / 15% Test`).
12. **Xây dựng mô hình gợi ý theo độ phổ biến (Popularity Baseline):** Cài đặt công thức Trọng số Bayes kiểu IMDb ($\text{WR}$) làm mốc đối sánh thực nghiệm và phục vụ khách vãng lai chưa có lịch sử chấm điểm.
13. **Xây dựng mô hình Lọc cộng tác theo phim (Item-based KNN):** Áp dụng độ tương đồng **Adjusted Cosine** (chuẩn hóa độ lệch trung bình người dùng) với `Scikit-learn`, hỗ trợ gợi ý tức thời cho tài khoản mới chấm điểm và sinh lời giải thích *"Vì bạn thích..."*.
14. **Xây dựng mô hình Phân rã ma trận SVD:** Huấn luyện không gian nhân tố tiềm ẩn bằng `Scikit-surprise` (`SVD`) để dự đoán điểm và xếp hạng chính xác trên ma trận đánh giá có độ thưa `98.30%`.
15. **Huấn luyện, tinh chỉnh siêu tham số & đánh giá mô hình AI:** Thực hiện Grid Search trên tập Validation và đo lường độc lập trên tập Test bằng `RMSE`, `MAE`, `Precision@10`, `Recall@10` và `Catalog Coverage`.
16. **Tích hợp bộ điều phối gợi ý 3 nhánh & Phòng thí nghiệm đối sánh:** Tự động điều phối giữa `Popularity` $\rightarrow$ `Item-based KNN` $\rightarrow$ `SVD`; cung cấp màn hình đối sánh trực tiếp 3 mô hình song song và công cụ đối chiếu AI giữa 2 bộ phim (*Double Feature*).
17. **Quản lý vòng đời mô hình & huấn luyện nền:** Cho phép Quản trị viên kích hoạt huấn luyện lại mô hình bất đồng bộ (`BackgroundTasks`), tự động kiểm định đầu ra (`validate_bundle`) và hỗ trợ khôi phục (**Rollback**) phiên bản mô hình.
18. **Trực quan hóa dữ liệu & Dashboard thống kê:** Vẽ biểu đồ thực nghiệm bằng `Matplotlib` và hiển thị biểu đồ thống kê hệ thống, biểu đồ phân tích gu cá nhân trên giao diện Web.
19. **Ghi log hoạt động AI & xuất báo cáo (Report CSV):** Lưu nhật ký phục vụ gợi ý thời gian thực (`recommendation_events`), kiểm duyệt bình luận và xuất báo cáo CSV (danh mục phim, lịch sử đánh giá, danh sách gợi ý AI).
20. **Kiểm thử chức năng & đề xuất hướng mở rộng:** Kiểm thử theo phân vùng tương đương, phân tích giá trị biên và bộ **18/18 kịch bản kiểm thử tự động `pytest`**; đề xuất hướng kết hợp Content-based Filtering.

---

## 4. Công cụ – công nghệ sử dụng
- **Frontend:** `ReactJS 18` (Vite), `HTML5`, `CSS3`, `JavaScript (ES6+)`
- **Backend:** `Python`, `FastAPI`; giao tiếp qua `RESTful API` (JSON)
- **Cơ sở dữ liệu & ORM:** `PostgreSQL` (hỗ trợ `SQLite` chạy thử nhanh), `SQLAlchemy 2.0 ORM`, `Alembic Migration`
- **Bảo mật & Phân quyền:** Xác thực bằng token `JWT (HS256)`, băm mật khẩu `Bcrypt`, phân quyền theo vai trò (`Role-Based Access Control`: `user` / `admin`)
- **AI & Xử lý dữ liệu:** `Pandas`, `NumPy`, `SciPy`, `Scikit-learn` (`NearestNeighbors`), `Scikit-surprise` (`SVD`)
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
- **Phạm vi dữ liệu:** Sử dụng bộ dữ liệu chuẩn **MovieLens (`ml-latest-small`)** gồm `100.836` lượt đánh giá của `610` người dùng trên `9.742` bộ phim thuộc `20` thể loại; định danh tài khoản đăng ký trên website (`web:<id>`) được quản lý tách biệt hoàn toàn với người dùng trong dữ liệu nghiên cứu (`ml:<id>`).
- **Phạm vi đánh giá:** Đánh giá sai số dự đoán điểm (`RMSE`, `MAE`) và chất lượng danh sách gợi ý Top-10 (`Precision@10`, `Recall@10`, `Coverage`) trên tập kiểm tra độc lập chia theo thời gian.

---

## 7. Đối tượng nghiên cứu
- Các thuật toán Lọc cộng tác dựa trên đánh giá người dùng: **Lọc cộng tác theo phim sử dụng KNN (`Item-based Collaborative Filtering` với độ tương đồng Adjusted Cosine)**, **Phân rã ma trận (`Matrix Factorization — SVD`)**, và phương pháp xếp hạng theo độ phổ biến có trọng số (**Bayesian Popularity**).
- Cấu trúc dữ liệu, phân phối điểm và tính chất độ thưa (`98.30%`), phân phối đuôi dài (`Long-tail`) của bộ dữ liệu **MovieLens**.
- Kiến trúc ứng dụng Web hiện đại tích hợp dịch vụ suy luận AI thời gian thực (`ReactJS + FastAPI + SQLAlchemy + PostgreSQL`), cơ chế điều phối gợi ý đa nhánh xử lý bài toán **Cold-start** và quản lý vòng đời mô hình (**Model Registry**).

---

## 8. Nơi áp dụng
- Các nền tảng tra cứu thông tin điện ảnh, đánh giá phim và cổng giải trí trực tuyến (VOD / Streaming Portals).
- Hệ thống gợi ý nội dung số cá nhân hóa (phim ảnh, video, âm nhạc, khóa học trực tuyến, thương mại điện tử) tại các doanh nghiệp công nghệ và startup.
- Làm học liệu thực hành trực quan về Hệ thống gợi ý (*Recommender Systems*) và phát triển ứng dụng Web tích hợp AI cho sinh viên ngành Công nghệ Thông tin.

---

## 9. Tính khả thi
- **Tính kỹ thuật (Rất cao):** Các công nghệ sử dụng (`ReactJS`, `FastAPI`, `PostgreSQL`, `SQLAlchemy`, `Scikit-learn`, `Scikit-surprise`) đều là chuẩn công nghiệp mã nguồn mở, ổn định, tài liệu phong phú và tương thích tốt.
- **Tính dữ liệu (Rất cao):** Bộ dữ liệu **MovieLens** của GroupLens Research là dữ liệu thật, sạch, minh bạch, có sẵn mã ánh xạ `IMDb`/`TMDB` để hiển thị Poster và Trailer thực tế mà không cần thu thập thủ công.
- **Tính triển khai & kiểm chứng (Đã hoàn thiện 100%):** Hệ thống đã được xây dựng hoàn chỉnh cả thực nghiệm AI lẫn ứng dụng Web, thời gian phản hồi gợi ý $< 100\text{ ms}$ trên máy tính cá nhân và vượt qua **18/18 kịch bản kiểm thử tự động `pytest`**.

---

## 10. Điểm mạnh của đề tài
- ✔ **Kết hợp trọn vẹn Web Full-Stack + AI + Khoa học Dữ liệu:** Không chỉ dừng ở chạy notebook thực nghiệm mà đóng gói thành sản phẩm Web hoàn chỉnh có phân quyền, quản trị mô hình, huấn luyện nền và khôi phục phiên bản (**Rollback**).
- ✔ **Giải quyết triệt để bài toán thực tế (Cold-Start & Real-time Update):** Nhờ kiến trúc điều phối 3 nhánh (`Popularity` $\rightarrow$ `Item-based KNN` $\rightarrow$ `SVD`), người dùng mới vừa chấm điểm trên web nhận được ngay gợi ý cá nhân hóa tức thời mà không phải chờ huấn luyện lại mô hình SVD.
- ✔ **AI có khả năng giải thích (Explainable AI):** Mỗi bộ phim gợi ý đều đi kèm lý do minh bạch (*"Vì bạn đã thích bộ phim X, Y"*) và công cụ **Phòng thí nghiệm đối sánh 3 mô hình song song** trực tiếp trên giao diện.
- ✔ **Độ tin cậy & tính tái lập khoa học cao:** Chia tập dữ liệu theo đúng trình tự thời gian của từng người dùng (chống rò rỉ dữ liệu tương lai), kiểm tra mã băm `SHA-256` và tự động hóa kiểm thử `18/18 test cases`.
