# Kịch bản video MovieRec 10 phút

MovieRec • Phan Quốc Duy • 235019 • DH23TIN05

## Chuẩn bị bản trình diễn

MovieRec  •  Video 10 phút có lời thuyết minh, không phụ đề. Dùng bản cài mới để đối chiếu các thao tác và số liệu ngày 27/12/2026.

### Bước 1  |  Mở đúng bản demo

Chạy `KIEM_TRA_DEMO.bat` rồi `run_web.bat`. Mở `http://127.0.0.1:5173`. Kiểm tra 9.742 phim, 100.836 đánh giá MovieLens và 38 đánh giá web trên bản cài mới.

### Bước 2  |  Kiểm tra bốn hồ sơ

Nhập tên và mật khẩu tại **Đăng nhập**. Dùng `demo_new` chưa chấm phim, `demo_action` đã chấm 20 phim, `demo_romance` đã chấm 18 phim và `admin` để xem thống kê. Đăng xuất sau mỗi lượt. Mật khẩu mẫu nằm ở trang 2 của hướng dẫn cài đặt.

### Bước 3  |  Mở tài liệu đối chiếu

Chuẩn bị báo cáo sáu chương, các Bảng 5.12, 5.13 và 5.15. Mở thêm trang 13 của slide để minh họa kiểm thử. Các mốc ở những trang sau tính từ đầu video. Lời in nghiêng là lời gợi ý khi trình bày.

### Bước 4  |  Bắt đầu ở trạng thái khách

Đóng thông báo cá nhân, đăng xuất và trở về trang chủ. Không hiển thị mật khẩu lúc nhập. Khi đổi hồ sơ, kiểm tra tên tài khoản ở góc trên bên phải.

**Lưu ý**  Nếu chỉ xem lại video, mở 08_235019_PhanQuocDuy_Demo_G43.mp4. Tệp này được lưu riêng, không nằm trong kho mã nguồn hoặc ZIP cài đặt.

## 01   Từ khách đến tài khoản mới

00:00 – 01:53    /    Quan sát cách website gợi ý khi người xem chưa chấm phim.

### 00:00–00:36  |  Nêu câu hỏi trên trang chủ

Giới thiệu Phan Quốc Duy, 235019, lớp DH23TIN05, đồ án cơ sở 2 và website MovieRec. Lướt qua danh sách phim.

> Em muốn thử xem chỉ một lần chấm điểm có làm thay đổi danh sách gợi ý hay không.

### 00:36–01:10  |  Tìm phim và xác định điểm ban đầu

Mở **Khám phá**. Nhập Inception, đặt cả hai ô năm là 2010, bấm **Lọc phim**. Mở kết quả duy nhất và chỉ vào **Điểm của bạn**.

> Điểm bên cạnh tên phim là điểm cộng đồng. Còn ở mục Điểm của bạn, phim vẫn chưa được chấm.

### 01:10–01:28  |  Đăng nhập bằng hồ sơ chưa có điểm

Bấm **Đăng nhập**, nhập `demo_new` cùng mật khẩu và xác nhận. Mở **Gợi ý AI**. Giữ **Tự động điều phối**, chọn **Top 10 phim**.

> Em chọn tài khoản này vì nó chưa có lịch sử đánh giá. Em để hệ thống tự chọn phương pháp và giới hạn danh sách ở 10 phim.

### 01:28–01:53  |  Đọc phương pháp đang phục vụ

Chỉ vào nhãn **Dự phòng**, phương pháp Popularity WR và các phim đầu danh sách.

> MovieRec xét cả điểm trung bình lẫn số lượt chấm. Nhờ vậy, một phim chỉ có vài đánh giá cao sẽ khó lên đầu bảng.

**Lưu ý**  Không dùng lượt lưu phim làm điểm đánh giá. Tài khoản ban đầu chưa có điểm nên hệ thống chưa học được sở thích cá nhân.

## 02   Thay đổi một đánh giá

01:53 – 04:06    /    Kiểm tra sự khác nhau giữa lưu phim, chấm điểm và nhận gợi ý.

### 01:53–02:24  |  Thêm rồi bỏ lưu Inception

Tìm lại phim. Bấm **Thêm vào muốn xem**. Vào **Muốn xem**, kiểm tra Inception và bấm **Bỏ lưu**.

> Em có thể lưu phim để xem sau. Thao tác này chưa cho biết em thích bộ phim ở mức nào.

### 02:24–02:59  |  Chấm điểm và ghi bình luận

Mở lại Inception. Chấm 4 sao, chọn nửa trái ngôi sao thứ ba để đổi thành 2,5 rồi chốt 5 sao. Nhập nhận xét về bối cảnh giấc mơ và nhịp dựng. Bấm **Lưu cập nhật**.

> Em giữ mức 5 sao vì muốn tìm thêm những phim tương tự Inception.

### 02:59–03:20  |  Kiểm tra lịch sử

Mở **Đã chấm**. Đối chiếu một dòng Inception với 5 sao và bình luận vừa lưu.

> Dù em đổi điểm hai lần, lịch sử vẫn chỉ có một đánh giá. Vậy danh sách gợi ý đã khác chưa?

### 03:20–04:06  |  Giải thích vì sao có Item-KNN

Trở lại **Gợi ý AI**, chọn 10 phim và giữ chế độ tự động. Chỉ vào Item-based KNN, Saving Private Ryan và lời giải thích dưới thẻ. Kiểm tra Inception đã được loại khỏi danh sách.

> Mô hình SVD chưa học điểm mới. MovieRec dùng Item-KNN để tìm những phim có mẫu đánh giá tương tự Inception.

**Lưu ý**  Giữ nguyên mô hình đang hoạt động trong suốt lần trình diễn. Huấn luyện lại sẽ thay đổi điều kiện của phép so sánh.

## 03   Đối chiếu hai hồ sơ

04:06 – 05:45    /    Đổi lần lượt phương pháp và tài khoản để nhận ra tác động của từng yếu tố.

### 04:06–04:40  |  Xem hồ sơ hành động

Đăng xuất, nhập tài khoản `demo_action` và mật khẩu. Vào **Gợi ý AI**, chọn Top 10. Chỉ vào 20 phim đã chấm, trung bình 4,10/5, nhãn Biased SVD và hai phim đầu.

> SVD đã học các đánh giá của hồ sơ này. The Shawshank Redemption đứng đầu, tiếp theo là Lawrence of Arabia.

### 04:40–05:06  |  Giữ người xem, đổi phương pháp

Bấm **Đối sánh 3 mô hình**. Chỉ vào SVD, Item-based KNN và độ phổ biến. So sánh hai chỉ số phía trên ba cột.

> SVD và Item-KNN chỉ có một phim chung. Bốn trong mười phim SVD đề xuất nằm ngoài danh sách phổ biến.

### 05:06–05:14  |  Lưu kết quả

Tắt đối sánh, bấm **Xuất gợi ý (CSV)** và kiểm tra tệp `goi_y_ai_svd.csv`.

> Em lưu danh sách để có thể đối chiếu lại.

### 05:14–05:45  |  Giữ SVD, đổi hồ sơ

Đăng xuất rồi đăng nhập bằng `demo_romance`. Chọn Top 10 trong **Gợi ý AI**. Đối chiếu 18 phim, điểm trung bình 3,94/5 và thứ hạng Lawrence of Arabia.

> Vẫn là SVD, nhưng với hồ sơ thích phim tình cảm, Lawrence of Arabia chuyển từ vị trí thứ hai lên đầu.

**Lưu ý**  Các phim trùng nhau vẫn có thể được ưu tiên khác nhau. Không thay đổi điểm của hai hồ sơ đã huấn luyện trong lúc đối chiếu.

## 04   Thống kê quản trị

05:45 – 07:28    /    Theo dõi hoạt động trên web và phân biệt nhật ký gợi ý với dữ liệu huấn luyện.

### 05:45–06:03  |  Kiểm tra dữ liệu sau khi chấm

Đăng nhập bằng `admin`, vào **Quản trị** và mở **Thống kê**. Xuất báo cáo phim. Tệp `movies_report.csv` chứa 9.742 dòng phim.

> Sau khi em chấm Inception, số đánh giá trên web tăng từ 38 lên 39.

### 06:03–06:33  |  Đọc Top 3 theo thể loại

Chọn Action rồi Documentary. Quan sát điểm và số lượt chấm. Mỗi phim cần ít nhất 50 lượt chấm. Thứ hạng được tính trước khi làm tròn.

> Fight Club có 4,277 trên 5 sao từ 220 lượt chấm. Nhóm tài liệu chỉ có hai phim đủ điều kiện. Super Size Me vừa đủ 50 lượt.

### 06:33–07:09  |  Đọc tỷ lệ dự phòng AI

Trỏ vào thống kê bên cạnh. Đọc số lượt dự phòng, tổng lượt yêu cầu và tỷ lệ. Liên hệ với lúc `demo_new` chưa chấm phim.

> Ở lần ghi hình này, 17 trong 35 lượt gợi ý dùng dự phòng, chiếm 48,57%. Tỷ lệ thay đổi mỗi khi có thêm yêu cầu.

### 07:09–07:28  |  Xác định phiên bản mô hình

Mở màn hình huấn luyện. Chỉ vào phiên bản hoạt động và số lượt đánh giá dùng khi huấn luyện.

> Mô hình học từ 100.874 lượt đánh giá. Điểm em vừa chấm cho Inception chưa nằm trong số đó.

**Lưu ý**  Slide 16 và Phụ lục F.5 dùng một phép thử riêng với 1/4 lượt dự phòng (25%). Khi chạy lại, đọc nhật ký hiện tại. Tỷ lệ này không đo sai số AI.

## 05   Kết quả thực nghiệm

07:28 – 08:54    /    Mở Kết quả thực nghiệm, chọn lần chạy 20261128-225013 của Chương 5.

### 07:28–07:55  |  Độ chính xác khi dự đoán điểm

Chỉ dòng Biased SVD và hai cột RMSE, MAE trên tập kiểm tra MovieLens.

> SVD dự đoán điểm sát nhất. RMSE là 0,8721 và MAE là 0,6710. Trung bình mỗi dự đoán lệch khoảng hai phần ba sao.

### 07:55–08:13  |  Chất lượng danh sách 10 phim

Chỉ vào dòng User-KNN và các cột Precision@10, Recall@10.

> User-KNN dẫn đầu với Precision@10 là 5,52% và Recall@10 là 6,89%. Dự đoán điểm sát hơn chưa chắc đã giúp xếp hạng tốt hơn.

### 08:13–08:32  |  Đối chiếu độ ổn định

Cuộn đến bảng tối ưu tham số, kiểm định chéo ba phần và bốn biểu đồ.

> Em so sánh trước và sau khi chỉnh tham số, rồi kiểm tra chéo để xem kết quả có ổn định không.

### 08:32–08:54  |  Xem các dự đoán lệch nhiều

Chuyển sang Bảng 5.12, cột trên 2 sao. Đọc tiếp phần diễn giải dưới Bảng 5.13.

> Trong 438 lượt SVD dự đoán lệch hơn 2 sao, có 374 lượt thuộc nhóm được chấm từ 0,5 đến 2 sao. Nhóm này chiếm 85,39%.

**Lưu ý**  Các kết quả ngoại tuyến ở đây được tính trên dữ liệu MovieLens chia theo thời gian. Không lấy 100.874 lượt của mô hình phục vụ làm mẫu số để tính sai số.

## 06   Kiểm thử và kết luận

08:54 – 10:00    /    Trở lại câu hỏi mở đầu và nêu hướng phát triển.

### 08:54–09:15  |  Vì sao dự đoán đúng mà xếp hạng thấp

Mở Bảng 5.15 và phần giải thích bên dưới. Chỉ vào người dùng 43 và phim Bonnie and Clyde.

> Điểm thật và điểm dự đoán đều là 5 sao. Vì có 333 phim cùng mức điểm, phim này chỉ xếp thứ 43, ngoài Top 10.

### 09:15–09:33  |  Liên hệ với ca kiểm thử sửa điểm

Mở slide 13. Đối chiếu TC07 với thao tác sửa từ 4 xuống 2,5 sao đã làm trên Inception.

> Cả 34 ca kiểm thử bằng Python và 5 ca bằng JavaScript đều đạt. Khi sửa điểm, hệ thống cập nhật đánh giá cũ và không thêm dòng mới.

### 09:33–09:44  |  Trả lời câu hỏi ban đầu

Trở về trang chủ MovieRec. Nhắc lại quá trình từ gợi ý phổ biến đến Item-KNN.

> Chỉ cần chấm một phim, em đã nhận được gợi ý dựa trên sở thích của mình.

### 09:44–10:00  |  Hướng phát triển và kết thúc

Giữ trang chủ trong lúc trình bày hướng phát triển. Kết thúc bằng lời cảm ơn.

> Với những phim mới có ít lượt chấm, em dự định kết hợp thêm thông tin về nội dung phim để cải thiện gợi ý. Em cảm ơn thầy đã theo dõi.

**Lưu ý**  Sau khi thực hành, đăng xuất rồi dừng hai cửa sổ web bằng Ctrl+C và chạy DUNG_CSDL_DEMO.bat. Giữ riêng bản ghi và chỉ gửi đúng bản đã kiểm tra.
