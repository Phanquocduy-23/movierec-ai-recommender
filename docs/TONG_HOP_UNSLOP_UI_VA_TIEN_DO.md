# Tổng Hợp Tinh Chỉnh Giao Diện (`unslop`) & Tiến Độ Đồ Án Cơ Sở 2

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` — **Lớp:** `DH23TIN05`
- **Giảng viên hướng dẫn:** ThS. Võ Văn Phúc
- **Đề tài:** *Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng*
- **GitHub Repository:** https://github.com/Phanquocduy-23/movierec-ai-recommender

---

## 1. Kiểm Toán Giao Diện (`Slop Audit`)

Trước khi áp dụng skill **`unslop`**, giao diện `MovieRec` mang nhiều dấu hiệu đặc trưng của UI do AI tạo tự động (*vibecoded / AI-generated tells*):

| Nhóm lỗi | Hiện trạng trước khi sửa (`Before`) | Giải pháp khắc phục (`After`) |
| :--- | :--- | :--- |
| **Bảng màu & Ánh sáng** | Nền xanh-đen lạnh (`#0b0f17`), nút và khung chat phủ dải gradient tím–chàm (`#6366f1 → #8b5cf6`) kèm bóng phát sáng tím (`box-shadow: 0 12px 32px rgba(99,102,241,0.45)`). | Chuyển sang thang màu **Phòng chiếu & Lưu trữ phim (*Warm Graphite*)**: `#0f0f0e` → `#141413` → `#1a1918` → `#232220`, viền mảnh `8%` (`rgba(255, 248, 235, 0.08)`). |
| **Nút hành động (CTA) & Màu nhấn** | Nút chính dùng gradient tím, nhiều màu nhấn cạnh tranh (tím, xanh ngọc, hồng, lục, vàng) trên cùng một màn hình. | Nút chính dùng nền **trắng ngà (`#efe9de`)** chữ tối (`#141413`) tương phản cao; giữ duy nhất **1 màu nhấn vàng hổ phách máy chiếu (`--accent: #e5a00d`)**. |
| **Biểu tượng (Icons)** | Lạm dụng hơn 45 emoji (`🎬`, `🔍`, `🤖`, `✨`, `🔥`, `🏆`, `🎭`, `🧬`, `📌`, `🎉`, `🛡️`) trên thanh điều hướng, nút bấm, tiêu đề và ô nhập liệu. | Xóa toàn bộ emoji trang trí; thay bằng component `<Icon />` vector SVG nét mảnh `16×16px` (`strokeWidth="1.5"`, `currentColor`). |
| **Nhãn & Huy hiệu (Badges)** | Nhãn thuật toán, nút lọc, huy hiệu cấp độ đều bo tròn kiểu viên thuốc (`border-radius: 999px`), chữ in hoa giãn rộng và hiệu ứng `pulse` nhấp nháy. | Thay bằng thẻ định danh lưu trữ monospace **`<ArchivalTag />`** (`SVD · 4.42`, `KNN · 4.18`, `WR · 3.95`) với góc bo `4px` phẳng, chuẩn xác. |
| **Hệ thống chữ & Con số** | Pha trộn 5 mức độ đậm (`400–800`), các bảng chỉ số thực nghiệm (`RMSE`, `MAE`, `Precision@10`) chưa thẳng cột số học. | Giới hạn 3 mức độ đậm (`400`, `500`, `600`); kết hợp **Instrument Sans** và **JetBrains Mono** (`font-variant-numeric: tabular-nums`) cho mọi số liệu. |
| **Biểu đồ dữ liệu** | Biểu đồ `BarChart` tô nhiều màu sặc sỡ khác nhau (`#f59e0b`, `#10b981`, `#8b5cf6`) gây nhiễu thị giác. | Quy hoạch về 1 quy tắc duy nhất: chỉ tô màu hổ phách (`var(--accent)`) cho **cột cao nhất (*peak bar*)**, các cột còn lại dùng màu trung tính (`var(--border-strong)`). |

---

## 2. Định Hướng Thiết Kế 5 Dòng (`5-Line Direction`)

1. **Product:** Nền tảng khám phá, lưu trữ và gợi ý điện ảnh cá nhân hóa ứng dụng Lọc cộng tác (`SVD`, `Item-based KNN`, `Weighted Rating`) trên bộ dữ liệu chuẩn MovieLens.
2. **Character:** Điềm tĩnh, biên tập điện ảnh (*Editorial Cinema*) và chuẩn xác học thuật — lấy cảm hứng từ **Criterion Channel**, **MUBI** và **Letterboxd**.
3. **World:** Phòng chiếu phim và kho lưu trữ tư liệu (*Screening Room & Film Archive*) — giấy nhám than chì ấm (`#141413`), ánh đèn máy chiếu hổ phách (`#e5a00d`) và giấy lưu trữ ngà ấm (`#f7f4ee`) ở chế độ sáng.
4. **Moments:** Poster phim tỉ lệ `2:3` với viền mảnh `1px` sắc nét; bảng điều khiển chỉ số thực nghiệm (`RMSE`, `MAE`, `Precision@10`, `Recall@10`, `Coverage`) trình bày như phiếu kiểm định kỹ thuật.
5. **Signature:** Thẻ định danh lưu trữ monospace **`ArchivalTag`** (`SVD · 4.42`, `KNN · 4.18`, `WR · 3.95`) gắn trực tiếp mã thuật toán và điểm dự đoán $\hat{r}_{u,i}$.

---

## 3. Chi Tiết 9 Lượt Tinh Chỉnh (`9 Ordered Passes`)

### Lượt 1 — Spacing (`4px Grid` & `Nested Radius`)
- Toàn bộ khoảng cách (`padding`, `margin`, `gap`) trong `frontend/src/styles.css` được chuẩn hóa theo lưới `4px` (`4, 8, 12, 16, 24, 32, 48, 64px`).
- Thiết lập hệ thống bán kính lồng nhau (*nested radius*):
  - Khung lớn / Modal (`--radius-xl`): `16px`
  - Thẻ Card / Panel (`--radius-lg`): `12px`
  - Ô nhập liệu / Nút bấm / Poster (`--radius-md`): `8px`
  - Nhãn `ArchivalTag` / Phím tắt `<kbd>` (`--radius-sm`): `4px`

### Lượt 2 — Color (`Warm Graphite` & `Warm Paper`)
- **Dark Mode (Mặc định):**
  - `--bg-deep: #0f0f0e` | `--bg: #141413` | `--card: #1a1918` | `--card-raised: #232220`
  - 3 cấp độ chữ nghiêm ngặt: `--text: #efe9de` (chính), `--text-secondary: #aaa398` (phụ), `--muted: #8a847a` (ghi chú/metadata).
- **Light Mode (`[data-theme="light"]`):**
  - `--bg-deep: #efeae1` | `--bg: #f7f4ee` | `--card: #fdfbf7` | `--card-raised: #f2ede4`
  - `--text: #181715` | `--text-secondary: #57534e` | `--muted: #78716c`

### Lượt 3 — Icons (`16px SVG Line Icons`)
- Bổ sung component `<Icon name="..." size={16} />` trong `frontend/src/components/ui.jsx` hỗ trợ các icon vector nét mảnh `1.5px`: `film`, `search`, `sun`, `moon`, `sparkle`, `chat`, `close`, `send`, `play`, `plus`, `check`, `sliders`, `chart`, `award`, `shield`, `download`, `upload`, `arrow-right`, `eye`.

### Lượt 4 — Copy (Ngôn ngữ biên tập & học thuật)
- Gỡ bỏ hoàn toàn các từ ngữ cường điệu (`HOT`, dấu chấm than `!`, emoji mở đầu tiêu đề) trên tất cả 13 file giao diện.
- Giữ văn phong học thuật, rõ ràng, phù hợp khi thuyết trình và bảo vệ Đồ án Cơ sở 2 trước hội đồng.

### Lượt 5 — Typography (`Instrument Sans` + `JetBrains Mono`)
- Tải font `Instrument Sans` (chữ giao diện) và `JetBrains Mono` (mã thuật toán, điểm số, thống kê) trong `frontend/src/styles.css`.
- Áp dụng `font-variant-numeric: tabular-nums` cho toàn bộ số điểm sao, điểm dự đoán $\hat{r}_{u,i}$, thứ hạng `#1..#30` và bảng thực nghiệm.

### Lượt 6 — Layout (Phân cấp thị giác)
- Khu vực **Hero** trên `Home.jsx` giảm từ 3 nút xuống đúng **2 nút CTA** (1 nút chính trắng ngà + 1 nút phụ viền mảnh).
- Thanh **Navbar** trên `App.jsx` chuyển nút `Đăng nhập` thành liên kết văn bản tĩnh (*quiet text link*), chỉ giữ 1 nút đặc cho `Đăng ký`.

### Lượt 7 — Details (`ArchivalTag` & `Ctrl K` Keycap)
- Bổ sung component `<ArchivalTag code="SVD" score={4.42} />` hiển thị nhãn kỹ thuật vuông vắn ở góc thẻ phim và trang chi tiết phim.
- Tích hợp phím tắt `<kbd className="nav-search-kbd">Ctrl K</kbd>` nằm gọn bên phải ô tìm kiếm nhanh trên thanh điều hướng.

### Lượt 8 — Visuals (Poster dự phòng trung tính)
- Thay thế mảng 8 màu radial-gradient sặc sỡ của `<Poster />` fallback bằng bề mặt giấy lưu trữ than chì ấm với chữ cái viết tắt và năm phát hành in bằng font monospace.

### Lượt 9 — Motion (Chuyển động tiết chế)
- Loại bỏ hiệu ứng phóng to thẻ phim quá mức và bóng đổ loang màu; đồng bộ mọi hiệu ứng chuyển trạng thái (`transition`) về một đường cong duy nhất `--ease-out: cubic-bezier(0.22, 1, 0.36, 1)` (`150ms–180ms`).

---

## 4. Danh Sách 13 File Frontend Đã Cập Nhật

1. `frontend/src/styles.css` — Hệ thống Design Tokens, bảng màu Warm Graphite / Warm Paper, lưới `4px`, typography và quy tắc component.
2. `frontend/src/components/ui.jsx` — Component `<Icon />`, `<ArchivalTag />`, `<Poster />` trung tính, `<MovieCard />`, `<BarChart />` 1 màu nhấn tại đỉnh.
3. `frontend/src/App.jsx` — Thanh điều hướng `Navbar`, ô tìm kiếm `QuickSearch` kèm `<kbd>Ctrl K</kbd>`, trợ lý ảo `FloatingMovieAssistant`.
4. `frontend/src/pages/Home.jsx` — Khu vực Hero 2 nút CTA, danh sách thịnh hành, luồng hoạt động cộng đồng.
5. `frontend/src/pages/Recommendations.jsx` — Trang gợi ý cá nhân hóa 3 nhánh (`SVD`, `Item-KNN`, `Weighted Rating`) sử dụng `<ArchivalTag />`.
6. `frontend/src/pages/MovieDetail.jsx` — Trang chi tiết phim, phòng chiếu Cinema Watch Room 3 server, hộp giải thích AI và so sánh đối đầu 2 bộ phim.
7. `frontend/src/pages/Movies.jsx` — Bộ lọc khám phá kho phim 9.742 phim MovieLens.
8. `frontend/src/pages/Leaderboard.jsx` — Bảng xếp hạng Top 30 phim chuẩn IMDB Weighted Rating và Top 15 thành viên tích cực.
9. `frontend/src/pages/Profile.jsx` — Hồ sơ cá nhân, chỉ số Taste DNA, biểu đồ phân bố điểm và sao lưu JSON.
10. `frontend/src/pages/MyRatings.jsx` — Lịch sử chấm điểm và nhận xét cá nhân.
11. `frontend/src/pages/Watchlist.jsx` — Danh sách phim muốn xem và ghi chú cá nhân.
12. `frontend/src/pages/AuthPages.jsx` — Trang Đăng nhập, Đăng ký và hộp chuyển nhanh 4 tài khoản Demo bảo vệ.
13. `frontend/src/pages/admin/Dashboard.jsx` — Bảng điều khiển quản trị, thống kê mô hình AI, nhật ký gợi ý thời gian thực và kiểm duyệt bình luận.

---

## 5. Tổng Hợp Các Sản Phẩm Đồ Án Trong Kho Mã Nguồn

| Hạng mục | Đường dẫn trong Repository | Mô tả |
| :--- | :--- | :--- |
| **Dữ liệu gốc (Raw Data)** | `data/raw/ml-latest-small/*.csv` | Bộ dữ liệu MovieLens (`9.742` phim, `100.836` đánh giá, `610` người dùng). |
| **Dữ liệu đã xử lý (Processed)** | `data/processed/train.csv`, `val.csv`, `test.csv`, `cleaning_report.json` | Dữ liệu sạch chia theo thời gian từng người dùng (`70% Train / 15% Val / 15% Test`). |
| **Pipeline Học máy (ML)** | `ml/download_data.py`, `ml/prepare_data.py`, `ml/train_evaluate.py` | Huấn luyện & đánh giá `Weighted Rating`, `Item-based KNN`, `SVD` (`RMSE = 0.8806`). |
| **Jupyter Notebooks** | `notebooks/01_EDA_and_Preprocessing_MovieLens.ipynb`<br>`notebooks/02_Model_Training_and_Evaluation_CF_KNN_SVD.ipynb` | 2 Notebook phục vụ thuyết trình EDA, làm sạch dữ liệu và thực nghiệm mô hình. |
| **Backend API** | `backend/app/` (`main.py`, `recommender.py`, `models.py`, ...) | Hệ thống RESTful API FastAPI + SQLite + kiểm thử tự động `18/18 pytest passed`. |
| **Frontend Web App** | `frontend/src/` | Ứng dụng React + Vite đã tinh chỉnh theo chuẩn **`unslop`**. |
| **Báo cáo Tuần 1 & Tuần 2** | `docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan1.docx`<br>`docs/DH23TIN05_DACS2_235019_PhanQuocDuy_BaoCaoTuan2.docx` | File Word báo cáo tiến độ hằng tuần gửi GVHD. |
| **Báo cáo Tổng kết 6 Chương** | `docs/Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.docx` | Báo cáo học thuật 6 chương kèm 11 sơ đồ UML/ERD và biểu đồ thực nghiệm. |
| **Slide Bảo vệ PDF** | `docs/Slide_Thuyet_Trinh_Do_An_CS2_Phan_Quoc_Duy_235019.pdf` | Bộ slide thuyết trình 12 trang phục vụ bảo vệ đồ án. |
