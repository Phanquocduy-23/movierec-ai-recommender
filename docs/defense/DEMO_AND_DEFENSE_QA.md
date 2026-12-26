# Kịch bản Demo Bảo vệ (5–7 phút) & Bộ Câu hỏi – Trả lời Phản biện

**Sinh viên:** Phan Quốc Duy — **MSSV:** `235019` — **Lớp:** `DH23TIN05`

---

## Phần 1. Trình diễn khi bảo vệ (5–7 phút)

Kịch bản bảo vệ trực tiếp được rút gọn. Để thực hiện video G4.3 dài 10 phút, dùng [bộ cài trên bản giải nén mới](g43/HUONG_DAN_CAI_DAT.md) và [kịch bản có lời thoại từng cảnh](g43/KICH_BAN_QUAY_DEMO.md). Phần dưới gợi ý thêm các thao tác khi thầy đặt câu hỏi.

> **Chuẩn bị trước giờ lên bảng 10 phút:**
> 1. Mở `run_web.bat` trên máy đã cấu hình PostgreSQL. Kiểm tra dữ liệu MovieLens, mô hình đang phục vụ, ba tài khoản người dùng mẫu và tài khoản quản trị. Lần đầu cài đặt, làm theo [README](../../README.md).
> 2. Mở sẵn 2 tab trình duyệt: `http://127.0.0.1:5173` (Giao diện Web) và `http://127.0.0.1:8000/docs` (Swagger API).

### Phút 1: Giới thiệu & Trạng thái Cold-start (Khách / Tài khoản mới)
1. Mở trang chủ khi chưa đăng nhập hoặc nhập thủ công tên tài khoản và mật khẩu `demo_new` / `Demo@123` nếu tài khoản này vẫn chưa chấm phim nào.
2. Mở [Gợi ý phim](http://127.0.0.1:5173/recommendations) và chọn **Tự động điều phối**. Khi chưa có điểm, hệ thống hiển thị nhãn **Popularity WR** và xếp hạng phim theo điểm phổ biến có trọng số.

### Phút 2–3: Chấm điểm thực tế & Cá nhân hóa tức thời bằng Item-based KNN
1. Đăng nhập bằng tài khoản chưa có điểm. Vào **Khám phá** (`/movies`), chọn 3–4 phim, chấm từ 4,5 đến 5 sao và lưu một phim vào danh sách muốn xem.
2. Quay lại trang **Gợi ý AI (`/recommendations`)**:
   - Khi có mô hình đang hoạt động, kiểm tra chế độ tự động đã chuyển sang **Item-based KNN** sau lần chấm đầu tiên.
   - Đọc ký hiệu của phương pháp, điểm và lời giải thích trên thẻ phim. KNN có thể nêu tên phim tương tự mà người dùng đã chấm từ 3,5 sao. Nhãn WR cho biết phim được xếp theo độ phổ biến, kể cả phim bổ sung khi thiếu láng giềng.
   - Có 4 lựa chọn gồm **Tự động điều phối**, **Phân rã ma trận SVD**, **Item-based KNN** và **Độ phổ biến**. Bật **Đối sánh 3 mô hình** để so sánh ba danh sách Top-10. Kiểm tra phương pháp thực tế vì tài khoản mới chưa có trong SVD.

### Phút 4: Đối chiếu hai tài khoản có gu trái ngược (SVD & Item-KNN)
1. Đăng xuất và đăng nhập lần lượt:
   - `demo_action` (`Demo@123` — thích *Action/Sci-Fi*, ghét *Romance*).
   - `demo_romance` (`Demo@123` — thích *Romance/Drama*, ghét *Horror*).
2. Mở trang Gợi ý AI. So sánh thứ tự phim, những phim chung và những phim riêng của từng tài khoản. Kiểm tra các phim đã chấm đều được loại khỏi danh sách.

### Phút 5–6: Quản trị hệ thống, Huấn luyện nền & Kết quả thực nghiệm
1. Đăng nhập tài khoản Quản trị (`admin` / `Admin@123`), vào mục **Quản trị (`/admin`)**:
   - **Thống kê:** Xem tổng số phim, số đánh giá MovieLens vs Web, biểu đồ phân bố điểm, biểu đồ thể loại, thống kê số lượt gọi từng nhánh AI và bấm **Xuất báo cáo phim (CSV)**.
   - **Người dùng (Form Chính – Chi tiết):** Bấm vào một người dùng ở bảng bên trái để xem ngay lịch sử đánh giá chi tiết ở khung bên phải.
   - **Huấn luyện & Mô hình (`/admin/models`):** Chỉ phiên bản đang hoạt động. Nếu thầy yêu cầu chạy huấn luyện hoặc chuyển phiên bản, thực hiện sau khi đã so sánh hai hồ sơ SVD.
   - Mở `/admin/experiments`, chọn lần chạy `20261128-225013` và đối chiếu với Bảng 5.1–5.3. Biased SVD có RMSE thấp nhất (0,8721). User-KNN dẫn đầu về Precision@10 (5,52%) và Recall@10 (6,89%). Item-KNN đạt độ phủ cao nhất (21,77%).
   - Phép thử chuyển dữ liệu và khôi phục bản sao lưu trong báo cáo đối chiếu thành công 142.519 dòng trên 15 bảng. Bản demo G4.3 có dữ liệu mẫu riêng.

### Phút 7. Giải thích một dự đoán và minh họa kết quả kiểm thử

1. Mở slide 9–10 và [Bảng 5.12–5.15](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74). Trong 438 lượt SVD sai trên 2 sao, có 374 lượt người xem chỉ chấm từ 0,5 đến 2 sao. Sau đó dùng ví dụ *Bonnie and Clyde* ở Câu 11 để phân biệt dự đoán điểm và xếp hạng.
2. Chuyển sang slide 13 và [Bảng 5.5–5.11](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=61). Ngày 26/12/2026, MovieRec đạt 34/34 ca pytest trên PostgreSQL 17.11 và 5/5 ca JavaScript. Minh họa TC07 bằng cách chấm một phim 4 sao rồi sửa thành 2,5 sao. Mở danh sách đánh giá để xác nhận phim chỉ có một dòng với điểm mới.

---

## Phần 2: Bộ Câu hỏi & Câu trả lời Phản biện (Bước 24)

### Nhóm 1: Kiến thức AI & Thuật toán Gợi ý

**Câu 1: Gợi ý cá nhân hóa khác gợi ý theo độ phổ biến ở điểm nào?**
- **Trả lời:** Phương pháp theo độ phổ biến (Popularity) xếp hạng dựa trên trung bình có trọng số toàn cục $WR_i = \frac{v_i}{v_i+m} R_i + \frac{m}{v_i+m} C$, nên mọi người dùng đều nhận cùng một thứ tự phim (chỉ trừ những phim họ đã xem). Ngược lại, gợi ý cá nhân hóa (Item-based KNN và SVD) mô hình hóa sở thích riêng của từng người dùng $u$ đối với từng phim $i$, tạo ra danh sách Top-$N$ khác nhau cho từng gu thưởng thức.

**Câu 2: Item-based Collaborative Filtering khác User-based thế nào? Vì sao đề tài chọn Item-based?**
- **Trả lời:**
  - *User-based CF* tìm những người dùng có lịch sử chấm điểm giống người dùng hiện tại rồi lấy trung bình điểm của họ.
  - *Item-based CF* tính độ tương đồng giữa các bộ phim dựa trên tập người dùng cùng đánh giá hai phim đó.
  - Đề tài chọn **Item-based CF** vì: (1) Ma trận tương đồng giữa các phim ổn định hơn nhiều so với sở thích người dùng; (2) Giải quyết được bài toán **tài khoản web mới vừa chấm vài điểm**: chỉ cần nhân vector hồ sơ điểm mới với ma trận tương đồng phim đã tính sẵn là ra ngay gợi ý cá nhân hóa mà không phải huấn luyện lại toàn bộ mô hình; (3) Giải thích trực quan được lý do gợi ý (*"Vì bạn đã chấm điểm cao phim X tương đồng với phim này"*).

**Câu 3: Trong đồ án, độ tương đồng giữa hai phim của Item-based KNN được tính như thế nào?**
- Em trừ trung bình điểm của từng người dùng trước khi tính độ tương đồng cosine giữa các phim. Hệ số co bằng 2 hạn chế ảnh hưởng của các cặp ít người cùng chấm. Item-KNN dùng tối đa 60 láng giềng.
  $$\hat{r}_{ui} = \mu_u + \frac{\sum_{j \in N_k(i) \cap I_u} s_{ij} (r_{uj} - \mu_u)}{\sum_{j \in N_k(i) \cap I_u} |s_{ij}| + \text{shrink}}$$

**Câu 4: Thuật toán SVD học những tham số nào và tối ưu hàm mục tiêu gì?**
- Biased SVD trong thực nghiệm dùng SciPy để phân rã ma trận phần dư sau khi ước lượng độ lệch theo người dùng và phim. Điểm dự đoán được tính theo công thức dưới đây.
  $$\hat{r}_{ui} = \mu + b_u + b_i + p_u^T q_i$$
- Các vectơ nhân tố được tạo từ các giá trị kỳ dị đã điều chỉnh. Mô hình chính dùng 15 nhân tố, tham số lặp 20 và hệ số điều chuẩn 0,02.


---

### Nhóm 2: Dữ liệu, Chia tập & Chỉ số Đánh giá

**Câu 5: Tập dữ liệu được chia như thế nào? Vì sao không chia ngẫu nhiên mà chia theo thời gian từng người dùng?**
- **Trả lời:** Với mỗi người dùng, các đánh giá được sắp xếp tăng dần theo `timestamp` (nếu trùng `timestamp` thì phân định cố định bằng `movieId`), sau đó chia 70% đầu vào `train`, 15% tiếp theo vào `validation` và 15% mới nhất vào `test`. Chia theo thứ tự thời gian mô phỏng đúng bài toán thực tế: dùng lịch sử quá khứ để dự đoán hành vi tương lai của người dùng, tránh rò rỉ thông tin từ tương lai về quá khứ.

**Câu 6: Phim người dùng chưa đánh giá có phải là phim họ không thích không?**
- **Trả lời:** **Không.** Dữ liệu đánh giá bị thiếu không ngẫu nhiên (Missing Not At Random). Một bộ phim chưa được người dùng chấm điểm có thể do họ chưa biết đến hoặc chưa kịp xem, tuyệt đối không được gán nhãn âm (không thích) khi huấn luyện dự đoán điểm.

**Câu 7: RMSE/MAE khác Precision@10 và Recall@10 như thế nào? Vì sao phải dùng cả hai nhóm chỉ số?**
- **Trả lời:**
  - RMSE và MAE đo sai số trên 13.875 trong 15.111 lượt kiểm tra. Có 1.236 lượt thuộc các phim chưa xuất hiện trong dữ liệu huấn luyện và xác thực.
  - Tuy nhiên, trên giao diện web, người dùng quan tâm đến **danh sách Top-10 phim được gợi ý** có chứa những phim họ thực sự yêu thích ($\text{rating} \ge 4.0$) hay không. Đó là bài toán xếp hạng (Top-$N$ Ranking), được đo bằng:
    $$\text{Precision@10} = \frac{|\text{Top10}(u) \cap \text{Rel}(u)|}{10}, \quad \text{Recall@10} = \frac{|\text{Top10}(u) \cap \text{Rel}(u)|}{|\text{Rel}(u)|}$$
  - Cả hai chỉ số xếp hạng lấy trung bình trên 582 người dùng có ít nhất một phim đạt ngưỡng 4 sao. Bảng 5.1 còn ghi độ phủ để so sánh khả năng khai thác danh mục phim.

---

### Nhóm 3: Tích hợp Web, Cold-start & Cơ sở dữ liệu

**Câu 8: Khi một người dùng mới vừa đăng ký tài khoản trên web và chấm 5 bộ phim, mô hình SVD có gợi ý cá nhân hóa cho họ ngay được không?**
- **Trả lời:** **Không thể dùng trực tiếp SVD ngay lúc đó**, vì tài khoản mới chưa xuất hiện trong tập dữ liệu ở lần huấn luyện SVD trước nên chưa có vector nhân tố ẩn $p_u$ và $b_u$. Nếu gọi SVD sẽ chỉ trả về điểm trung bình cộng độ lệch phim ($\mu + b_i$). Do đó, hệ thống được thiết kế **tự động chuyển sang nhánh Item-based KNN** để chấm điểm trực tiếp từ 5 bộ phim họ vừa đánh giá kết hợp với ma trận tương đồng phim $S$. Khi quản trị viên chạy job huấn luyện định kỳ tiếp theo, tài khoản này mới có vector $p_u$ trong SVD.

**Câu 9: Làm sao để ID người dùng đăng ký trên web (1, 2, 3...) không bị trùng và lấy nhầm lịch sử của người dùng số 1, 2, 3 trong bộ dữ liệu MovieLens?**
- **Trả lời:**
  1. Ở tầng Cơ sở dữ liệu: đánh giá gốc MovieLens được lưu ở bảng `dataset_ratings(source_user_id, ...)`, còn tài khoản thực trên web lưu ở bảng `users` và `ratings(user_id, ...)`.
  2. Ở tầng Huấn luyện AI (`load_training_frame`): mọi người dùng MovieLens được gắn tiền tố namespace `"ml:<id>"` (ví dụ `"ml:1"`), còn người dùng web được gắn tiền tố `"web:<id>"` (ví dụ `"web:1"`). Hai tập định danh hoàn toàn rời nhau.

**Câu 10: Phân quyền và bảo mật trong hệ thống được kiểm soát như thế nào?**
- **Trả lời:**
  1. Mật khẩu người dùng được băm một chiều có salt bằng `bcrypt` trước khi lưu vào PostgreSQL.
  2. Khi đăng nhập thành công, hệ thống cấp JWT có thời hạn (`exp`).
  3. Backend xác định chủ tài khoản qua JWT. Trong TC08, khi tài khoản B thử xóa điểm và mục muốn xem của A, cả hai yêu cầu đều trả về 404. TC15 xác nhận quản trị viên xem được danh sách phim nhưng không thấy ghi chú riêng.
  4. Mọi API `/api/admin/*` đều qua dependency `require_admin` kiểm tra trực tiếp vai trò của người dùng trong CSDL.

### Nhóm 4. Diễn giải kết quả ở Chương 5

**Câu 11. Vì sao SVD có RMSE thấp nhất mà User-KNN lại dẫn đầu về Recall@10?**

RMSE đo độ lệch điểm. Recall@10 đo tỷ lệ phim phù hợp mà hệ thống đưa vào mười vị trí đầu. Với người dùng 43, SVD dự đoán đúng 5 sao cho *Bonnie and Clyde* (1967). Sau khi giới hạn điểm, 333 phim cùng đạt 5 sao. Thuật toán giữ thứ tự ban đầu khi bằng điểm nên phim đứng thứ 43. Trong 2.897 lượt được chấm từ 4 sao và dự đoán lệch tối đa 0,5 sao, có 2.793 lượt nằm ngoài Top 10.

**Câu 12. SVD thường sai ở đâu và kiểm tra lại bằng cách nào?**

Ở nhóm điểm thật từ 0,5 đến 2 sao, dự đoán cao hơn thực tế trung bình 1,3901 sao. Nhóm này chỉ chiếm 13,89% trong 13.875 lượt đủ điều kiện nhưng chiếm 85,39% số lượt sai trên 2 sao. Chạy `python scripts/reports/prediction_errors.py --check-report` để đối chiếu bốn bảng với lần chạy `20261128-225013`. [Notebook 02](../../notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) trình bày các bước tính và ba ví dụ cụ thể.

**Câu 13. Cả 39 ca đều đạt thì có thể kết luận AI dự đoán chính xác không?**

Các ca kiểm thử xác nhận hành vi trong từng tình huống. Chẳng hạn, TC18 kiểm tra cách tính MAE và RMSE bằng hai cặp điểm. TC10 kiểm tra việc chuyển từ SVD về Item-KNN sau khi người dùng sửa điểm. JS01 kiểm tra khôi phục 401 đánh giá từ ba trang và 101 phim muốn xem. Để kết luận về chất lượng gợi ý, cần xem riêng sai số dự đoán và các chỉ số Top 10 trên tập kiểm tra MovieLens.
