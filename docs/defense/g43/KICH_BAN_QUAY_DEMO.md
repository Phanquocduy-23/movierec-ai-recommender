# Kịch bản quay video MovieRec

MovieRec • Phan Quốc Duy • 235019 • DH23TIN05

## Trước khi bấm quay

Kịch bản 7 phút cho Đồ án cơ sở 2 của Phan Quốc Duy. Mỗi cảnh có thao tác và lời thoại gợi ý in nghiêng. Chỉ đọc lời thoại khi màn hình đã hiện đúng kết quả.

### Chuẩn bị  |  Mở sẵn các màn hình cần dùng

Trong thư mục vừa cài, chạy **KIEM_TRA_DEMO.bat** và **run_web.bat**. Mở trang chủ ở `http://127.0.0.1:5173`. Mở bản PDF báo cáo sáu chương ở trang 61, 74 và 76 theo số trang của trình đọc PDF. Có thể dùng ba thẻ riêng. Mở sẵn slide 13 để dự phòng. Cả hai tài liệu nằm trong thư mục docs.

### Hồ sơ  |  Chọn đúng trạng thái ban đầu

Trong cửa sổ riêng tư, đăng nhập nhanh bằng **Tài khoản mới (Cold-start)**. Vào **Đã chấm** và **Muốn xem** để kiểm tra hai danh sách trống. Đăng xuất. Giữ nguyên điểm của demo_action và demo_romance. Nếu đã tập thử, xem trang cuối để đưa tài khoản mẫu về trạng thái đầu.

### Ghi hình  |  Chỉ ghi phần trình duyệt cần trình bày

Đặt cửa sổ ngang 16:9, ưu tiên 1920 × 1080, 30 khung hình/giây. Phóng trang đủ đọc, bật micro, tắt thông báo và ẩn thanh dấu trang. Quay thử 10 giây rồi nghe lại. Không mở tệp .env, thư cá nhân hoặc phát trailer.

### Bắt đầu  |  Chuẩn bị điểm cắt

Để trang chủ ở đầu trang. Đóng các thẻ không dùng, kiểm tra con trỏ thấy rõ. Ghi từng đoạn nếu cần. Sau mỗi thao tác, dừng khoảng hai giây để thầy đọc kết quả. Khi chuyển tài khoản, có thể cắt đoạn nhập mật khẩu.

**Lưu ý**  Mục tiêu của video là cho thấy cùng một hệ thống chuyển từ phim phổ biến sang Item-KNN sau khi chấm điểm, rồi dùng SVD với hai hồ sơ đã được huấn luyện.

## 01   Từ khách đến tài khoản mới

00:00 - 01:30    /    Mở đầu bằng một câu hỏi cụ thể và giữ nguyên bộ lọc khi so sánh kết quả.

### 00:00 - 00:25  |  Giới thiệu trên trang chủ

Bắt đầu ghi hình. Để tên MovieRec và thanh điều hướng trong khung hình. Cuộn chậm qua một hàng phim, sau đó trở lại đầu trang.

> Em chào thầy Phúc. Em là Phan Quốc Duy, mã số sinh viên 235019, lớp DH23TIN05. Đồ án của em xây dựng website gợi ý phim cá nhân hóa bằng lọc cộng tác dựa trên đánh giá người dùng. Em sẽ thử xem một lượt chấm phim làm thay đổi gợi ý như thế nào.

### 00:25 - 00:55  |  Tìm và mở phim khi chưa đăng nhập

Chọn **Khám phá**. Để **Tất cả thể loại**, nhập 2010 ở cả hai ô năm, sau đó gõ **Inception**. Bấm **Lọc phim**, mở Inception (2010). Chỉ tên, năm, thể loại và khu vực chấm điểm.

> Khách có thể tìm phim theo tên và năm phát hành. Ở trang chi tiết, em xem được thông tin của phim và đánh giá cộng đồng. Để lưu lựa chọn và xây dựng hồ sơ sở thích, em cần đăng nhập.

### 00:55 - 01:30  |  Ghi lại danh sách khi chưa có điểm

Bấm **Đăng nhập**, chọn **Tài khoản mới (Cold-start)**. Mở **Gợi ý AI**, chọn **Top 10 phim** và giữ **Tự động điều phối**. Nếu khung chấm nhanh chiếm chỗ, bấm **Ẩn chấm nhanh**. Chỉ nhãn **Popularity WR** và hai phim đầu.

> Tài khoản demo_new chưa chấm phim nào. Hệ thống chưa có đủ thông tin về gu cá nhân nên dùng xếp hạng theo độ phổ biến có trọng số. Em giữ danh sách này làm mốc để so sánh sau khi chấm.

**Lưu ý**  Trong lần chạy thử, hai phim đầu là The Shawshank Redemption và A Streetcar Named Desire. Đọc tên phim thực tế trên màn hình. Nếu hồ sơ đã có điểm, xem trang cuối trước khi quay.

## 02   Chấm điểm và nhận gợi ý

01:30 - 03:30    /    Dùng cùng một phim để chứng minh việc lưu, sửa điểm và thay đổi phương pháp gợi ý.

### 01:30 - 01:55  |  Thêm và bỏ lưu một phim

Tìm lại **Inception (2010)** trong **Khám phá**. Mở chi tiết, chọn **Thêm vào muốn xem**. Vào **Muốn xem**, trỏ vào phim, bấm **Bỏ lưu** rồi mở lại phim qua **Khám phá**.

> Em có thể đánh dấu phim để xem sau. Việc lưu vào danh sách này chưa tạo điểm đánh giá. Bây giờ em sẽ chấm điểm để hệ thống có dữ liệu sở thích.

### 01:55 - 02:35  |  Sửa điểm và ghi bình luận

Ở hàng sao trên đầu trang, nhấp nửa phải sao thứ tư để chấm **4,0**. Chờ lưu. Chọn nửa trái sao thứ ba để sửa thành **2,5**. Chờ lưu rồi chọn nửa phải sao thứ năm để đặt **5,0**. Cuộn đến ô bình luận, gõ “Bối cảnh giấc mơ và nhịp dựng khiến em muốn xem lại.” Bấm **Lưu cập nhật**.

> Mỗi bước chấm là nửa sao. Khi em sửa từ bốn xuống hai sao rưỡi rồi lên năm sao, hệ thống cập nhật cùng một đánh giá. Em có thể ghi thêm nhận xét cho phim này.

### 02:35 - 02:55  |  Kiểm tra điểm sau khi sửa

Chọn **Đã chấm**. Dừng ở dòng Inception với điểm cuối 5,0. Quay lại chi tiết nếu muốn chỉ bình luận đã lưu.

> Danh sách chỉ có một dòng Inception với điểm mới nhất. Đây là cách em kiểm tra hệ thống không đếm trùng mỗi lần người dùng đổi ý.

### 02:55 - 03:30  |  So sánh trước và sau khi chấm

Mở **Gợi ý AI**, chọn lại **Top 10 phim** ở chế độ tự động. Chỉ nhãn **Item-based KNN**, lý do và các phim đầu. Kiểm tra danh sách không còn Inception.

> Với hồ sơ vừa thay đổi, hệ thống dùng độ tương đồng giữa các phim để tính gợi ý ngay. Phim em vừa chấm được loại khỏi danh sách. Em không phải chờ huấn luyện lại SVD.

**Lưu ý**  Sau khi chấm Inception 5 sao, hai phim đầu trong lần thử là Saving Private Ryan và The Matrix. Kiểm tra nhãn Item-based KNN và việc loại Inception, dù thứ tự phim có thay đổi.

## 03   Hai người xem, hai danh sách

03:30 - 05:20    /    Với hai tài khoản mẫu, chỉ quan sát kết quả. Việc sửa điểm có thể khiến hệ thống chuyển sang Item-KNN.

### 03:30 - 03:55  |  Mở hồ sơ yêu thích phim hành động

Bấm **Đăng xuất**, **Đăng nhập** rồi **Fan Hành Động / Sci-Fi**. Chọn **Gợi ý AI** và **Top 10 phim**. Chỉ số phim đã chấm, nhãn **Biased SVD (Main)** và hai tựa phim đầu tiên.

> Tài khoản demo_action có hai mươi lượt chấm. Mô hình đã học lịch sử của tài khoản này nên chế độ tự động sử dụng SVD. Em ghi lại hai tựa phim đầu để đối chiếu.

### 03:55 - 04:25  |  Đối sánh ba cách gợi ý trên cùng hồ sơ

Bấm **Đối sánh 3 mô hình**. Chỉ lần lượt ba cột SVD, Item-based KNN và độ phổ biến. Đọc số phim trùng giữa SVD và KNN ngay trên màn hình. Tắt đối sánh, bấm **Xuất gợi ý (CSV)** nếu muốn minh họa tải kết quả.

> Ba danh sách này dùng cùng tài khoản. SVD học các đặc điểm ẩn từ ma trận điểm. Item-KNN tìm các phim có mẫu đánh giá tương đồng. Danh sách phổ biến giúp em so sánh với trường hợp không cá nhân hóa.

### 04:25 - 04:50  |  Đổi sang hồ sơ yêu thích phim tình cảm

Đăng xuất rồi chọn **Fan Tình Cảm / Drama**. Mở **Gợi ý AI**, chọn **Top 10 phim**. Chỉ 18 lượt chấm ban đầu, tên mô hình và một phim có vị trí khác tài khoản trước.

> Đây là tài khoản demo_romance. Cùng dùng SVD nhưng lịch sử chấm khác nhau nên thứ tự gợi ý có thể thay đổi. Hai tài khoản vẫn có thể cùng thích một số phim.

### 04:50 - 05:20  |  Kiểm tra vai trò quản trị

Đăng xuất, chọn **Quản trị viên (Admin)**. Vào **Quản trị**, mở **Thống kê**. Trỏ vào số lượt đánh giá theo nguồn. Sau một lượt chấm mới, số lượt chấm trên web có thể tăng từ 38 lên 39. Bấm **Xuất báo cáo phim (CSV)** rồi mở **Huấn luyện & mô hình**. Chỉ dòng **Đang hoạt động**.

> Quản trị viên có thể theo dõi dữ liệu và xuất danh mục phim. Phần quản lý mô hình cho biết phiên bản nào đang phục vụ người xem. Em giữ phiên bản hiện tại để kết quả trình diễn ổn định.

**Lưu ý**  Hai hồ sơ SVD có 6 phim chung trong Top 10 khi thử. Lawrence of Arabia đứng thứ 2 với demo_action và thứ 1 với demo_romance. Chỉ nêu số phim chung khi đã đối chiếu đủ hai danh sách.

## 04   Kết quả và kiểm thử

05:20 - 07:00    /    Đối chiếu đúng lần thực nghiệm trong báo cáo, sau đó quay lại câu hỏi đặt ra ở đầu video.

### 05:20 - 05:55  |  Mở đúng lần thực nghiệm của Chương 5

Chọn **Kết quả thực nghiệm**. Ở **Chọn lần chạy**, chọn `20261128-225013` có chữ **Chương 5**. Chỉ hai dòng Biased SVD và User-KNN. Cuộn qua bảng trước và sau tối ưu, kiểm định chéo 3 phần và biểu đồ.

> Trên MovieLens, SVD có sai số dự đoán thấp nhất với RMSE 0,8721 và MAE 0,6710. User-KNN dẫn đầu về xếp hạng, với Precision tại mười là 5,52% và Recall tại mười là 6,89%. User-KNN được dùng để đối chứng trong thực nghiệm.

### 05:55 - 06:25  |  Giải thích một dự đoán đúng nhưng xếp thấp

Mở báo cáo PDF, nhập trang **74** để thấy Bảng 5.12. Sang trang **75** trỏ nhóm 0,5 đến 2 sao. Ở trang **76**, phóng Bảng 5.15 và chỉ dòng người dùng 43, phim Bonnie and Clyde.

> Trong 438 lượt SVD dự đoán lệch trên hai sao, 374 lượt thuộc nhóm người xem chấm thấp. Một ví dụ khác là Bonnie and Clyde. SVD dự đoán đúng năm sao nhưng có 333 phim cùng đạt mức này, nên phim đứng thứ 43 và nằm ngoài Top 10.

### 06:25 - 06:45  |  Đưa minh chứng kiểm thử lên màn hình

Chuyển đến trang tệp **61** của báo cáo. Chỉ kết quả hai bộ kiểm thử. Mở tiếp trang **63**, chỉ TC07 hoặc TC10 và liên hệ với cảnh đã quay. Có thể thay bằng slide 13 nếu chữ trong PDF quá nhỏ.

> Trong môi trường PostgreSQL 17.11, cả 26 ca Python đều đạt. Năm ca JavaScript về sao lưu và khôi phục cũng đạt. TC07 kiểm tra việc sửa điểm mà em vừa minh họa.

### 06:45 - 07:00  |  Kết lại ở màn hình thực nghiệm

Trở về thẻ web của admin và giữ trang kết quả thực nghiệm. Dừng con trỏ, nói lời kết rồi để yên hai giây trước khi kết thúc ghi hình.

> Qua phần trình bày, em đã minh họa cách website thay đổi gợi ý theo lịch sử đánh giá. Hướng tiếp theo là bổ sung thông tin nội dung cho phim mới còn ít lượt chấm. Em cảm ơn thầy đã theo dõi.

**Lưu ý**  Chỉ số thực nghiệm dùng MovieLens. Số liệu web có thêm điểm tài khoản mẫu. Các trang PDF 61, 63, 74, 75 và 76 tương ứng với các số in 49, 51, 62, 63 và 64.

## Kiểm tra bản quay và nộp video

Danh sách rà nhanh sau buổi tập. Nếu phải quay lại một cảnh, hãy chuẩn bị đúng trạng thái tài khoản trước khi bấm ghi.

### Quay lại  |  Đưa demo_new về trạng thái chưa chấm

Đăng nhập **Tài khoản mới (Cold-start)**. Vào **Đã chấm**. Chỉ xóa đánh giá Inception bạn vừa tạo khi tập trên bản demo riêng, xác nhận nếu có hộp hỏi. Trong **Muốn xem**, bỏ lưu phim vừa tập nếu còn. Mở **Gợi ý AI** và kiểm tra nhãn **Popularity WR**.

### SVD  |  Nếu vẫn thấy Item-based KNN

Kiểm tra đúng tài khoản demo_action hoặc demo_romance, chế độ tự động và phiên bản đang hoạt động. Nếu bạn đã sửa các hồ sơ này, dùng bản giải nén mới cho buổi quay. Không sửa nhãn mô hình để khớp kịch bản.

### Hình ảnh  |  Nếu thiếu áp phích hoặc thứ tự phim khác

Ưu tiên quay tên phim, năm, điểm và lý do gợi ý. Ảnh và mô tả có thể phụ thuộc đường truyền. Đọc kết quả đang hiện. Thứ tự minh họa không phải điều kiện đạt. Không cần mở video của bên thứ ba.

### Xuất tệp  |  Xem lại trước khi chia sẻ

Gợi ý tên tệp **08_235019_PhanQuocDuy_Demo_G43.mp4**. Xem lại đầu, giữa và cuối. Kiểm tra giọng nói, chữ và ba nhãn thuật toán. Nếu nộp qua Drive, cấp quyền xem cho thầy và thử mở liên kết bằng một tài khoản có quyền tương ứng.

**Lưu ý**  G4.3 gồm video minh họa và hướng dẫn cài đặt. Gửi kèm ZIP gốc nếu thầy yêu cầu. Lưu bằng chứng nộp rồi mới đổi trạng thái G4.3 trên phiếu cá nhân.
