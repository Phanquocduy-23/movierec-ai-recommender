# Kịch bản quay video MovieRec

MovieRec • Phan Quốc Duy • 235019 • DH23TIN05

## Chuẩn bị trước khi quay

Đồ án cơ sở 2 của Phan Quốc Duy, lớp DH23TIN05. Chữ nghiêng ở trang 2–6 là lời thoại gợi ý. Nếu số liệu hoặc thứ tự phim thay đổi, đọc theo màn hình.

### Mở web  |  Dùng bản riêng để quay

Trong bản G4.3 đã cài, chạy **KIEM_TRA_DEMO.bat**, sau đó mở **run_web.bat**. Giữ hai cửa sổ web chạy. Vào `http://127.0.0.1:5173`. Nên dùng cửa sổ riêng tư để tách phiên đăng nhập. Thử ghi 10 giây ở 1920 × 1080, 30 hình/giây, rồi nghe lại tiếng.

### Hồ sơ  |  Xác nhận trạng thái trước khi ghi

Bấm **Đăng nhập** ở góc trên bên phải. Trong **Đăng nhập nhanh**, bấm một lần vào thẻ **Tài khoản mới (Cold-start)**. Kiểm tra mục **Đã chấm** hiện **Lịch sử đánh giá (0)** và **Muốn xem** hiện **Danh sách Muốn xem (0)**. Bấm **Đăng xuất** để trở về trang chủ. Nếu có dữ liệu tập thử, xem trang 7.

### Tài liệu  |  Mở sẵn hai tài liệu trong thư mục docs

Mở báo cáo sáu chương bằng hai thẻ, một thẻ ở trang PDF **74**, một thẻ ở **61**. Mở thêm **slide 13** để thay cho cảnh kiểm thử nếu chữ trong báo cáo nhỏ. Để thẻ MovieRec ở đầu. Khi quay nhiều thẻ, ghi cửa sổ trình duyệt hoặc ghi từng cảnh riêng.

### Khung hình  |  Giữ các đoạn chuyển cảnh gọn

Ẩn thông báo và thẻ cá nhân. Thẻ đăng nhập nhanh có hiện mật khẩu mẫu. Có thể cắt cảnh chọn thẻ, giữ lại tên tài khoản sau khi đăng nhập. Đợi áp phích và số liệu tải xong. Không mở trailer, tệp cấu hình hay cửa sổ lệnh trong video.

**Lưu ý**  Để đổi tài khoản, bấm Đăng xuất, bấm Đăng nhập rồi chọn thẻ mới. Khi vào lại Gợi ý AI, kiểm tra Top 10 phim vì trang mặc định mở Top 20 phim.

## 01   Từ khách đến tài khoản mới

00:00 - 01:30    /    Mở đầu bằng câu hỏi. Dùng cùng một phim và giữ nguyên chế độ tự động để thấy tác động của lượt chấm.

### 00:00 - 00:25  |  Trang chủ của khách

Bắt đầu từ đầu trang. Giữ logo **MovieRec** và thanh điều hướng trong khung hình. Cuộn đến một hàng phim, dừng hai giây rồi trở lên. Phim nổi bật có thể tự thay đổi.

> Em chào thầy Phúc. Em là Phan Quốc Duy, mã số sinh viên 235019, lớp DH23TIN05. Đề tài của em là xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng. Một lượt chấm phim sẽ thay đổi gợi ý ra sao?

### 00:25 - 00:55  |  Tìm Inception khi chưa đăng nhập

Bấm **Khám phá**. Trong **Khám phá kho phim**, giữ **Tất cả thể loại**. Nhập 2010 vào **Từ năm** và **Đến năm**. Gõ **Inception** ở ô **Tìm theo tên phim** trong bộ lọc, bấm **Lọc phim**. Mở kết quả duy nhất. Trỏ vào năm, thể loại và mục **Điểm cộng đồng MovieLens**.

> Em lọc theo tên và năm phát hành. Đây là Inception năm 2010. Điểm cộng đồng được tổng hợp từ các lượt đánh giá. Ở mục Điểm của bạn, em vẫn chưa chấm phim này.

### 00:55 - 01:30  |  Ghi lại mốc khi tài khoản chưa chấm

Bấm **Đăng nhập** ở góc trên bên phải rồi chọn **Tài khoản mới (Cold-start)**. Từ trang chủ, bấm **Gợi ý AI**. Đổi **Top 20 phim** thành **Top 10 phim**. Trỏ vào dòng **Đã chấm: 0 phim**, rồi bấm **Ẩn chấm nhanh**. Giữ **Tự động điều phối**. Trỏ vào **Popularity WR**, **Dự phòng** và hai phim đầu.

> Tài khoản demo_new chưa có lịch sử đánh giá. Hệ thống dùng điểm phổ biến có trọng số để gợi ý ban đầu. Em giữ danh sách mười phim này làm mốc rồi quay lại chấm Inception.

**Lưu ý**  Trong lần tập, hai phim đầu là The Shawshank Redemption và A Streetcar Named Desire. Nếu thứ tự khác, đọc tên đang hiện. Ô Tìm phim cạnh Ctrl K là ô tìm nhanh riêng.

## 02   Chấm điểm và nhận gợi ý

01:30 - 03:30    /    Theo dõi một phim từ lúc lưu vào danh sách đến lúc kiểm tra đề xuất mới.

### 01:30 - 01:55  |  Thử danh sách muốn xem

Vào **Khám phá**, tìm Inception bằng tên, bấm **Lọc phim** rồi mở phim. Bấm **Thêm vào muốn xem**. Khi nút đổi thành **Đã lưu muốn xem**, mở **Muốn xem**. Trỏ vào **Danh sách Muốn xem (1)**, bấm **Bỏ lưu** bên phải dòng phim rồi chờ số (0). Bấm **Quay lại** của trình duyệt một lần để về chi tiết.

> Em có thể lưu một phim để xem sau. Danh sách đã trở về trống và em vẫn chưa chấm điểm.

### 01:55 - 02:35  |  Sửa điểm rồi lưu bình luận

Ở hàng sao phía trên, bấm nửa phải sao 4, nửa trái sao 3 rồi nửa phải sao 5. Sau mỗi lần bấm, rời chuột khỏi hàng sao và chờ **Đã lưu đánh giá** lần lượt hiện **4**, **2.5**, **5**. Cuộn đến **Viết đánh giá & bình luận**. Kiểm tra điểm kèm là **5.0**. Gõ “Bối cảnh giấc mơ và nhịp dựng khiến em muốn xem lại.” Bấm **Lưu cập nhật**.

> Em sửa điểm từ bốn xuống hai sao rưỡi. Sau đó em chọn năm sao để thử gợi ý và ghi thêm cảm nhận về phim.

### 02:35 - 02:55  |  Kiểm tra đúng một đánh giá

Khi tiêu đề đổi thành **Cập nhật bình luận của bạn**, mở **Đã chấm**. Trỏ vào **Lịch sử đánh giá (1)**, dòng Inception, câu nhận xét và **5.0**.

> Đây vẫn là một đánh giá. Hệ thống giữ điểm mới nhất và bình luận em vừa nhập.

### 02:55 - 03:30  |  Đọc lý do gợi ý trên thẻ phim

Mở **Gợi ý AI**, chọn **Top 10 phim** và bấm **Ẩn chấm nhanh** nếu đang mở. Chỉ **Item-based KNN** và lý do ngay trên danh sách. Trỏ vào dòng **KNN · 5.00** dưới tên phim đầu, rồi cuộn qua đủ mười tựa phim.

> Hồ sơ mới chưa có trong SVD. Hệ thống dùng Item-KNN để tính gợi ý ngay. Ở đây, hệ thống gợi ý Saving Private Ryan vì phim này tương tự Inception. Em đã chấm Inception nên phim đó chỉ xuất hiện trong lời giải thích.

**Lưu ý**  Hai phim đầu khi tập là Saving Private Ryan và The Matrix. Số 4.2 trên ảnh là điểm cộng đồng. Dòng KNN · 5.00 dưới thẻ là điểm dự đoán. Inception vẫn xuất hiện trong câu giải thích.

## 03   So sánh các danh sách

03:30 - 04:50    /    Giữ nguyên điểm của hai hồ sơ mẫu. Thay đổi lịch sử có thể khiến chế độ tự động chuyển sang Item-KNN.

### 03:30 - 03:55  |  Mở hồ sơ hành động

Bấm **Đăng xuất**, **Đăng nhập**, chọn **Fan Hành Động / Sci-Fi**. Mở **Gợi ý AI**, chọn **Top 10 phim** và giữ **Tự động điều phối**. Chỉ **@demo_action**, **20 phim**, điểm trung bình **4.10** và **Biased SVD (Main)**. Dừng ở hai tựa phim đầu.

> Hồ sơ hành động có hai mươi lượt chấm khi huấn luyện. Hệ thống dùng SVD để dự đoán sở thích. Ở đây The Shawshank Redemption đứng đầu, còn Lawrence of Arabia đứng thứ hai.

### 03:55 - 04:25  |  Một người xem, ba phương pháp

Bấm **Đối sánh 3 mô hình**. Trỏ lần lượt ba cột **Phân rã ma trận SVD**, **Item-based KNN** và **Độ phổ biến**. Đọc hai chỉ số phía trên. Bấm **Đang bật: Đối sánh 3 mô hình** để tắt. Nếu đủ thời gian, bấm **Xuất gợi ý (CSV)** ngay khi vẫn ở tài khoản hành động.

> Em đang giữ nguyên một tài khoản và thay đổi phương pháp. Trong lần này, SVD và KNN có một phim chung. Bốn trong mười phim SVD đề xuất nằm ngoài danh sách phổ biến.

### 04:25 - 04:50  |  Hai người xem, cùng một phương pháp

Bấm **Đăng xuất**, **Đăng nhập** rồi chọn **Fan Tình Cảm / Drama**. Vào **Gợi ý AI**, đổi về **Top 10 phim**. Chỉ **@demo_romance**, **18 phim**, trung bình **3.94** và nhãn SVD. Trỏ vào **Lawrence of Arabia** ở vị trí đầu.

> Bây giờ em giữ nguyên SVD và thay đổi người xem. Với hồ sơ tình cảm, Lawrence of Arabia lên vị trí thứ nhất. Hai người vẫn có thể thích cùng một phim nhưng thứ tự ưu tiên khác nhau.

**Lưu ý**  Phân biệt hai phép so sánh. SVD và KNN của demo_action trùng 1 phim. Hai danh sách SVD của hai tài khoản trùng 6 phim khi đối chiếu đủ Top 10. Chỉ số trên giao diện so sánh các thuật toán của cùng một người.

## 04   Quản trị và thực nghiệm

04:50 - 05:55    /    Phân biệt dữ liệu hiện tại của website, dữ liệu mô hình đã học và dữ liệu đánh giá ngoại tuyến của Chương 5.

### 04:50 - 05:08  |  Thống kê và xuất báo cáo phim

Bấm **Đăng xuất**, **Đăng nhập**, chọn **Quản trị viên (Admin)** rồi **Quản trị**. Ở **Thống kê**, chỉ số lượt chấm và bấm **Xuất báo cáo phim (CSV)**. Cuộn đến **Top 3 phim theo thể loại**, chọn **Action** và chỉ **Tỷ lệ dự phòng AI**.

> Điểm vừa chấm nâng số đánh giá web từ 38 lên 39. Đây là ba phim hành động có điểm cao nhất. Tỷ lệ dự phòng được tính trên các lượt gợi ý đã ghi nhận.

### 05:08 - 05:20  |  Xem phiên bản đang phục vụ

Bấm **Huấn luyện & mô hình**. Tìm bảng **Các phiên bản mô hình (Model Registry)** bên dưới biểu mẫu. Trỏ vào **Đang hoạt động** và cột **Dữ liệu fit**. Giữ nguyên cấu hình, tránh bấm **Bắt đầu huấn luyện nền**.

> Đây là phiên bản đang phục vụ website. Mô hình đã học 100.874 lượt đánh giá trước khi em chấm Inception.

### 05:20 - 05:55  |  Mở kết quả Chương 5

Bấm **Kết quả thực nghiệm**. Ở **Chọn lần chạy (run_id)** giữ hoặc chọn **20261128-225013 (Chương 5)**. Tại **Kết quả trên tập kiểm tra**, chỉ dòng **Biased SVD (Main)** ở cuối, sau đó dòng **User-based KNN**. Cuộn qua bảng trước và sau tối ưu, **Kiểm định chéo 3 phần** và **Biểu đồ thực nghiệm**. Trở lên bảng đầu trước khi đổi thẻ.

> Trên tập kiểm tra MovieLens, SVD có sai số thấp nhất với RMSE 0,8721 và MAE 0,6710. User-based KNN đạt Precision tại mười là 5,52% và Recall tại mười là 6,89%, cao nhất trong bốn phương pháp. Kết quả dự đoán điểm và xếp hạng có thể khác nhau.

**Lưu ý**  Nếu thầy hỏi, 100.874 bằng 100.836 cộng 38. Có 9.724 phim tham gia huấn luyện trong kho 9.742 phim. Mã phiên bản web thay đổi theo lần cài. Mã thực nghiệm Chương 5 vẫn là 20261128-225013.

## 05   Giải thích kết quả và kết thúc

05:55 - 07:00    /    Các số trang dưới đây là số nhập vào trình đọc PDF. Số in trong báo cáo nằm trong ngoặc.

### 05:55 - 06:10  |  Chỉ hai con số 438 và 374

Chuyển sang PDF báo cáo sáu chương, trang **74** (62). Chỉ ô **438** ở cuối dòng **Biased SVD** của Bảng 5.12. Sang trang **75** (63). Trỏ vào đoạn **ngay dưới Bảng 5.13** có số **374 (85,39%)**.

> Trong 438 lượt SVD dự đoán lệch trên hai sao, 374 lượt thuộc nhóm người xem chấm từ nửa sao đến hai sao.

### 06:10 - 06:25  |  Giải thích một dự đoán đúng nhưng xếp thấp

Sang trang **76** (64). Phóng **Bảng 5.15**, trỏ dòng cuối **Bonnie and Clyde (1967)**. Đi từ cột điểm thật sang dự đoán và cuối cùng là hạng. Số 333 nằm trong đoạn giải thích dưới bảng.

> Với người dùng 43, SVD dự đoán đúng năm sao. Có 333 phim cùng đạt mức này. Sau khi sắp thứ tự, phim đứng hạng 43 nên nằm ngoài Top 10.

### 06:25 - 06:45  |  Liên hệ với thao tác sửa điểm

Chuyển sang thẻ báo cáo ở trang **61** (49). Chỉ **26/26** ở Bảng 5.5 và câu nói về 5 ca JavaScript đầu trang. Sang trang **63** (51), chỉ **TC07** đầu Bảng 5.7. Muốn trình bày cả hai kết quả cùng lúc, dùng **slide 13**.

> Trên PostgreSQL 17.11, cả 26 ca Python đều đạt. Năm ca JavaScript cũng đạt. Đoạn sửa điểm từ bốn xuống hai sao rưỡi minh họa một phần của TC07.

### 06:45 - 07:00  |  Trở về MovieRec

Quay lại thẻ **Kết quả thực nghiệm**. Để yên con trỏ tại bảng đầu. Chờ hai giây sau lời cảm ơn rồi dừng ghi.

> Một lượt chấm đã giúp hệ thống chuyển từ phim phổ biến sang gợi ý theo sở thích. Em muốn bổ sung thông tin nội dung cho những phim mới còn ít lượt chấm. Em cảm ơn thầy.

**Lưu ý**  Bảng 5.13 có cột sai số trên 1 sao. Con số 374 của nhóm sai trên 2 sao nằm trong đoạn văn sau bảng. Bước chấm 5 sao dùng để minh họa Item-KNN.

## Sau khi tập và trước khi nộp

Chỉ đặt lại những thao tác vừa thực hiện trên tài khoản thử. Giữ nguyên các hồ sơ đã được huấn luyện.

### Quay lại  |  Đưa tài khoản thử về mốc ban đầu

Đăng xuất khỏi admin. Chọn **Đăng nhập**, **Tài khoản mới (Cold-start)** rồi **Đã chấm**. Nếu đúng dòng Inception bạn vừa tập, bấm **Xóa** ở bên phải và xác nhận **Xóa đánh giá này?**. Thao tác này bỏ cả điểm lẫn bình luận. Trong **Muốn xem**, bấm **Bỏ lưu** nếu phim vẫn còn. Kiểm tra hai danh sách đều bằng 0 và **Gợi ý AI** trở về **Popularity WR**. Đăng xuất trước khi quay lại.

### Nếu lệch  |  Kiểm tra đúng nhánh và đúng tài khoản

Kiểm tra tên tài khoản, **Tự động điều phối**, **Top 10 phim** và bộ lọc thể loại. Nếu nút hiện **Chấm nhanh theo thể loại**, khung chấm nhanh đã thu gọn. Hồ sơ hành động hoặc tình cảm đã sửa điểm có thể chuyển sang KNN. Khi đó, dùng bản demo mới nếu cần quay đúng dữ liệu ban đầu.

### Tệp tải  |  Phân biệt hai tệp CSV

Khi đang xem SVD của demo_action, **Xuất gợi ý (CSV)** tải `goi_y_ai_svd.csv`. Tại **Quản trị**, **Xuất báo cáo phim (CSV)** tải `movies_report.csv`. Trình duyệt có thể thêm số vào tên tệp. Không cần chuyển sang Excel khi quay. Nếu thiếu áp phích, tập trung vào tựa phim và lý do gợi ý.

### Nộp bài  |  Kiểm tra hình, tiếng và quyền xem

Gợi ý tên video `08_235019_PhanQuocDuy_Demo_G43.mp4`. Nghe lại giọng nói, kiểm tra chữ ở các bảng và ba nhãn thuật toán. Nếu gửi qua Drive, thử mở bằng tài khoản có quyền xem. Gửi kèm hướng dẫn cài đặt theo yêu cầu của thầy.

**Lưu ý**  Kết thúc buổi quay, đăng xuất và dừng từng cửa sổ web bằng Ctrl+C. Chạy DUNG_CSDL_DEMO.bat để dừng PostgreSQL của bản demo. Dữ liệu vẫn được giữ cho lần sau.
