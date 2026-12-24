# Kịch bản quay video MovieRec

MovieRec • Phan Quốc Duy • 235019 • DH23TIN05

## Chuẩn bị trước khi quay

Lời thoại gợi ý được in nghiêng ở trang 2–6. Khi quay, đọc những số đang hiện trên màn hình. Các mốc thời gian tính trên video sau khi cắt đoạn chờ tải.

### Mở web  |  Dùng bản riêng để quay

Trong thư mục G4.3 đã cài, chạy **KIEM_TRA_DEMO.bat**, rồi mở **run_web.bat**. Giữ hai cửa sổ dịch vụ chạy. Mở `http://127.0.0.1:5173` trong cửa sổ riêng tư. Phóng to cửa sổ để thấy thanh điều hướng phía trên. Thử ghi 10 giây ở 1920 × 1080, 30 hình/giây và nghe lại tiếng.

### Hồ sơ  |  Xác nhận trạng thái trước khi ghi

Bấm **Đăng nhập** ở góc trên bên phải. Tại **Đăng nhập nhanh**, bấm một lần vào **Tài khoản mới (Cold-start)**. Kiểm tra **Đã chấm** hiện **Lịch sử đánh giá (0)** và **Muốn xem** hiện **Danh sách Muốn xem (0)**. Bấm **Đăng xuất** để về trang chủ. Nếu còn dữ liệu tập, xem trang 7.

### Tài liệu  |  Chuẩn bị báo cáo và slide trong thư mục docs

Mở hai thẻ PDF báo cáo sáu chương ở trang **74** và **61**. Dùng số trang của trình đọc PDF. Mở sẵn **slide 13** cho phần kiểm thử. **Slide 16** và trang PDF **106–107** dùng để giải thích số liệu nếu thầy hỏi. Khi ghi nhiều thẻ, chọn ghi cả cửa sổ trình duyệt.

### Khung hình  |  Giữ các đoạn chuyển cảnh gọn

Ẩn thông báo và các thẻ cá nhân. Thẻ đăng nhập nhanh có hiện mật khẩu mẫu. Cắt đoạn chọn tài khoản nếu cần, giữ lại tên sau khi đăng nhập. Chờ áp phích và số liệu tải xong. Tránh mở trailer, tệp cấu hình hoặc cửa sổ lệnh khi quay.

**Lưu ý**  Đổi tài khoản bằng Đăng xuất, Đăng nhập rồi bấm thẻ mới. Mỗi lần mở Gợi ý AI, dùng ô Top 20 phim phía trên để chọn Top 10 phim. Giữ nguyên ô Lọc thể loại trong danh sách bên dưới.

## 01   Từ khách đến tài khoản mới

00:00 - 01:20    /    Mở đầu bằng câu hỏi. Dùng cùng một phim và giữ nguyên chế độ tự động để thấy tác động của lượt chấm.

### 00:00 - 00:22  |  Trang chủ của khách

Bắt đầu từ đầu trang. Giữ logo **MovieRec** và thanh điều hướng trong khung hình. Cuộn đến một hàng phim, dừng hai giây rồi trở lên. Phim nổi bật có thể tự thay đổi.

> Em chào thầy Phúc. Em là Phan Quốc Duy, mã số sinh viên 235019, lớp DH23TIN05. Đề tài của em là xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng. Một lượt chấm phim sẽ thay đổi gợi ý ra sao?

### 00:22 - 00:47  |  Tìm Inception khi chưa đăng nhập

Bấm **Khám phá**. Giữ **Tất cả thể loại**. Nhập **2010** ở cả **Từ năm** và **Đến năm**. Gõ **Inception** vào **Tìm theo tên phim** trong bộ lọc rồi bấm **Lọc phim**. Mở kết quả duy nhất. Trỏ vào năm, thể loại, **Điểm cộng đồng MovieLens** và **Điểm của bạn**.

> Em lọc phim theo tên và năm phát hành. Đây là Inception năm 2010. Điểm cộng đồng được tổng hợp từ các lượt đánh giá. Ở mục Điểm của bạn, màn hình hiện Chưa chấm.

### 00:47 - 01:20  |  Ghi lại mốc khi tài khoản chưa chấm

Bấm **Đăng nhập** trên thanh đầu trang, chọn **Tài khoản mới (Cold-start)**. Mở **Gợi ý AI** và đổi **Top 20 phim** thành **Top 10 phim**. Trỏ vào **Đã chấm: 0 phim** rồi bấm **Ẩn chấm nhanh**. Giữ **Tự động điều phối**. Trỏ vào **Popularity WR**, nhãn **Dự phòng** và hai phim đầu.

> Tài khoản demo_new chưa chấm phim nào. Hệ thống dùng điểm phổ biến có trọng số để gợi ý ban đầu. Nhãn Dự phòng ở đây sẽ giúp em giải thích thống kê quản trị ở phần sau.

**Lưu ý**  Trong lần tập, hai phim đầu là The Shawshank Redemption và A Streetcar Named Desire. Nếu thứ tự khác, đọc tên đang hiện. Ô Tìm phim cạnh Ctrl K là ô tìm nhanh riêng.

## 02   Chấm điểm và nhận gợi ý

01:20 - 03:10    /    Theo dõi một phim từ lúc lưu vào danh sách đến lúc kiểm tra đề xuất mới.

### 01:20 - 01:45  |  Thử danh sách muốn xem

Vào **Khám phá**, tìm Inception bằng tên, bấm **Lọc phim** rồi mở phim. Bấm **Thêm vào muốn xem**. Khi nút đổi thành **Đã lưu muốn xem**, mở **Muốn xem**. Trỏ vào **Danh sách Muốn xem (1)**, bấm **Bỏ lưu** bên phải dòng phim rồi chờ số (0). Bấm **Quay lại** của trình duyệt một lần để về chi tiết.

> Em có thể lưu một phim để xem sau. Danh sách đã trở về trống và em vẫn chưa chấm điểm.

### 01:45 - 02:25  |  Sửa điểm rồi lưu bình luận

Ở hàng sao phía trên, bấm nửa phải sao 4, nửa trái sao 3 rồi nửa phải sao 5. Sau mỗi lần bấm, rời chuột khỏi hàng sao và chờ **Đã lưu đánh giá** lần lượt hiện **4**, **2.5**, **5**. Cuộn đến **Viết đánh giá & bình luận**. Kiểm tra điểm kèm là **5.0**. Gõ “Bối cảnh giấc mơ và nhịp dựng khiến em muốn xem lại.” Bấm **Lưu cập nhật**.

> Em sửa điểm từ bốn xuống hai sao rưỡi. Sau đó em chọn năm sao để thử gợi ý và ghi thêm cảm nhận về phim.

### 02:25 - 02:40  |  Kiểm tra đúng một đánh giá

Khi tiêu đề đổi thành **Cập nhật bình luận của bạn**, mở **Đã chấm**. Trỏ vào **Lịch sử đánh giá (1)**, dòng Inception, câu nhận xét và **5.0**.

> Đây vẫn là một đánh giá. Hệ thống giữ điểm mới nhất và bình luận em vừa nhập.

### 02:40 - 03:10  |  Đọc lý do gợi ý trên thẻ phim

Vào **Gợi ý AI**, chọn **Top 10 phim** và bấm **Ẩn chấm nhanh** nếu đang mở. Trỏ vào **Item-based KNN** cùng lý do ngay trên danh sách. Chỉ dòng **KNN · 5.00** dưới phim đầu và cuộn qua đủ mười phim.

> Tài khoản mới chưa có trong mô hình SVD. Sau một lượt chấm, hệ thống dùng Item-KNN. Saving Private Ryan được đề xuất vì tương tự Inception. Phim em đã chấm chỉ xuất hiện trong lời giải thích.

**Lưu ý**  Hai phim đầu khi tập là Saving Private Ryan và The Matrix. Số 4.2 trên ảnh là điểm cộng đồng, còn KNN · 5.00 là điểm dự đoán. Lần này hệ thống chọn KNN và không hiện nhãn Dự phòng.

## 03   So sánh các danh sách

03:10 - 04:20    /    Giữ nguyên điểm của hai hồ sơ mẫu. Thay đổi lịch sử có thể khiến chế độ tự động chuyển sang Item-KNN.

### 03:10 - 03:32  |  Mở hồ sơ hành động

Bấm **Đăng xuất**, **Đăng nhập**, chọn **Fan Hành Động / Sci-Fi**. Mở **Gợi ý AI**, chọn **Top 10 phim** và giữ **Tự động điều phối**. Chỉ **@demo_action**, **20 phim**, điểm trung bình **4.10** và **Biased SVD (Main)**. Dừng ở hai tựa phim đầu.

> Hồ sơ hành động có hai mươi lượt chấm khi huấn luyện. Hệ thống dùng SVD để dự đoán sở thích. Ở đây The Shawshank Redemption đứng đầu, còn Lawrence of Arabia đứng thứ hai.

### 03:32 - 03:58  |  Một người xem, ba phương pháp

Bấm **Đối sánh 3 mô hình**. Chỉ ba cột **SVD**, **Item-based KNN** và **Độ phổ biến**, rồi hai chỉ số phía trên. Bấm **Đang bật: Đối sánh 3 mô hình** để tắt. Khi vẫn ở demo_action, bấm **Xuất gợi ý (CSV)**.

> Với cùng hồ sơ hành động, SVD và KNN gợi ý trùng một phim. Bốn trong mười phim SVD đề xuất nằm ngoài danh sách phổ biến.

### 03:58 - 04:20  |  Hai người xem, cùng một phương pháp

Bấm **Đăng xuất**, **Đăng nhập** rồi chọn **Fan Tình Cảm / Drama**. Vào **Gợi ý AI**, đổi về **Top 10 phim**. Chỉ **@demo_romance**, **18 phim**, trung bình **3.94** và nhãn SVD. Trỏ vào **Lawrence of Arabia** ở vị trí đầu.

> Bây giờ em giữ nguyên SVD và thay đổi người xem. Với hồ sơ tình cảm, Lawrence of Arabia lên vị trí thứ nhất. Hai người vẫn có thể thích cùng một phim nhưng thứ tự ưu tiên khác nhau.

**Lưu ý**  Hai danh sách SVD của hai người xem có 6 phim chung trong lần tập. Con số 1 trên màn hình đối sánh là số phim chung giữa SVD và KNN của riêng demo_action.

## 04   Quản trị và thực nghiệm

04:20 - 06:00    /    Giữ hai thẻ thống kê trong khung hình. Đọc số đang hiện thay cho các phần trong ngoặc vuông.

### 04:20 - 04:35  |  Kiểm tra lượt chấm trên web

Chọn **Đăng xuất**, **Đăng nhập**, **Quản trị viên (Admin)** rồi **Quản trị**. Ở **Thống kê**, chỉ **Đánh giá từ web** và bấm **Xuất báo cáo phim (CSV)**.

> Em vừa chấm Inception. Dù sửa điểm nhiều lần, số đánh giá trên web chỉ tăng từ 38 lên 39.

### 04:35 - 04:58  |  Đổi thể loại và giải thích điều kiện xếp hạng

Ở **Top 3 phim theo thể loại**, giữ **Action**. Chỉ **Fight Club**, **The Dark Knight** và **The Princess Bride**. Chuyển sang **Documentary**, trỏ vào **Super Size Me** vừa đủ 50 lượt, rồi trở lại **Action**.

> Em xếp phim theo điểm trung bình từ MovieLens và web. Fight Club dẫn đầu nhóm hành động với 4,277 điểm từ 220 lượt chấm. Ở nhóm phim tài liệu, chỉ hai phim đủ 50 lượt chấm.

### 04:58 - 05:20  |  Đọc tỷ lệ dự phòng từ toàn bộ nhật ký

Ở **Tỷ lệ dự phòng AI**, chỉ số lượt dự phòng, tổng lượt và phần trăm lớn. So sánh **Tự động → Phổ biến** và **Tự động → SVD**.

> Trong [tổng] lượt gợi ý, có [số lượt] dùng dự phòng, chiếm [tỷ lệ] phần trăm. Ví dụ, tài khoản mới được gợi ý phim phổ biến. Với hồ sơ đã học, hệ thống tự chọn SVD và không cần dự phòng.

### 05:20 - 05:32  |  Xem mô hình đang phục vụ

Mở **Huấn luyện & mô hình**. Trong **Các phiên bản mô hình**, chỉ **Đang hoạt động** và **Dữ liệu fit**. Giữ nguyên phiên bản.

> Mô hình đã học 100.874 lượt đánh giá, trước khi em chấm Inception.

### 05:32 - 06:00  |  Đối chiếu kết quả Chương 5

Mở **Kết quả thực nghiệm**, chọn **20261128-225013 (Chương 5)**. Chỉ hai dòng SVD và User-based KNN. Cuộn qua bảng tối ưu, **Kiểm định chéo 3 phần** và bốn biểu đồ, rồi trở lại bảng đầu.

> Trên tập kiểm tra, SVD có sai số thấp nhất với RMSE 0,8721 và MAE 0,6710. User-based KNN dẫn đầu về Precision tại mười và Recall tại mười, lần lượt là 5,52% và 6,89%.

**Lưu ý**  Mỗi yêu cầu là một lượt, kể cả yêu cầu của khách. Tỷ lệ dự phòng không đo sai số dự đoán. Con số 25% ở slide 16 chỉ áp dụng cho bốn lượt thử riêng.

## 05   Giải thích kết quả và kết thúc

06:00 - 07:00    /    Số trang in trong báo cáo nằm trong ngoặc. Dùng số đứng trước ngoặc để chuyển trang trong trình đọc PDF.

### 06:00 - 06:15  |  Chỉ hai con số 438 và 374

Chuyển sang PDF báo cáo sáu chương, trang **74** (62). Chỉ ô **438** ở cuối dòng **Biased SVD** của Bảng 5.12. Sang trang **75** (63). Trỏ vào đoạn **ngay dưới Bảng 5.13** có số **374 (85,39%)**.

> Trong 438 lượt SVD dự đoán lệch trên hai sao, 374 lượt thuộc nhóm người xem chấm từ nửa sao đến hai sao.

### 06:15 - 06:30  |  Giải thích một dự đoán đúng nhưng xếp thấp

Sang trang **76** (64). Phóng **Bảng 5.15**, trỏ dòng cuối **Bonnie and Clyde (1967)**. Đi từ cột điểm thật sang dự đoán và cuối cùng là hạng. Số 333 nằm trong đoạn giải thích dưới bảng.

> Với người dùng 43, SVD dự đoán đúng năm sao. Có 333 phim cùng đạt mức này. Sau khi sắp thứ tự, phim đứng hạng 43 nên nằm ngoài Top 10.

### 06:30 - 06:45  |  Liên hệ với thao tác sửa điểm

Chuyển sang **slide 13**. Chỉ kết quả **26/26**, **5/5** và dòng **TC07**. Nếu dùng báo cáo, mở trang **61** (49), Bảng 5.5, rồi trang **63** (51), dòng đầu Bảng 5.7.

> Cả 26 ca Python trên PostgreSQL 17.11 và 5 ca JavaScript đều đạt. Thao tác sửa điểm từ bốn xuống hai sao rưỡi minh họa một phần của TC07.

### 06:45 - 07:00  |  Trở về MovieRec

Quay lại thẻ **Kết quả thực nghiệm**. Giữ bảng đầu trong khung hình. Sau lời cảm ơn, chờ hai giây rồi dừng ghi.

> Từ một lượt chấm, MovieRec đã chuyển sang gợi ý theo sở thích. Em muốn bổ sung thông tin nội dung để gợi ý tốt hơn cho phim mới. Em cảm ơn thầy.

**Lưu ý**  Bảng 5.13 có cột sai số trên 1 sao. Con số 374 của nhóm sai trên 2 sao nằm trong đoạn văn sau bảng. Bước chấm 5 sao dùng để minh họa Item-KNN.

## Sau khi tập và trước khi nộp

Giữ nguyên điểm của hai hồ sơ hành động và tình cảm. Chỉ hoàn tác đánh giá và lượt lưu do bạn vừa tạo trên tài khoản tập.

### Đặt lại  |  Đưa demo_new về trạng thái chưa chấm

Đăng xuất khỏi admin. Chọn **Đăng nhập**, **Tài khoản mới (Cold-start)** rồi **Đã chấm**. Tại dòng Inception vừa tập, bấm **Xóa**, xác nhận **Xóa đánh giá này?** để bỏ cả điểm lẫn bình luận. Trong **Muốn xem**, bấm **Bỏ lưu** nếu còn phim vừa thêm. Kiểm tra cả hai danh sách đều bằng 0. Mở **Gợi ý AI** trên thanh đầu trang, kiểm tra **Popularity WR** rồi đăng xuất.

### Dự phòng  |  Cách đọc khi số liệu thay đổi

Tỷ lệ chung bằng số lượt dùng dự phòng chia cho toàn bộ lượt gợi ý rồi nhân 100. Khi tập, có thể nói “Trong 40 lượt gợi ý, 22 lượt dùng dự phòng, chiếm 55%.” Khi quay, thay cả ba số. Mỗi dòng trong bảng có mẫu số riêng. Nếu chưa có dữ liệu, mở **Gợi ý AI**, quay lại **Thống kê** và bấm **Làm mới**.

### Đối chiếu  |  Phân biệt các mốc trong báo cáo và trên web

**Slide 16** và **Phụ lục F.5** (trang PDF **106**) ghi 1/4 = 25% cho bốn lượt thử. Sau khi bỏ điểm thử và xem lại gợi ý, số đánh giá web về 38 nhưng nhật ký đã có 52 lượt, trong đó 31 lượt dùng dự phòng (59,62%). RMSE và MAE mới là các chỉ số đo sai số dự đoán. Để giải thích Top 3, xem **F.6** (trang **107**). Phim được xếp hạng trước khi làm tròn điểm.

### Tệp quay  |  Kiểm tra bản ghi và hai tệp CSV

**Xuất gợi ý (CSV)** ở SVD của demo_action tạo `goi_y_ai_svd.csv`. **Xuất báo cáo phim (CSV)** tạo `movies_report.csv`. Trình duyệt có thể thêm số vào tên. Kiểm tra tiếng, chữ và hai thẻ thống kê trong video. Gợi ý tên `08_235019_PhanQuocDuy_Demo_G43.mp4`. Nếu dùng Drive, kiểm tra quyền xem trước khi gửi.

**Lưu ý**  Kết thúc buổi quay, đăng xuất, dừng hai cửa sổ dịch vụ bằng Ctrl+C rồi chạy DUNG_CSDL_DEMO.bat. Lần sau mở lại bằng run_web.bat.
