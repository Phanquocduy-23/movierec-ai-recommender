# Hướng dẫn cài đặt MovieRec

MovieRec • Phan Quốc Duy • 235019 • DH23TIN05

## Cài MovieRec trên Windows

Gói G4.3 dành cho Windows x64. Dùng thư mục mới để giữ riêng dữ liệu quay phim và dữ liệu làm đồ án. Chỉ cần cài một lần cho mỗi bản giải nén.

### 01  |  Kiểm tra ba công cụ

Mở PowerShell. Chạy lần lượt `py -3.14 -V`, `node -v` và `npm.cmd -v`. Cần Python 3.14 x64 kèm Python Launcher, Node.js từ 20 kèm npm và PostgreSQL 17 có pg_ctl.exe cùng initdb.exe. Bản thử dùng Python 3.14.7, Node.js 24.19.0, npm 11.17.0 và PostgreSQL 17.11.

### 02  |  Giải nén trước khi mở

Dùng ZIP G4.3 được gửi kèm hoặc chọn **Code** rồi **Download ZIP** trên GitHub. Nhấp phải tệp ZIP, chọn **Extract All** vào thư mục trống như `C:\Demo`. Mở thư mục con có **CAI_DAT_DEMO.bat**, **run_web.bat**, backend và frontend. Giữ nguyên vị trí này sau khi cài.

### 03  |  Chạy CAI_DAT_DEMO.bat

Đóng phiên MovieRec cũ trên cổng 8000 và 5173. Nếu đã có backend/.env, hãy dùng bản giải nén mới. Kết nối Internet rồi nhấp đúp bằng tài khoản Windows thông thường. Chờ cài 54 gói Python, thư viện giao diện, tạo cơ sở dữ liệu, nhập MovieLens và huấn luyện. Khi thấy **Cài đặt xong**, nhấn phím bất kỳ.

### 04  |  Đối chiếu dữ liệu mẫu

Mở **KIEM_TRA_DEMO.bat**. Lần đầu cần thấy 15 bảng, 9.742 phim, 100.836 điểm MovieLens, 38 điểm trên web, 4 tài khoản và một phiên bản mô hình đang hoạt động. Sau khi bạn chấm thêm, số điểm trên web có thể tăng.

**Lưu ý**  Đây là bản demo cục bộ. Bộ cài tự tạo khóa JWT, tài khoản cơ sở dữ liệu và cụm PostgreSQL riêng. Không cần dùng pgAdmin, mật khẩu postgres của bạn hoặc lệnh seed thủ công.

## Mở web và kiểm tra trước khi quay

Từ lần thứ hai, mở trực tiếp run_web.bat. Bản demo dùng hai cửa sổ chạy dịch vụ. Giữ cả hai cửa sổ mở cho đến khi quay xong.

### 01  |  Kiểm tra ba địa chỉ

Mở **run_web.bat** và chờ API sẵn sàng. Nếu trang tải trước API, bấm F5. Nếu trình duyệt chưa mở, vào `http://127.0.0.1:5173`. Kiểm tra `http://127.0.0.1:8000/api/health` rồi `http://127.0.0.1:5173/api/health`. Cả hai phải trả về trường **status** bằng **ok**.

### 02  |  Nhập tài khoản và mật khẩu

Vào **Đăng nhập**, nhập tên và mật khẩu rồi bấm **Đăng nhập**. Đăng xuất trước khi đổi tài khoản. Ba tài khoản `demo_new`, `demo_action`, `demo_romance` dùng `Demo@123`. Tài khoản `admin` dùng `Admin@123`. Chỉ dùng trên máy cá nhân.

### 03  |  Xác nhận gợi ý và dữ liệu thực nghiệm

Với **demo_new** chưa chấm, vào **Gợi ý AI** để thấy Popularity WR. Với **demo_action** chưa sửa điểm, kiểm tra Biased SVD. Với **admin**, vào **Quản trị** rồi **Kết quả thực nghiệm**. Chọn mã `20261128-225013` có nhãn Chương 5.

### 04  |  Dừng sau khi sử dụng

Đăng xuất. Trong từng cửa sổ MovieRec, nhấn **Ctrl+C** rồi xác nhận nếu được hỏi. Khi cả hai dịch vụ đã dừng, chạy **DUNG_CSDL_DEMO.bat**. Lần sau run_web.bat sẽ tự bật lại cụm dữ liệu riêng và giữ các thay đổi.

**Lưu ý**  Chỉ chia sẻ ZIP gốc. Bản đã chạy có backend/.env, .demo, cấu hình và dữ liệu phát sinh. Không nén lại thư mục này để gửi thầy.

## Xử lý sự cố tại máy trình diễn

Xác định bước đầu tiên bị lỗi. Đọc dòng báo lỗi trong cửa sổ lệnh trước khi đóng. Không cần xóa cơ sở dữ liệu để xử lý lỗi trình duyệt.

### Công cụ  |  Không tìm thấy Python, npm hoặc PostgreSQL

Cài đúng công cụ còn thiếu, mở lại PowerShell. Nếu PostgreSQL ở nơi khác, tại thư mục gói đặt `$env:PG17_BIN="D:\PostgreSQL\17\bin"` theo đường dẫn thật, sau đó chạy `.\CAI_DAT_DEMO.bat` trong cùng cửa sổ.

### Kết nối  |  Cài thư viện bị ngắt hoặc báo lỗi mã băm

Đổi sang mạng ổn định rồi chạy lại **CAI_DAT_DEMO.bat**. Giữ nguyên kiểm tra mã băm. Nếu lỗi vẫn còn, dùng bản ZIP gốc trong thư mục mới. Với lỗi cổng 8000 hoặc 5173, đóng đúng phiên MovieRec cũ rồi mở lại.

### Dữ liệu  |  Web trắng hoặc API chưa sẵn sàng

Kiểm tra hai địa chỉ health ở trang 2. Nếu API lỗi, chạy **KIEM_TRA_DEMO.bat** và đọc .demo/pg.log hoặc .demo/pg/server.log. Nếu API chạy mà trang chưa hiện, kiểm tra cửa sổ giao diện và tải lại trang.

### Phục hồi  |  Đổi máy, đổi thư mục hoặc quay lại từ đầu

Dừng hai dịch vụ và cụm demo. Nếu đã di chuyển thư mục, đưa về vị trí cài ban đầu trước khi dừng. Giải nén lại ZIP vào thư mục trống, chạy bộ cài. Đường dẫn mô hình được lưu lúc huấn luyện. Bản mới sẽ tạo dữ liệu mẫu riêng.

**Lưu ý**  Bộ cài dùng 127.0.0.1 và ưu tiên cổng PostgreSQL 55433. Nếu cổng này bận, bộ cài tự chọn một cổng trống. Dịch vụ PostgreSQL sẵn có trên cổng 5432 vẫn giữ nguyên.
