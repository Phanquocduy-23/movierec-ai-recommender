# MovieRec — Website gợi ý phim cá nhân hóa

[![Kiểm thử và tái lập](https://github.com/Phanquocduy-23/movierec-ai-recommender/actions/workflows/ci.yml/badge.svg)](https://github.com/Phanquocduy-23/movierec-ai-recommender/actions/workflows/ci.yml)

**Đồ án cơ sở 2** của Phan Quốc Duy, MSSV 235019, lớp DH23TIN05, Trường Đại học Nam Cần Thơ. Giảng viên hướng dẫn ThS. Võ Văn Phúc.

Đề tài “Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng” so sánh bốn phương pháp trên MovieLens. Website cho phép tìm phim, chấm điểm, viết nhận xét và nhận danh sách gợi ý. Quản trị viên có thể huấn luyện lại, đổi phiên bản và xem kết quả thực nghiệm.

[Báo cáo 6 chương](docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx) · [Chương 1–2](docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTienDo_Chuong1_Chuong2.docx) · [Slide thuyết trình](docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf) · [Sản phẩm từng tuần](PROGRESS.md)

## Tìm tài liệu và mã nguồn

- [Báo cáo tuần 1–6](docs/weekly/) · [Đặc tả, UML và CSDL](docs/design/) · [Hướng dẫn demo và đóng gói](docs/defense/) · [Ghi chú thuyết trình](docs/defense/SLIDE_THUYET_TRINH_DO_AN.md)
- [Giao diện React](frontend/src/) và [API FastAPI](backend/app/) dùng các mô hình do [thư viện gợi ý](recsys/) triển khai. [Quy trình thực nghiệm](ml/) và [notebook](notebooks/) dùng cùng thư viện.
- [Dữ liệu](data/) và [kết quả tham chiếu](artifacts/) phục vụ kiểm tra Chương 5. Bản chạy web lưu riêng trong `artifacts/models/v*/`. Khi chuyển sang máy khác, chạy bước khởi tạo để đăng ký đường dẫn mô hình trên máy mới.

## Chạy thử trên Windows

Dùng Python 3.14 và Node.js 20 trở lên. Bản thực nghiệm trong báo cáo dùng Python 3.14.7. Các lệnh PowerShell sau chạy tại thư mục gốc sau khi tải mã nguồn. Bộ dữ liệu đã có sẵn trong repo.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe scripts/setup_and_seed.py
npm.cmd --prefix frontend ci
.\run_web.bat
```

Mở [website trên máy](http://127.0.0.1:5173) và [tài liệu API](http://127.0.0.1:8000/docs). Trình khởi tạo dùng SQLite trong `data/movierec.db`, nhập MovieLens, tạo tài khoản mẫu và huấn luyện mô hình phục vụ web. Nó giữ nguyên `backend/.env` và các kết quả ngoại tuyến. Nếu có sẵn cấu hình PostgreSQL, dùng lựa chọn bên dưới.

Có thể khởi động thủ công từ thư mục gốc trong hai cửa sổ dòng lệnh, sau khi kích hoạt môi trường ảo.

```sh
python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
npm --prefix frontend run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

**PostgreSQL.** Chuẩn bị cơ sở dữ liệu và tài khoản riêng có quyền tạo bảng. Đặt `DATABASE_URL` trong môi trường hoặc `backend/.env`. Chạy `python scripts/setup_and_seed.py --database postgresql`. Chương trình không tự tạo tài khoản PostgreSQL.

### Chạy bằng Docker Compose

Docker dùng PostgreSQL 16, Python 3.11 và Node.js 20. Lần đầu, tạo tệp `.env` ở thư mục gốc dựa theo [mẫu Docker](.env.example). Lệnh dưới đây tạo hai giá trị ngẫu nhiên và dừng nếu tệp đã tồn tại. Khi đã có `.env`, giữ lại mật khẩu của ổ dữ liệu PostgreSQL hiện tại và bổ sung biến còn thiếu. Tệp `backend/.env` chỉ dùng cho cách chạy trực tiếp.

```sh
python -c "import secrets; open('.env','x').write('POSTGRES_PASSWORD='+secrets.token_hex(24)+'\nJWT_SECRET='+secrets.token_hex(32)+'\n')"
docker compose up -d --build --wait
docker compose exec backend python -m app.scripts.seed all
```

Mở [trang demo](http://127.0.0.1:5173). Các cổng mặc định trên máy là 5173 cho giao diện, 8000 cho API và 55432 cho PostgreSQL. Nếu trùng cổng, chỉnh các biến trong mẫu rồi chạy lại Compose. Dùng `docker compose down` để dừng và giữ dữ liệu. Các lần chạy sau chỉ cần `docker compose up -d --wait`.

## Kịch bản demo

Ở trang đăng nhập, chọn tài khoản mẫu. Chỉ sử dụng các tài khoản và cơ sở dữ liệu demo ở môi trường cục bộ.

| Tài khoản | Cách kiểm tra |
|---|---|
| `demo_new` | Bắt đầu bằng phim phổ biến. Chấm một phim rồi xem cách Item-KNN thay đổi gợi ý. |
| `demo_action` và `demo_romance` | So sánh thứ tự và nội dung danh sách của hai hồ sơ đã được học. Có thể có phim chung. Các phim đã chấm được loại bỏ. |
| `admin` | Mở **Kết quả thực nghiệm**. Chọn lần chạy đầy đủ để xem ba bảng và bốn biểu đồ. |

Ở chế độ tự động, hồ sơ đã được SVD học và chưa thay đổi sẽ dùng SVD. Khi người dùng thêm hoặc sửa điểm, Item-KNN xử lý hồ sơ mới đến lần huấn luyện kế tiếp. Người chưa chấm hoặc hệ thống chưa phát hành mô hình dùng độ phổ biến. Không có ngưỡng cố định 5 phim.

Web học từ MovieLens cùng điểm của tài khoản demo. Chương 5 đo riêng trên dữ liệu MovieLens đã chia theo thời gian. [Mô tả luồng gợi ý](backend/app/services/recommender.py) · [Hướng dẫn trình diễn](docs/defense/DEMO_AND_DEFENSE_QA.md)

## Tái lập Chương 5

Dùng môi trường ảo đã kích hoạt. [Notebook 01](notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb) kiểm tra dữ liệu gốc và phần giao của các tập. [Notebook 02](notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb) tự tạo dữ liệu, xây dựng mô hình cơ sở, huấn luyện đủ bốn phương pháp, thử 18 cấu hình và lưu các mô hình. Lệnh kiểm tra mở hai kernel mới.

```sh
python -m pip install -r requirements-notebooks.txt
python scripts/check_notebooks.py
python scripts/verify_experiments.py
```

Thêm `--save` vào lệnh chạy notebook khi cần cập nhật kết quả hiển thị trong hai tệp. Để chạy trực tiếp từ các tập đã chia, dùng `python ml/train_evaluate.py`. Lệnh `python ml/train_evaluate.py --quick` chỉ dùng để chạy thử 4 cấu hình. **Dùng lần chạy đầy đủ khi so sánh với báo cáo.**

Mỗi lần chạy lưu CSV, thông tin cấu hình, biểu đồ và thư mục `models/` trong `artifacts/experiments/<mã_lần_chạy>/`. Mỗi tệp `.pkl` tạo mới gắn với lần chạy riêng. Bản tham chiếu đi kèm repo gồm [kết quả ngày 28/11/2026](artifacts/experiments/20261109-224136/run_info.json) và [bốn mô hình](artifacts/models/model_manifest.json). Tên thư mục cũ được giữ để bảo toàn liên kết tới lần chạy có mã `20261128-225013`.

### Dữ liệu và chỉ số

[MovieLens Latest Small](data/raw/ml-latest-small/README.txt) do GroupLens cung cấp gồm 610 người dùng, 9.742 phim và 100.836 lượt đánh giá. Chia theo thời gian từng người dùng được 70.580 lượt huấn luyện, 15.145 lượt xác thực, 15.111 lượt kiểm tra. Có 1.236 lượt kiểm tra liên quan đến phim chưa xuất hiện ở hai tập đầu. RMSE và MAE dùng 13.875 lượt hợp lệ. Xếp hạng dùng 582 người dùng có ít nhất một phim từ 4 sao.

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

[Kết quả tập kiểm tra](artifacts/experiments/20261109-224136/test_results.csv) · [Kiểm định chéo](artifacts/experiments/20261109-224136/cv_results.csv) · [Trước và sau tối ưu](artifacts/experiments/20261109-224136/before_after_optimization.csv)

![Sai số dự đoán trên tập kiểm tra](artifacts/experiments/20261109-224136/figures/rating_metrics.png)

## Kiểm thử và tài liệu

```sh
python -m pytest backend/tests -q
npm --prefix frontend run build
python -m pip install -r requirements-docs.txt
python scripts/reports/generate_qd309_reports.py
python scripts/reports/generate_weekly_report_tuan1.py
python scripts/reports/generate_weekly_report_tuan2.py
python scripts/reports/generate_weekly_reports_g23_to_g33.py
python scripts/reports/generate_slides_pdf.py
```

Bảng 5.5 ghi nhận 18 bài gốc. Bộ hiện tại có 22 bài, gồm 4 bài bổ sung về cấu hình, tham số và dữ liệu trên trang quản trị. Chạy `generate_qd309_reports.py` để đối chiếu phần chữ hai chương, các bảng 5.1–5.3 và mục lục trước khi xuất hai bản Word đã duyệt vào `exports/`. Bản nguồn nằm trong `docs/`. Các lệnh tạo báo cáo tuần ghi trực tiếp vào `docs/weekly/`. Lệnh tạo slide cập nhật PDF trong `docs/`.

Hệ thống có **15 bảng**, gồm bảng nối `movie_genres`. [Lược đồ SQL](backend/database/schema_movierec.sql) · [DBML](backend/database/movierec_schema.dbml) · [Phân tích và thiết kế](docs/design/SYSTEM_DESIGN_UML_AND_DB.md) · [Phân công dữ liệu](backend/ENTITY_OWNERSHIP.md) · [Kiểm thử tự động](.github/workflows/ci.yml)
