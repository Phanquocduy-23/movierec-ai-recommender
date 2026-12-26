# Hồ sơ Phân tích Thiết kế Hệ thống & Cơ sở dữ liệu (Chương 4)

**Đề tài:** Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng  
**Sinh viên:** Phan Quốc Duy — **MSSV:** `235019` — **Lớp:** `DH23TIN05`

---

## 1. Đối chiếu Tiêu chí Chấm điểm (Sheet Phần mềm & Sheet AI)

Bảng dưới đây đối chiếu các chức năng của MovieRec với tiêu chí phần mềm. [Mục 5.2](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=61) ghi kết quả kiểm thử. [Mục 5.4](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74) đánh giá sai số dự đoán trên MovieLens.

### 1.1. Đối chiếu Sheet Phần mềm (Tối thiểu 10 chức năng đối tượng + 2 chức năng quy trình)
| STT | Phân loại | Tên chức năng / Màn hình | Đường dẫn UI / Endpoint API | Ghi chú kỹ thuật |
|---|---|---|---|---|
| 1 | Đối tượng (1) | Đăng ký & Đăng nhập tài khoản | `/login`, `/register` · `POST /api/auth/*` | Bcrypt + JWT |
| 2 | Đối tượng (2) | Quản lý hồ sơ & Đổi mật khẩu | `/profile` · `GET,PUT /api/auth/me` | Xác minh mật khẩu cũ |
| 3 | Đối tượng (3) | Khám phá, Tìm kiếm & Đa bộ lọc phim | `/movies` · `GET /api/movies` | Lọc tên, thể loại, năm, sắp xếp, phân trang |
| 4 | Đối tượng (4) | Chi tiết phim & Biểu đồ phân bố điểm | `/movies/:id` · `GET /api/movies/{id}` | Điểm cộng đồng, điểm cá nhân, phim tương tự |
| 5 | Đối tượng (5) | Chấm điểm, Sửa & Xóa đánh giá cá nhân | `/my-ratings` · `GET,PUT,DELETE /api/ratings/*` | Thang 0.5–5.0 bước 0.5 |
| 6 | Đối tượng (6) | Quản lý Danh sách muốn xem & Ghi chú | `/watchlist` · `GET,POST,DELETE /api/watchlist/*` | Lưu ghi chú riêng cho từng phim |
| 7 | Đối tượng (7) | Quản trị Danh mục Phim (CRUD + Ẩn an toàn) | `/admin/movies` · `GET,POST,PUT,DELETE /api/admin/movies` | Xóa mềm khi phim đã có đánh giá |
| 8 | Đối tượng (8) | Quản trị Thể loại phim (CRUD) | `/admin/genres` · `POST,PUT,DELETE /api/admin/genres` | Kiểm tra trùng tên không phân biệt hoa thường |
| 9 | Đối tượng (9) | Quản trị Người dùng (**Form Chính – Chi tiết**) | `/admin/users` · `GET,PUT /api/admin/users/*` | Bảng người dùng (Chính) + Lịch sử điểm & Watchlist (Chi tiết) |
| 10 | Đối tượng (10) | Quản lý Phiên bản Mô hình & Rollback | `/admin/models` · `GET,POST /api/admin/models/*` | Theo dõi `ready` / `active` / `archived` |
| 11 | Đối tượng (11) | Quản lý Kết quả Thực nghiệm & Biểu đồ | `/admin/experiments` · `GET /api/admin/experiments` | Đối chiếu `RMSE`, `MAE`, `Precision@10`, `Recall@10` |
| 12 | **Quy trình (1)** | **Quy trình Gợi ý Cá nhân hóa Đa nhánh & Fallback** | `/recommendations` · `GET /api/recommendations` | Tự động điều phối Cold-start → Item-KNN → SVD + giải thích lý do |
| 13 | **Quy trình (2)** | **Quy trình Nhập dữ liệu MovieLens & Huấn luyện nền** | `/admin/data`, `/admin/models` · `POST /api/admin/import`, `/train` | Kiểm tra SHA-256 → Làm sạch → Huấn luyện nền → Validate → Phát hành |
| 14 | **Thống kê & Report** | **Bảng điều khiển Thống kê & Xuất Báo cáo CSV** | `/admin` · `GET /api/admin/stats`, `/report/movies.csv` | Biểu đồ phân bố điểm, thể loại, lượt gọi AI + Xuất CSV có BOM UTF-8 |

### 1.2. Đối chiếu thiết kế với các ca kiểm thử

| Nghiệp vụ | Mã ca tiêu biểu | Kết quả quan sát |
|---|---|---|
| UC04, chấm và sửa điểm | TC07 | Đổi 4,0 thành 2,5 sao chỉ giữ một dòng. Ba mức 0,0, 3,3 và 5,5 đều nhận mã 422. |
| UC05, danh sách muốn xem | TC08, TC15 | Người khác không xóa được dữ liệu của chủ tài khoản. Quản trị viên không nhận ghi chú riêng. |
| UC06 và UC10, gợi ý và huấn luyện | TC09, TC10, TC16 | Tài khoản mới nhận phim phổ biến. Khi hồ sơ đã học thay đổi, hệ thống chuyển từ SVD về Item-KNN. Lời giải thích loại phim ẩn. |
| Chuyển dữ liệu | TC17 | Lần chuyển có lỗi hoàn tác toàn bộ. Lần chuyển hợp lệ có đủ 15 bảng. |
| Chỉ số và thuật toán | TC18–TC22 | Công thức khớp phép tính tay. Các tập không trùng cặp người dùng và phim. |
| Báo cáo và cấu hình | TC23–TC26 | Lần chạy đầy đủ và chạy nhanh trả đúng các bảng tương ứng. Chương trình giữ nguyên cấu hình khi thiếu địa chỉ kết nối mới. |
| Phiên và nhập liệu | TC27–TC34 | Kiểm tra đăng xuất, đổi mật khẩu, giới hạn đăng nhập, nguồn yêu cầu và giới hạn ZIP. |
| Sao lưu hồ sơ | JS01–JS05 | Khôi phục đủ 401 đánh giá từ ba trang và phát hiện trường hợp dữ liệu thiếu hoặc ghi thất bại. |

TC18 dùng hai cặp điểm để kiểm tra công thức tính MAE và RMSE. Để đánh giá mô hình, [chương trình phân tích lỗi](../../scripts/reports/prediction_errors.py) tính lại dự đoán trên 13.875 cặp người dùng và phim đủ điều kiện của lần chạy `20261128-225013`. Kết quả nằm ở Bảng 5.12–5.15. Ba bảng trên trang quản trị dùng để đối chiếu Bảng 5.1–5.3.

---

## 2. Xác định Tác nhân & Biểu đồ Use Case

### 2.1. Các tác nhân (Actors)
1. **Khách (Guest):** Người dùng chưa đăng nhập; được phép duyệt danh mục phim, tìm kiếm/lọc, xem chi tiết phim, xem phim tương tự và xem gợi ý theo độ phổ biến.
2. **Người dùng đã đăng nhập (User):** Kế thừa quyền của Khách; được chấm/sửa/xóa điểm (0.5–5.0), quản lý danh sách muốn xem, nhận gợi ý cá nhân hóa (SVD / Item-based KNN) kèm giải thích, và quản lý hồ sơ cá nhân.
3. **Quản trị viên (Admin):** Quản lý danh mục phim, thể loại, người dùng (phân quyền, khóa/mở khóa), nhập dữ liệu MovieLens, kích hoạt huấn luyện mô hình nền, phát hành/rollback phiên bản mô hình, xem thống kê và xuất báo cáo CSV.
*(Lưu ý: Mô hình AI là thành phần xử lý nội bộ của hệ thống, không vẽ thành tác nhân bên ngoài).*

### 2.2. Biểu đồ Use Case tổng quát

```mermaid
flowchart LR
  Guest["👤 Khách (Guest)"]
  User["👤 Người dùng (User)"]
  Admin["🛡️ Quản trị viên (Admin)"]

  User -->|Kế thừa| Guest

  subgraph System["Hệ thống Website Gợi ý Phim Cá nhân hóa (MovieRec)"]
    UC1["UC01: Tìm kiếm & Lọc phim"]
    UC2["UC02: Xem chi tiết phim & Phim tương tự"]
    UC3["UC03: Đăng ký / Đăng nhập"]
    UC4["UC04: Chấm, sửa, xóa điểm đánh giá"]
    UC5["UC05: Quản lý danh sách muốn xem"]
    UC6["UC06: Xem gợi ý phim cá nhân hóa"]
    UC7["UC07: Quản lý hồ sơ cá nhân"]
    UC8["UC08: Quản trị Phim, Thể loại, Người dùng"]
    UC9["UC09: Nhập dữ liệu MovieLens (Import Job)"]
    UC10["UC10: Huấn luyện, Kiểm tra & Phát hành mô hình"]
    UC11["UC11: Xem thống kê, Thực nghiệm & Xuất báo cáo CSV"]
  end

  Guest --> UC1
  Guest --> UC2
  Guest --> UC3
  Guest --> UC6

  User --> UC4
  User --> UC5
  User --> UC6
  User --> UC7

  Admin --> UC8
  Admin --> UC9
  Admin --> UC10
  Admin --> UC11
```

---

## 3. Đặc tả 4 Use Case Cốt lõi

### 3.1. UC04 — Đánh giá phim (Chấm / Sửa / Xóa điểm)
- **Tác nhân:** Người dùng đã đăng nhập (`User`).
- **Tiền điều kiện:** Người dùng đã xác thực bằng JWT hợp lệ; bộ phim tồn tại và đang hiển thị (`is_active = true`).
- **Luồng sự kiện chính (Tạo mới / Cập nhật điểm):**
  1. Người dùng chọn mức điểm $s \in \{0.5, 1.0, 1.5, \dots, 5.0\}$ trên thanh sao tại trang Chi tiết phim hoặc Lịch sử đánh giá.
  2. Frontend gửi yêu cầu `PUT /api/ratings/{movie_id}` kèm `{ "score": s }` và header `Authorization: Bearer <token>`.
  3. Backend kiểm tra token, kiểm tra $0.5 \le s \le 5.0$ và $2s \in \mathbb{Z}$.
  4. Nếu cặp `(user_id, movie_id)` chưa tồn tại trong bảng `ratings`: thêm bản ghi mới, tăng `movies.rating_count += 1` và `movies.rating_sum += s`.
  5. Nếu đã tồn tại: cập nhật `movies.rating_sum += (s - old_score)`, ghi điểm mới và `updated_at`.
  6. Cập nhật `users.ratings_updated_at = utcnow()` để đánh dấu hồ sơ người dùng vừa thay đổi (giúp bộ điều phối gợi ý tự động chuyển sang nhánh Item-based KNN cập nhật tức thời).
  7. Trả về thông tin đánh giá mới (HTTP 200).
- **Luồng ngoại lệ:**
  - *E1 (Điểm ngoài thang):* Hệ thống từ chối với mã `422 Unprocessable Entity`.
  - *E2 (Phim không tồn tại hoặc bị ẩn):* Trả về `404 Not Found`.

### 3.2. UC06 — Lấy gợi ý phim cá nhân hóa
- **Tác nhân:** `User` hoặc `Guest`.
- **Tiền điều kiện:** Danh mục phim đã được nạp vào CSDL.
- **Luồng sự kiện chính:**
  1. Trên trang `/recommendations`, người dùng chọn một trong bốn chế độ (`auto`, `svd`, `item_knn`, `popular`). Chế độ đối sánh gửi ba yêu cầu Top-10 riêng cho SVD, Item-KNN và độ phổ biến.
  2. Backend đọc hồ sơ đánh giá hiện tại của người dùng từ bảng `ratings` và nạp gói mô hình đang có `status = 'active'` từ `ModelRegistry`.
  3. Nếu không nạp được mô hình, hệ thống tính điểm phổ biến trực tiếp từ cơ sở dữ liệu. Khi nạp được mô hình, hệ thống xử lý như sau.
     - **Độ phổ biến.** Khách hoặc tài khoản chưa chấm phim nhận danh sách theo điểm có trọng số. Nếu người dùng chủ động chọn `popular`, đây là phương pháp được yêu cầu và `fallback = false`.
     - **Biased SVD.** Chế độ tự động dùng SVD khi tài khoản có trong mô hình và chưa thay đổi điểm sau lần huấn luyện gần nhất. Nếu người dùng chọn đích danh SVD và đã có trong mô hình, hệ thống vẫn dùng SVD và cảnh báo khi điểm mới chưa được học.
     - **Item-KNN.** Với tài khoản đã chấm phim, hệ thống dùng hồ sơ hiện tại khi người dùng chọn Item-KNN, khi tài khoản chưa có trong SVD hoặc khi chế độ tự động phát hiện điểm mới. Nếu thiếu phim tương tự, hệ thống bổ sung phim phổ biến.
  4. Loại bỏ toàn bộ phim người dùng đã đánh giá và phim có `is_active = false`.
  5. Lưu lượt gợi ý vào `recommendation_events`. Phản hồi ghi phương pháp thực tế và lý do lựa chọn. Mỗi phim có thông tin riêng về nguồn gợi ý (`source`), điểm (`predicted_score`) và lời giải thích (`explanation`).

### 3.3. UC05 — Quản lý danh sách muốn xem (Watchlist)
- **Tác nhân:** `User`.
- **Tiền điều kiện:** Người dùng đã đăng nhập.
- **Luồng sự kiện chính:**
  1. Người dùng nhấn **"+ Muốn xem"** tại trang Chi tiết phim hoặc cập nhật ghi chú tại trang `/watchlist`.
  2. Backend lấy `user_id` từ JWT token (không nhận từ body để chống giả mạo chéo tài khoản), kiểm tra ràng buộc duy nhất `(user_id, movie_id)` và lưu vào `watchlist_items`.
  3. Khi người dùng nhấn **"Bỏ"**, hệ thống xóa bản ghi tương ứng của chính `user_id` đó.

### 3.4. UC10 — Huấn luyện, Kiểm tra & Phát hành mô hình
- **Tác nhân:** Quản trị viên (`Admin`).
- **Tiền điều kiện:** Đã đăng nhập tài khoản có vai trò `admin`; đã nhập dữ liệu MovieLens.
- **Luồng sự kiện chính:**
  1. Quản trị viên gửi cấu hình tham số (`svd_factors`, `svd_epochs`, `knn_k`, `pop_m`, `auto_activate`) qua `POST /api/admin/train`.
  2. Backend kiểm tra khóa `_train_lock` (nếu đang có job chạy thì trả `409 Conflict`, giữ nguyên mô hình đang hoạt động).
  3. Tạo bản ghi `training_runs` với `status = 'pending'`, kích hoạt tác vụ nền (`BackgroundTasks`).
  4. Tác vụ nền gộp đánh giá MovieLens (`ml:<source_user_id>`) và đánh giá web (`web:<user_id>`), huấn luyện cả 3 mô hình `PopularityRecommender`, `ItemKNNRecommender`, `SVDRecommender` và ghi vào thư mục tạm `<version>.tmp`.
  5. Hàm `validate_bundle()` kiểm tra điểm SVD trên tối đa 500 lượt chấm, đối chiếu mã phim trong SVD với cơ sở dữ liệu và kiểm tra Top-10 của một hồ sơ mẫu. Điểm phải hữu hạn và nằm trong khoảng 0,5–5,0. Danh sách SVD phải có kết quả. Cả SVD và Item-KNN đều phải loại phim đã chấm.
  6. Đổi tên thư mục tạm thành bản chính thức, tạo bản ghi `model_versions`. Nếu `auto_activate = true`, chuyển bản mới sang `active`, bản cũ sang `archived` và xóa cache gợi ý.
- **Luồng ngoại lệ:**
  - *E1 (Lỗi trong khi train hoặc kiểm tra thất bại):* Xóa thư mục `.tmp`, ghi thông báo lỗi vào `training_runs.message` (`status = 'failed'`), giữ nguyên phiên bản mô hình đang hoạt động.

---

## 4. Biểu đồ Hoạt động (Activity) & Tuần tự (Sequence)

### 4.1. Activity Diagram — Luồng Đánh giá & Phục vụ Gợi ý 3 nhánh

```mermaid
flowchart TD
  Start([Người dùng yêu cầu gợi ý Top-N]) --> CheckModel{Có mô hình active<br/>nạp thành công?}
  CheckModel -- Không --> FallbackDB[Tính Popularity trực tiếp từ CSDL<br/>fallback = true]
  CheckModel -- Có --> CheckProfile{Người dùng đã đăng nhập<br/>& có đánh giá?}
  CheckProfile -- Không --> PopModel[Dùng độ phổ biến<br/>Dự phòng nếu yêu cầu khác popular]
  CheckProfile -- Có --> CheckMethod{Phương pháp yêu cầu?}
  CheckMethod -- popular --> PopDirect[Dùng PopularityRecommender<br/>fallback = false]
  CheckMethod -- item_knn --> RunKNN[Chấm điểm trực tiếp từ hồ sơ hiện tại<br/>bằng ma trận tương đồng S của Item-KNN]
  CheckMethod -- auto / svd --> CheckSVD{Tài khoản có trong SVD?}
  CheckSVD -- Có --> Fresh{Chọn trực tiếp SVD<br/>hoặc điểm chưa thay đổi?}
  Fresh -- Có --> RunSVD[Dự đoán bằng SVD<br/>p_u · q_i + b_u + b_i + μ]
  Fresh -- Không --> RunKNN
  CheckSVD -- Không --> RunKNN
  RunKNN --> CheckEnough{Đủ N phim có<br/>láng giềng?}
  CheckEnough -- Thiếu --> PadPop[Bù các vị trí còn thiếu bằng Popularity<br/>fallback = true]
  CheckEnough -- Đủ --> FilterSeen[Loại phim đã đánh giá & phim ẩn]
  FallbackDB --> FilterSeen
  PopModel --> FilterSeen
  PopDirect --> FilterSeen
  RunSVD --> FilterSeen
  PadPop --> FilterSeen
  FilterSeen --> LogEvent[Ghi nhận RecommendationEvent & Trả kết quả]
```

### 4.2. Sequence Diagram — Chấm điểm và Lấy gợi ý cá nhân hóa

```mermaid
sequenceDiagram
  actor U as Người dùng (ReactJS)
  participant API as FastAPI Router
  participant Rec as RecommenderService
  participant Reg as ModelRegistry
  participant DB as PostgreSQL

  U->>API: PUT /api/ratings/{movie_id} (score, JWT)
  API->>DB: Upsert Rating + Cập nhật Movie(rating_count, rating_sum)
  API->>DB: Cập nhật User.ratings_updated_at = utcnow()
  DB-->>API: OK
  API-->>U: 200 OK (RatingOut)

  U->>API: GET /api/recommendations?method=auto&n=10
  API->>Rec: recommend(db, user, "auto", 10)
  Rec->>DB: SELECT movie_id, score FROM ratings WHERE user_id = u
  Rec->>Reg: get(db) -> (bundle, active_model_version)
  Note over Rec: ratings_updated_at > trained_at<br/>=> Tự động chọn nhánh Item-based KNN
  Rec->>Rec: knn.recommend_profile(profile) + knn.explain(profile)
  Rec->>DB: SELECT Movie info & INSERT RecommendationEvent
  Rec-->>API: served_method = item_knn, items, reason
  API-->>U: 200 OK (Top-10 kèm nguồn, điểm và giải thích từng phim)
```

### 4.3. Sequence Diagram — Quản trị viên Huấn luyện & Phát hành mô hình

```mermaid
sequenceDiagram
  actor A as Quản trị viên (ReactJS)
  participant API as AdminRouter
  participant BG as TrainingService (Background)
  participant DB as PostgreSQL
  participant FS as Disk (artifacts/models)

  A->>API: POST /api/admin/train (params, auto_activate=true)
  API->>DB: INSERT TrainingRun(status="pending")
  API->>BG: bg.add_task(run_training, run.id)
  API-->>A: 202 Accepted (TrainingRunOut)

  BG->>DB: UPDATE TrainingRun(status="running")
  BG->>DB: Đọc dataset_ratings ("ml:id") + ratings ("web:id")
  BG->>BG: Fit Popularity + ItemKNN + SVD
  BG->>FS: Lưu bundle.joblib vào thư mục tạm vYYYYMMDD.tmp
  BG->>BG: validate_bundle() (kiểm tra khoảng điểm, ID mapping, loại lịch sử)
  BG->>FS: Đổi tên vYYYYMMDD.tmp -> vYYYYMMDD
  BG->>DB: INSERT ModelVersion(status="active"), archive bản cũ
  BG->>DB: UPDATE TrainingRun(status="succeeded")
```

---

## 5. Thiết kế Cơ sở dữ liệu (CDM → LDM → PDM & Chuẩn hóa)

### 5.1. Sơ đồ Thực thể – Liên kết (ERD / PDM)

Hình 4.15–4.16 thể hiện hai nhóm quan hệ. [Hình 4.17](../../data/processed/figures/postgresql_database_diagram.png) là ảnh chụp sơ đồ 15 bảng trên PostgreSQL 17.11 từ pgAdmin 4. Bảng 4.5–4.9 mô tả năm bảng tiêu biểu. Phụ lục B tổng hợp các ràng buộc và 37 chỉ mục. Phụ lục C trình bày SQL tạo lược đồ. Phụ lục F đối chiếu chỉ mục, tổng điểm, tỷ lệ dự phòng và Top 3 theo thể loại bằng [sáu truy vấn chỉ đọc](../../backend/database/verify_movierec.sql).

Phụ lục A liệt kê 105 cột của 15 bảng, gồm cả bảng nối `movie_genres`. Trong lần chuyển dữ liệu tháng 12/2026, hệ thống giữ nguyên 100.836 lượt đánh giá MovieLens ở `dataset_ratings` và 38 lượt đánh giá web ở `ratings`, trong đó có 20 lượt kèm bình luận. Đây là số liệu tại thời điểm đối chiếu, có thể thay đổi khi người dùng tương tác.

```mermaid
erDiagram
  ROLES ||--o{ USERS : "phân quyền"
  USERS ||--o{ RATINGS : "đánh giá"
  USERS ||--o{ WATCHLIST_ITEMS : "lưu muốn xem"
  USERS |o--o{ IMPORT_JOBS : "khởi tạo"
  USERS |o--o{ TRAINING_RUNS : "kích hoạt"
  USERS |o--o{ RECOMMENDATION_EVENTS : "nhận gợi ý"

  MOVIES ||--o{ RATINGS : "được chấm trên web"
  MOVIES ||--o{ DATASET_RATINGS : "được chấm trong MovieLens"
  MOVIES ||--o{ WATCHLIST_ITEMS : "nằm trong"
  MOVIES ||--o| MOVIE_LINKS : "ánh xạ IMDb/TMDB"
  MOVIES ||--o{ MOVIE_GENRES : "thuộc"
  GENRES ||--o{ MOVIE_GENRES : "phân loại"

  DATASET_VERSIONS ||--o{ DATASET_RATINGS : "chứa"
  DATASET_VERSIONS |o--o{ IMPORT_JOBS : "kết quả nhập"
  MODEL_VERSIONS |o--o{ TRAINING_RUNS : "kết quả huấn luyện"

  ROLES {
    int id PK
    varchar name UK "user | admin"
    varchar description
  }
  USERS {
    int id PK
    varchar email UK
    varchar username UK
    varchar full_name
    varchar password_hash
    int role_id FK
    boolean is_active
    datetime created_at
    datetime ratings_updated_at
  }
  MOVIES {
    int id PK
    int movielens_id UK
    varchar title
    int year
    text overview
    varchar poster_url
    boolean is_active
    int rating_count "Denormalized cache"
    float rating_sum "Denormalized cache"
    datetime created_at
  }
  GENRES {
    int id PK
    varchar name UK
  }
  MOVIE_GENRES {
    int movie_id PK,FK
    int genre_id PK,FK
  }
  MOVIE_LINKS {
    int movie_id PK,FK
    varchar imdb_id
    int tmdb_id
  }
  RATINGS {
    int id PK
    int user_id FK
    int movie_id FK
    float score "0.5..5.0 step 0.5"
    text comment
    datetime created_at
    datetime updated_at
  }
  WATCHLIST_ITEMS {
    int id PK
    int user_id FK
    int movie_id FK
    varchar note
    datetime added_at
  }
  DATASET_VERSIONS {
    int id PK
    varchar name
    varchar source
    varchar file_sha256 UK
    int n_movies
    int n_ratings
    int n_users
    datetime imported_at
  }
  DATASET_RATINGS {
    int id PK
    int dataset_version_id FK
    int source_user_id
    int movie_id FK
    float score
    datetime rated_at
  }
  MODEL_VERSIONS {
    int id PK
    varchar version UK
    varchar path
    varchar status "ready | active | archived"
    json params
    json validation
    int n_users
    int n_items
    int n_ratings
    datetime trained_at
    datetime activated_at
  }
  IMPORT_JOBS {
    int id PK
    varchar status
    varchar source
    int dataset_version_id FK
    int rows_ok
    int rows_error
    text message
    int created_by FK
    datetime created_at
    datetime finished_at
  }
  TRAINING_RUNS {
    int id PK
    varchar status
    json params
    boolean auto_activate
    text message
    int model_version_id FK
    int created_by FK
    datetime created_at
    datetime started_at
    datetime finished_at
  }
  EVALUATION_RESULTS {
    int id PK
    varchar run_id
    varchar method
    varchar split
    json params
    float rmse
    float mae
    float precision_at_10
    float recall_at_10
    json extra
    datetime created_at
  }
  RECOMMENDATION_EVENTS {
    int id PK
    int user_id FK
    varchar requested_method
    varchar served_method
    varchar model_version
    boolean fallback
    int n_items
    datetime created_at
  }
```

Bảng `evaluation_results` lưu kết quả theo bộ ba duy nhất `(run_id, method, split)` và không có khóa ngoại. Cột `recommendation_events.model_version` lưu tên phiên bản tại thời điểm gợi ý.

### 5.2. Chứng minh Chuẩn hóa CSDL (1NF → 2NF → 3NF)
1. **Dạng chuẩn 1 (1NF):**
   - Trong file gốc `movies.csv` của MovieLens, cột `genres` lưu chuỗi đa trị dạng `"Action|Adventure|Sci-Fi"`.
   - Khi đưa vào PostgreSQL, thuộc tính đa trị này được tách thành bảng `genres(id, name)` và bảng liên kết nhiều–nhiều `movie_genres(movie_id, genre_id)`. Mọi thuộc tính trong tất cả 15 bảng đều nguyên tố (atomic) $\Rightarrow$ **Đạt 1NF**.
2. **Dạng chuẩn 2 (2NF):**
   - Bảng có khóa chính ghép là `movie_genres(movie_id, genre_id)` không có thuộc tính phi khóa nào phụ thuộc bộ phận vào một phần khóa chính. Tên thể loại nằm ở `genres`, tiêu đề phim nằm ở `movies`.
   - Các bảng `ratings`, `watchlist_items`, `dataset_ratings` có khóa chính đơn `id` và ràng buộc duy nhất `UNIQUE(user_id, movie_id)` $\Rightarrow$ **Đạt 2NF**.
3. **Dạng chuẩn 3 (3NF):**
   - Thông tin vai trò (`role.name`, `role.description`) được tách sang bảng `roles`, bảng `users` chỉ lưu khóa ngoại `role_id`, loại bỏ phụ thuộc bắc cầu `user_id → role_id → role_name`.
   - Thông tin liên kết ngoài (`imdb_id`, `tmdb_id`) được tách sang bảng `movie_links(movie_id, imdb_id, tmdb_id)`.
   - **Bộ đếm điểm phim.** Hai cột `rating_count` và `rating_sum` của bảng `movies` lưu số lượt chấm và tổng điểm từ MovieLens và website. Khi sắp xếp 9.742 phim ban đầu, hệ thống có thể dùng các giá trị này thay cho việc tổng hợp lại toàn bộ lượt chấm mỗi lần tải trang.
   - **Tách nguồn người dùng:** `dataset_ratings.source_user_id` lưu định danh ẩn danh của bộ dữ liệu nghiên cứu MovieLens, tách biệt hoàn toàn với `users.id` (tài khoản web thật), đảm bảo tài khoản đăng ký mới không bao giờ nhận nhầm lịch sử của người dùng MovieLens có cùng số thứ tự.
