# MovieRec — Website gợi ý phim cá nhân hóa

[![Kiểm thử và tái lập](https://github.com/Phanquocduy-23/movierec-ai-recommender/actions/workflows/ci.yml/badge.svg)](https://github.com/Phanquocduy-23/movierec-ai-recommender/actions/workflows/ci.yml)

**Đồ án cơ sở 2** của Phan Quốc Duy, MSSV 235019, lớp DH23TIN05, Trường Đại học Nam Cần Thơ. Giảng viên hướng dẫn ThS. Võ Văn Phúc.

Đề tài “Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng” so sánh bốn phương pháp trên MovieLens. Website cho phép tìm phim, chấm điểm, viết nhận xét và nhận danh sách gợi ý. Quản trị viên có thể huấn luyện lại, đổi phiên bản và xem kết quả thực nghiệm.

**[Báo cáo 6 chương (PDF)](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) · [Bản Word](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) · [Slide thuyết trình](docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) · [Tiến độ](docs/progress/PROGRESS.md)**

## Tìm tài liệu và mã nguồn

Trên máy tính, mở [00_Tra_cuu_MovieRec.html](00_Tra_cuu_MovieRec.html) để tìm tệp bằng tiếng Việt có dấu hoặc không dấu. Nếu đã cài đặt web, nhấp đúp [run_web.bat](run_web.bat) tại thư mục gốc.

| Bạn cần làm gì? | Mở ở đâu? |
| --- | --- |
| Tìm bản chính để in và thuyết trình | [Báo cáo 6 chương và slide](docs/) · [Ghi chú từng slide](docs/defense/SLIDE_THUYET_TRINH_DO_AN.md) |
| Xem lại các giai đoạn | [Mốc công việc](docs/progress/PROGRESS.md) · [Chương 1–2 đã gửi](docs/progress/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx) · [Tuần 1–6](docs/weekly/) |
| Chuẩn bị demo và bảo vệ | [Cài đặt và kịch bản G4.3](docs/defense/g43/) · [Câu hỏi phản biện](docs/defense/DEMO_AND_DEFENSE_QA.md) · [Đóng gói](docs/defense/TONG_HOP_DONG_GOI_DO_AN_235019.md) |
| Xem thiết kế và PostgreSQL | [Đặc tả và UML](docs/design/) · [Hình và sơ đồ](data/processed/figures/) · [SQL và DBML](backend/database/) · [Alembic](backend/alembic/versions/) |
| Sửa website | [Trang React](frontend/src/pages/) · [API FastAPI](backend/app/routers/) · [Xử lý nghiệp vụ](backend/app/services/) |
| Tìm thuật toán và dữ liệu | [Lõi gợi ý](recsys/) · [Huấn luyện](ml/) · [Notebook](notebooks/) · [Dữ liệu MovieLens](data/) · [Mô hình và kết quả](artifacts/) |
| Kiểm tra lại | [Kiểm thử Python](backend/tests/) · [Kiểm thử JavaScript](frontend/tests/) · [Công cụ báo cáo](scripts/reports/) · [Kiểm tra SQL](scripts/check_sql.py) |

Dùng bản chính trong `docs/` để in. Thư mục `exports/` chứa các bản sao do lệnh kiểm tra báo cáo tạo ra. Website lưu mô hình huấn luyện lại trong `artifacts/models/v*/`. Khi chuyển máy, chạy bước khởi tạo để đăng ký đường dẫn mô hình mới.

## Bản demo G4.3 trên Windows

[Tải mã nguồn ZIP](https://github.com/Phanquocduy-23/movierec-ai-recommender/archive/refs/heads/main.zip) · [Hướng dẫn cài đặt](docs/defense/g43/HUONG_DAN_CAI_DAT.md) ([PDF](docs/defense/g43/HUONG_DAN_CAI_DAT.pdf)) · [Kịch bản video 10 phút](docs/defense/g43/KICH_BAN_QUAY_DEMO.md) ([PDF](docs/defense/g43/KICH_BAN_QUAY_DEMO.pdf))

Dùng Windows x64, Python 3.14 x64 có lệnh `py`, Node.js 20 trở lên kèm npm, PostgreSQL 17 (đã thử với 17.11) và Internet khi cài lần đầu. Nếu máy đã cấu hình MovieRec, bạn vẫn mở `run_web.bat` như trước. Dùng bản giải nén riêng để quay với hồ sơ mẫu.

1. Giải nén vào thư mục trống. Đóng phiên web cũ trên cổng 8000 và 5173. Mở [CAI_DAT_DEMO.bat](CAI_DAT_DEMO.bat) một lần bằng tài khoản Windows thông thường.
2. Mở [KIEM_TRA_DEMO.bat](KIEM_TRA_DEMO.bat). Bản mới có 15 bảng, 9.742 phim, 100.836 đánh giá MovieLens, 38 lượt chấm mẫu trên web, 4 tài khoản và 1 mô hình đang hoạt động.
3. Mở [run_web.bat](run_web.bat), vào [MovieRec](http://127.0.0.1:5173) rồi bấm **Đăng nhập**. Nhập tên tài khoản và mật khẩu theo [bảng tài khoản mẫu](backend/AUTHENTICATION_SETUP.md). Những lần sau chỉ cần bước này.
4. Khi quay xong, nhấn `Ctrl+C` ở cả hai cửa sổ web rồi chạy [DUNG_CSDL_DEMO.bat](DUNG_CSDL_DEMO.bat). Lần mở sau vẫn giữ dữ liệu của bản demo.

Bộ cài tạo cụm PostgreSQL riêng trong `.demo/` trên `127.0.0.1`, ưu tiên cổng 55433, và sinh khóa trong `backend/.env`. Giữ nguyên đường dẫn sau khi cài. Chỉ chia sẻ ZIP gốc. Không chạy thêm các bước cài thủ công hoặc Docker bên dưới trong cùng bản demo.

## Chạy trên Windows với PostgreSQL

Khi đã cấu hình xong, nhấp đúp `run_web.bat` để mở [MovieRec](http://127.0.0.1:5173). Trình khởi động kiểm tra PostgreSQL trước khi bật FastAPI và Vite. Có thể xem [trạng thái CSDL](http://127.0.0.1:8000/api/health) và [tài liệu API](http://127.0.0.1:8000/docs). Không cần nhập lại dữ liệu mỗi lần mở web.

### Cài thủ công lần đầu

Dùng Python 3.14, Node.js 20 trở lên và PostgreSQL (bản 17.11 trong báo cáo). Chạy PowerShell tại thư mục gốc của dự án.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
npm.cmd --prefix frontend ci
```

Chuẩn bị một CSDL PostgreSQL trống và tài khoản riêng có quyền tạo bảng. Với máy mới, sao chép [mẫu cấu hình](backend/.env.example) thành `backend/.env`, đặt `DATABASE_URL` theo tài khoản thực tế và tạo `JWT_SECRET` riêng. Máy đã chạy SQLite cần làm theo phần chuyển dữ liệu bên dưới để giữ nguyên khóa JWT.

Nếu dùng dịch vụ PostgreSQL của Windows, chỉ cần bảo đảm dịch vụ đang chạy. Với cụm PostgreSQL riêng trên máy, có thể đặt `MOVIEREC_PGDATA` trỏ đến thư mục dữ liệu đã khởi tạo và `MOVIEREC_PGBIN` trỏ đến thư mục chứa `pg_ctl.exe`. Khi đó `run_web.bat` sẽ tự khởi động cụm nếu cần. Cổng trong `DATABASE_URL` phải trùng với cổng của cụm.

**Chỉ khi thiết lập demo mới**, chạy các lệnh sau để nhập MovieLens, tạo tài khoản mẫu, huấn luyện mô hình và mở web.

```powershell
.\.venv\Scripts\python.exe scripts/setup_and_seed.py --database postgresql
.\run_web.bat
```

### Chuyển dữ liệu SQLite hiện có

1. Dừng web và các tác vụ ghi. Sao lưu `backend/.env`, tệp SQLite và thư mục mô hình đang dùng trong `artifacts/models/` ra ngoài kho Git.
2. Khởi động PostgreSQL và chỉ thay `DATABASE_URL` trong `backend/.env` để trỏ đến CSDL trống. Nếu đã đặt biến môi trường cùng tên, kiểm tra giá trị vì biến này được ưu tiên.
3. Chạy hai lệnh dưới đây. Chỉnh đường dẫn `--source` nếu tệp SQLite nằm ở vị trí khác.

```powershell
.\.venv\Scripts\python.exe scripts/migrate_sqlite_to_postgres.py --source data/movierec.db
.\.venv\Scripts\python.exe scripts/migrate_sqlite_to_postgres.py --source data/movierec.db --verify-only
```

Công cụ chỉ đọc SQLite, kiểm tra tính toàn vẹn và khóa ngoại, sao chép 15 bảng theo quan hệ phụ thuộc, đồng bộ bộ đếm ID rồi đối chiếu từng dòng theo khóa chính trước khi xác nhận giao dịch. Nếu đích đã có bảng, chỉ được đối chiếu. Giữ nguyên vị trí tệp mô hình vì đường dẫn được lưu trong `model_versions`. Không chạy lại bước tạo demo trên dữ liệu đã chuyển.

Sau khi đối chiếu thành công, mở `run_web.bat`. Nếu chuyển thất bại, khôi phục cấu hình cũ trước khi bật lại web. Từ lúc sử dụng PostgreSQL, các thay đổi mới chỉ ghi vào PostgreSQL. SQLite chỉ còn là bản lưu tại thời điểm chuyển.

### Chạy bằng Docker Compose

Docker Compose và GitHub Actions dùng `postgres:17.11-alpine`, cùng phiên bản PostgreSQL 17.11 với Windows. Docker dùng Python 3.11, Node.js 20 và ổ dữ liệu riêng `pgdata17`. Số liệu trong Bảng 5.5 được đo trên Windows. Mở web bằng `run_web.bat` vẫn dùng `backend/.env` và CSDL trên máy.

**Nếu đã có dữ liệu trong PostgreSQL 16 trên Docker**, làm theo [hướng dẫn nâng cấp](#nang-cap-docker) trước khi chạy `docker compose up`. Giữ nguyên tệp `.env` ở thư mục gốc, thư mục `artifacts/models/` và tên dự án Compose.

**Chỉ khi tạo demo Docker mới**, tạo `.env` theo [mẫu Docker](.env.example). Lệnh đầu tạo hai giá trị ngẫu nhiên. Nếu tệp đã tồn tại, giữ cấu hình hiện có. Chỉ chạy `seed all` một lần trên CSDL mới.

```sh
python -c "import secrets; open('.env','x').write('POSTGRES_PASSWORD='+secrets.token_hex(24)+'\nJWT_SECRET='+secrets.token_hex(32)+'\n')"
docker compose up -d --build --wait
docker compose exec backend python -m app.scripts.seed all
```

Mở [trang demo](http://127.0.0.1:5173). Các cổng mặc định trên máy là 5173 cho giao diện, 8000 cho API và 55432 cho PostgreSQL. Nếu trùng cổng, chỉnh các biến trong mẫu rồi chạy lại Compose. Dùng `docker compose down` để dừng và giữ dữ liệu. Các lần chạy sau chỉ cần `docker compose up -d --wait`.

<a id="nang-cap-docker"></a>

#### Nâng cấp Docker từ PostgreSQL 16 lên 17.11

Theo [hướng dẫn nâng cấp PostgreSQL](https://www.postgresql.org/docs/17/upgrading.html), xuất dữ liệu từ ổ `pgdata` rồi phục hồi vào ổ mới `pgdata17`. Giữ ổ cũ để có thể quay lại. Không gắn ổ cũ vào PostgreSQL 17 và không chạy lại `seed all`.

Chạy tại thư mục gốc bằng PowerShell 7.4 trở lên, với tệp Compose mới và container PostgreSQL 16 còn chạy. Nếu chỉ còn ổ `pgdata`, dùng [tệp Compose cũ](https://github.com/Phanquocduy-23/movierec-ai-recommender/blob/fb93df66665e8a2a088e8845bb3199fefa10a5ac/docker-compose.yml) để mở lại đúng ổ này trước. Dừng mọi tác vụ ghi khác và sao lưu riêng `.env` cùng thư mục mô hình.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$psql = @('exec','-T','postgres','psql','-X','-qAt','-U','postgres','-d','movierec')
if ((docker compose @psql -c 'SHOW server_version_num') -notmatch '^16\d{4}$') { throw 'Cần PostgreSQL 16' }
docker compose stop frontend backend
$check = Get-Content -Raw -Encoding utf8 scripts/check_postgres_data.sql
$before = $check | docker compose @psql
if (@($before -match '^table\|').Count -ne 15) { throw 'Kiểm tra lại ổ nguồn' }
New-Item -ItemType Directory -Path backups -Force | Out-Null
$dump = "./backups/movierec16-$(Get-Date -Format yyyyMMdd-HHmmss).dump"
docker compose exec -T postgres pg_dump -U postgres -d movierec -Fc -f /tmp/movierec16.dump
docker compose cp postgres:/tmp/movierec16.dump $dump
$hash = docker compose exec -T postgres sha256sum /tmp/movierec16.dump
if ((Get-FileHash $dump).Hash -ne ($hash -split ' ')[0]) { throw 'Bản sao bị lỗi' }
docker compose stop postgres
docker compose up -d --wait postgres
if ((docker compose @psql -c 'SHOW server_version_num') -ne '170011') { throw 'Sai phiên bản đích' }
if ((docker compose @psql -c "SELECT count(*) FROM pg_tables WHERE schemaname='public'") -ne '0') { throw 'Đích đã có bảng' }
docker compose cp $dump postgres:/tmp/movierec16.dump
docker compose exec -T postgres pg_restore -U postgres -d movierec --single-transaction --exit-on-error /tmp/movierec16.dump
$after = $check | docker compose @psql
if (Compare-Object $before $after) { throw 'Dữ liệu hoặc bộ đếm ID chưa khớp' }
docker compose up -d --build --wait
```

[Tệp SQL chỉ đọc](scripts/check_postgres_data.sql) đối chiếu số dòng, mã băm nội dung từng bảng và trạng thái các bộ đếm ID. Nếu có lỗi, dừng tại bước đó và giữ bản sao trong `backups/`. Khi chưa phát sinh dữ liệu mới, có thể dừng Compose rồi dùng lại tệp Compose cũ với ổ `pgdata`.

## Kịch bản demo

Nhập tên tài khoản và mật khẩu vào biểu mẫu rồi bấm **Đăng nhập**. Đăng xuất trước khi chuyển sang hồ sơ khác. Xem [thông tin đăng nhập của bốn tài khoản mẫu](backend/AUTHENTICATION_SETUP.md). Chỉ dùng chúng trong bản demo cục bộ.

| Tài khoản | Cách kiểm tra |
|---|---|
| `demo_new` | Bắt đầu bằng phim phổ biến. Chấm một phim rồi xem cách Item-KNN thay đổi gợi ý. |
| `demo_action` và `demo_romance` | So sánh thứ tự và nội dung danh sách của hai hồ sơ đã được học. Có thể có phim chung. Các phim đã chấm được loại bỏ. |
| `admin` | Mở **Kết quả thực nghiệm**. Chọn lần chạy đầy đủ để xem ba bảng và bốn biểu đồ. |

Ở chế độ tự động, hồ sơ đã được SVD học và chưa thay đổi sẽ dùng SVD. Khi người dùng thêm hoặc sửa điểm, Item-KNN xử lý hồ sơ mới đến lần huấn luyện kế tiếp. Người chưa chấm hoặc hệ thống chưa phát hành mô hình dùng độ phổ biến. Không có ngưỡng cố định 5 phim.

Web học từ MovieLens cùng điểm của tài khoản demo. Chương 5 đo riêng trên dữ liệu MovieLens đã chia theo thời gian. [Mô tả luồng gợi ý](backend/app/services/recommender.py) · [Hướng dẫn trình diễn](docs/defense/DEMO_AND_DEFENSE_QA.md)

### Đối chiếu SQL và thống kê quản trị

Trên trang **Quản trị → Thống kê**, chọn thể loại để xem tối đa ba phim đang hiển thị có ít nhất 50 lượt chấm. Hệ thống xếp theo điểm trung bình của MovieLens và web trước khi làm tròn. Nếu bằng điểm, phim có nhiều lượt chấm hơn đứng trước, sau đó đến mã phim nhỏ hơn.

**Tỷ lệ dự phòng AI** bằng 100 × số lượt có `fallback = true` chia cho toàn bộ lượt gợi ý đã ghi, kể cả khách. Bảng bên dưới tính lại tỷ lệ cho từng cặp phương pháp yêu cầu và phục vụ. Chế độ tự động chọn SVD có thể là một lượt bình thường. Nếu chưa có nhật ký, API trả về `null` cho tỷ lệ. Con số 25% trong [Phụ lục F](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=104) chỉ ứng với bốn lượt thử ngày 24/12/2026.

Trong pgAdmin, mở [sáu truy vấn chỉ đọc](backend/database/verify_movierec.sql) trên CSDL MovieRec. Hai câu đầu kiểm tra 15 bảng và 37 chỉ mục (15 khóa chính, 8 ràng buộc UNIQUE và 14 chỉ mục riêng, trong đó có 3 chỉ mục duy nhất). Hai câu tiếp kiểm tra TC07 và tổng điểm từng phim. Hai câu cuối đối chiếu tỷ lệ dự phòng và Top 3. [Slide 16](docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=16) minh họa kết quả.

**CSDL có sẵn.** Sao lưu trước và kiểm tra đúng `DATABASE_URL` trong thư mục `backend`. Bản 0002 thống nhất 37 chỉ mục. Bản 0003 đặt 30 giá trị mặc định cho các lần thêm mới, gồm 11 mốc thời gian UTC, giữ nguyên bản ghi cũ. Lệnh `create_all` và tệp [SQL](backend/database/schema_movierec.sql) chỉ khởi tạo bảng còn thiếu.

- Với CSDL trống do Alembic quản lý hoặc đã có mốc `0001_initial` hay `0002_align_indexes`, chạy `python -m alembic upgrade head`. Kiểm tra `python -m alembic current` trả về `0003_server_defaults`.
- Với bản cũ chưa có mốc, chỉ dùng `python -m alembic stamp 0002_align_indexes` nếu đã đối chiếu đúng cấu trúc 0002 (gồm 37 chỉ mục, 3 chỉ mục duy nhất khai báo riêng). Bản SQL cũ có 40 chỉ mục cần đối chiếu cấu trúc 0001 và dùng `python -m alembic stamp 0001_initial`. Sau đó chạy `python -m alembic upgrade head`. Nếu chưa biết nguồn lược đồ, kiểm tra trên bản sao trước khi đánh dấu mốc.
- Bản cài mới dùng SQLAlchemy đã có sẵn các mặc định. Mẫu truy vấn kiểm tra trên PostgreSQL dưới đây loại các giá trị do dãy số tự tăng tạo ra. Kết quả dự kiến là 30 cột trên 10 bảng.

```sql
SELECT COUNT(*) AS defaults, COUNT(DISTINCT table_name) AS tables
FROM information_schema.columns
WHERE table_schema = 'public' AND table_name <> 'alembic_version'
  AND column_default IS NOT NULL AND column_default NOT LIKE 'nextval(%';
```

Sau khi nâng cấp, chạy lại hai truy vấn đầu. Chỉ đếm bảng nghiệp vụ, loại trừ `alembic_version`. Lệnh `python scripts/check_sql.py` ở thư mục gốc kiểm tra ba cách tạo lược đồ, thứ hạng và tỷ lệ dự phòng trong các schema tạm trên `MOVIEREC_TEST_POSTGRES_URL` có tên CSDL kết thúc bằng `_test`.

## Tái lập Chương 5

Dùng môi trường ảo đã kích hoạt. [Notebook 01](notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb) kiểm tra dữ liệu gốc và phần giao của các tập. [Notebook 02](notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) tự tạo dữ liệu, xây dựng mô hình cơ sở, huấn luyện đủ bốn phương pháp, thử 18 cấu hình và lưu các mô hình. Lệnh kiểm tra mở hai kernel mới.

```sh
python -m pip install -r notebooks/requirements.txt
python scripts/check_notebooks.py
python scripts/verify_experiments.py
```

Thêm `--save` vào lệnh chạy notebook khi cần cập nhật kết quả hiển thị trong hai tệp. Để chạy trực tiếp từ các tập đã chia, dùng `python ml/train_evaluate.py`. Lệnh `python ml/train_evaluate.py --quick` chỉ dùng để chạy thử 4 cấu hình. **Dùng lần chạy đầy đủ khi so sánh với báo cáo.**

Mỗi lần chạy lưu CSV, thông tin cấu hình, biểu đồ và thư mục `models/` trong `artifacts/experiments/<mã_lần_chạy>/`. Mỗi tệp `.pkl` tạo mới gắn với lần chạy riêng. Bản tham chiếu đi kèm repo gồm [kết quả ngày 28/11/2026](artifacts/experiments/20261109-224136/run_info.json) và [bốn mô hình](artifacts/models/model_manifest.json). Tên thư mục cũ được giữ để bảo toàn liên kết tới lần chạy có mã `20261128-225013`.

### Dữ liệu và chỉ số

[MovieLens Latest Small](data/raw/ml-latest-small/README.txt) do GroupLens cung cấp gồm 610 người dùng, 9.742 phim và 100.836 lượt đánh giá. Chia theo thời gian từng người dùng được 70.580 lượt huấn luyện, 15.145 lượt xác thực, 15.111 lượt kiểm tra. Danh mục gồm 9.724 phim đã có đánh giá và 18 phim chưa có đánh giá. MovieLens ghi nhận 19 thể loại. Có 34 phim mang nhãn `(no genres listed)`, được giữ trong danh mục nhưng không gán thể loại khi nhập dữ liệu. Có 1.236 lượt kiểm tra liên quan đến phim chưa xuất hiện ở hai tập đầu. RMSE và MAE dùng 13.875 lượt hợp lệ. Xếp hạng dùng 582 người dùng có ít nhất một phim từ 4 sao.

| Phương pháp | RMSE | MAE | Precision@10 | Recall@10 | Độ phủ | RMSE kiểm định chéo 3 phần |
|---|---:|---:|---:|---:|---:|---:|
| Trọng số Bayes | 0,9743 | 0,7545 | 1,91% | 2,14% | 0,43% | 0,9518 ± 0,0034 |
| User-KNN | 0,9200 | 0,7090 | **5,52%** | **6,89%** | 4,09% | 0,9057 ± 0,0030 |
| Item-KNN | 0,9120 | 0,6969 | 4,35% | 4,94% | **21,77%** | 0,8975 ± 0,0026 |
| Biased SVD | **0,8721** | **0,6710** | 2,84% | 2,62% | 1,98% | 0,8585 ± 0,0027 |

| Phương pháp | Cấu hình đã chọn | RMSE trước | RMSE sau | Giảm |
|---|---|---:|---:|---:|
| Trọng số Bayes | m = 5 | 1,0220 | 0,9743 | 4,66% |
| User-KNN | k = 40, β = 2 | 0,9666 | 0,9200 | 4,83% |
| Item-KNN | k = 60, β = 2 | 0,9710 | 0,9120 | 6,08% |
| Biased SVD | f = 15, E = 20, λ = 0,02 | 0,8741 | 0,8721 | 0,23% |

Biased SVD ước lượng độ lệch người dùng và phim, sau đó dùng `scipy.sparse.linalg.svds` để phân rã ma trận phần dư. Tất cả cấu hình được chọn trên tập xác thực. Kiểm định chéo được thực hiện trên hai tập đầu sau khi chọn tham số. Mô hình web dùng mặc định các tham số đã chọn của ba phương pháp phục vụ. User-KNN được giữ làm đối chứng ngoại tuyến.

Trang xếp hạng và chi tiết phim dùng trọng số Bayes mặc định `m = 5` theo Bảng 5.2. Trung bình chung trên web lấy từ các phim đang hiển thị, gồm cả điểm thành viên. Thực nghiệm chỉ dùng dữ liệu MovieLens và tính trung bình trên phần dữ liệu dùng để huấn luyện.

[Tệp đặc trưng](artifacts/baseline/baseline_report.md) mô tả 26 trường ngoài mã phim. Ma trận nhúng khảo sát ở G2.3 có 25 chiều cho 8.604 phim đã được chấm trong hai tập đầu. Biased SVD trong Bảng 5.2 dùng 15 nhân tố sau bước chọn tham số.

[Kết quả tập kiểm tra](artifacts/experiments/20261109-224136/test_results.csv) · [Kiểm định chéo](artifacts/experiments/20261109-224136/cv_results.csv) · [Trước và sau tối ưu](artifacts/experiments/20261109-224136/before_after_optimization.csv)

![Sai số dự đoán trên tập kiểm tra](artifacts/experiments/20261109-224136/figures/rating_metrics.png)

### Khi nào SVD dự đoán sai?

Trên 13.875 lượt đủ điều kiện, Biased SVD dự đoán lệch tối đa 1 sao ở 10.799 lượt (77,83%). Trong 438 lượt sai trên 2 sao, 374 lượt (85,39%) thuộc nhóm người xem chấm từ 0,5 đến 2 sao. Ở nhóm này, mô hình dự đoán cao hơn điểm thật trung bình 1,3901 sao.

Với người dùng 43, SVD dự đoán đúng 5 sao cho *Bonnie and Clyde* (1967). Sau khi giới hạn điểm, 333 phim cùng đạt 5 sao. Thuật toán giữ thứ tự ban đầu của các phim bằng điểm nên phim đứng thứ 43. Ví dụ này cho thấy dự đoán đúng điểm vẫn có thể bỏ sót phim trong Top 10. Trên toàn tập kiểm tra, SVD có RMSE thấp nhất và User-KNN dẫn đầu về Recall@10.

Xem [mục 5.4 của báo cáo](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74), [Notebook 02](notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) và [ghi chú slide 9–10](docs/defense/SLIDE_THUYET_TRINH_DO_AN.md).

## Kiểm thử và tài liệu

```sh
python -m pytest backend/tests -q
npm --prefix frontend test
npm --prefix frontend run build
python -m pip install -r scripts/reports/requirements.txt
python scripts/reports/generate_qd309_reports.py
python scripts/reports/prediction_errors.py --check-report
python scripts/reports/generate_weekly_report_tuan1.py
python scripts/reports/generate_weekly_report_tuan2.py
python scripts/reports/generate_weekly_reports_g23_to_g33.py
python scripts/reports/generate_slides_pdf.py
```

Ngày 26/12/2026, MovieRec đạt **34/34 ca pytest** trên PostgreSQL 17.11 và **5/5 ca JavaScript**. [Mục 5.2 của báo cáo](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=61) ghi riêng kết quả hai bộ kiểm thử. Phụ lục E liệt kê các ca gốc. Bảng G.1 trình bày 8 ca bổ sung.

| Mã ca | Phạm vi | Nơi đối chiếu |
|---|---|---|
| TC01–TC16 | Xác thực, phân quyền, nhập dữ liệu, đánh giá, gợi ý và quản trị | [16 ca API](backend/tests/test_api.py), Bảng 5.6–5.8 |
| TC17 | Hoàn tác khi lỗi và đối chiếu dữ liệu sau chuyển đổi | [Chuyển sang PostgreSQL](backend/tests/test_postgres_migration.py), Bảng 5.9 |
| TC18–TC22 | Kiểm tra công thức, chia tập và loại phim đã chấm | [5 ca thuật toán](backend/tests/test_recsys.py), Bảng 5.9 |
| TC23–TC26 | Kết quả thực nghiệm, tham số mặc định và cấu hình kết nối | [4 ca báo cáo và cấu hình](backend/tests/test_report.py), Bảng 5.10 |
| TC27–TC34 | Phiên, giới hạn đăng nhập, kiểm tra nguồn, tệp ZIP | [8 ca bổ sung](backend/tests/test_session_upload.py), Bảng G.1 |
| JS01–JS05 | Sao lưu, khôi phục, xử lý lỗi và lịch sử xem | [5 ca JavaScript](frontend/tests/profileBackup.test.js), Bảng 5.11 |

JS01 đọc ba trang để khôi phục **401 đánh giá** và 101 phim muốn xem. Lần thử trực tiếp trên Chrome dùng **201 đánh giá**, 101 phim muốn xem và một phim vừa xem. Khi chuyển và phục hồi dữ liệu ngày 15–16/12/2026, cả 142.519 dòng trong 15 bảng khớp với nguồn, gồm 100.836 lượt chấm MovieLens và 38 lượt trên web (20 lượt kèm bình luận).

Chạy `python scripts/reports/prediction_errors.py` để xem kết quả JSON. Chương trình đối chiếu mã băm của ba tập dữ liệu, huấn luyện lại bốn phương pháp theo cấu hình `20261128-225013` và kiểm tra RMSE, MAE của cả bốn cùng các chỉ số xếp hạng của SVD. Thêm `--check-report` để so sánh từng dòng của Bảng 5.12–5.15, gồm phân bố sai số, nhóm điểm thật, số lượt chấm theo phim và ba ví dụ xếp hạng. Lệnh giữ nguyên các mô hình đã lưu.

Mặc định Pytest chạy trên SQLite tạm và bỏ qua bài cần PostgreSQL. Để chạy đủ 26 bài, đặt biến môi trường `MOVIEREC_TEST_POSTGRES_URL` trỏ đến CSDL PostgreSQL kiểm thử có tên kết thúc bằng `_test` rồi chạy lại Pytest. Bộ kiểm thử tạo và tự dọn các schema riêng. GitHub Actions chạy cả hai chế độ.

Bản Chương 1–2 trong `docs/progress/` lưu nội dung đã gửi ở giai đoạn đầu. Lệnh `python scripts/reports/generate_qd309_reports.py` kiểm tra hai bản Word, mục lục, dữ liệu, UML, thiết kế 15 bảng và Bảng 5.1–5.3. Lệnh cũng đối chiếu ngày kiểm thử, số ca Python và JavaScript cùng các bảng trích lại ở tuần 4–6 trước khi sao chép hai bản Word đã duyệt vào `exports/`. GitHub Actions chạy riêng bước tính lại sai số và đối chiếu với Bảng 5.12–5.15.

Khi thay hình trong bản 6 chương, chạy `python scripts/reports/system_figures.py` để trích Hình 2.1–2.2, 4.1–4.17 và D.1–D.5 vào `data/processed/figures/` rồi chạy lại bước kiểm tra. Lệnh trích hình giữ nguyên file Word. Các lệnh tạo báo cáo tuần ghi trực tiếp vào `docs/weekly/`. Lệnh tạo slide cập nhật PDF trong `docs/`.

Hệ thống có **15 bảng**, gồm bảng nối `movie_genres`. [Lược đồ SQL](backend/database/schema_movierec.sql) · [DBML](backend/database/movierec_schema.dbml) · [Phân tích và thiết kế](docs/design/SYSTEM_DESIGN_UML_AND_DB.md) · [Phân công dữ liệu](backend/ENTITY_OWNERSHIP.md) · [Kiểm thử tự động](.github/workflows/ci.yml)

## Vận hành bản G4.3 trên máy cá nhân

Chỉ dùng tài khoản mẫu trên máy riêng. Mật khẩu mẫu có trong hướng dẫn cài đặt. Không mở máy chủ demo ra Internet. Khi triển khai ở môi trường khác, bỏ tài khoản mẫu và dùng HTTPS. Web dùng cookie HttpOnly, SameSite Strict và đường dẫn `/api`. Các công cụ gọi API riêng vẫn có thể dùng Bearer. Phiên và bộ đếm đăng nhập được giữ trong một tiến trình API. Khởi động lại API sẽ buộc đăng nhập lại. Nhiều tiến trình cần dùng kho phiên và bộ đếm chung.

Sau 5 lần sai liên tiếp trong cửa sổ 5 phút, lần thử tiếp theo bị giới hạn. Tệp nhập MovieLens giới hạn 16 MiB nén, 64 MiB giải nén và 32 mục. Chỉ movies.csv, ratings.csv và links.csv được dùng. Trên bản Windows cài mới, tài khoản chạy ứng dụng không sở hữu các bảng, không có quyền tạo bảng hay TRUNCATE.

### Sao lưu và phục hồi PostgreSQL

Tệp JSON của hồ sơ chỉ chứa dữ liệu cá nhân. Để sao lưu cả cơ sở dữ liệu, chạy lệnh sau ở thư mục gốc trong PowerShell với công cụ PostgreSQL 17. Dùng pgpass hoặc PGPASSWORD của phiên làm việc. Không ghi mật khẩu vào mã nguồn. Ví dụ này dùng máy chủ riêng ở cổng 5432. Với bản G4.3, thay cổng theo `.demo/port`, thay tên nguồn bằng `movierec_demo` và dùng tài khoản `demo_app` khi sao lưu.

```powershell
.\scripts\backup_restore.ps1 -Action backup -DbName movierec -DbUser movierec -DbPort 5432 -File .\movie.dump
.\scripts\backup_restore.ps1 -Action restore -DbName movierec -DbUser movierec -TargetDb movierec_restore -DbPort 5432 -File .\movie.dump
```

Chuẩn bị trước một cơ sở dữ liệu đích trống riêng và dùng tài khoản có quyền tạo đối tượng tại đích. Công cụ từ chối ghi đè tệp, phục hồi trùng tên nguồn hoặc đích đã có bảng. Bản sao dạng custom được phục hồi trong một giao dịch. Đối chiếu các bảng, chỉ mục, dữ liệu và giá trị bộ đếm rồi cấp quyền cho ứng dụng tại đích khi cần. Không đưa bản sao lên GitHub. Tệp SQL văn bản từ các phiên bản cũ cần được nạp bằng psql trên cơ sở dữ liệu trống khác. Sao lưu riêng các tệp mô hình và cấu hình cục bộ.

Ngày 26/12/2026, lần phục hồi thử trên bản cài sạch khớp 142.436 dòng, 15 bảng, 37 chỉ mục và 13 bộ đếm. Số dòng thay đổi theo nhật ký và thao tác của người dùng. Xem Phụ lục G của báo cáo sáu chương.
