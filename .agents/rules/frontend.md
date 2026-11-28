# MovieRec Frontend — Unslop UI & Motion Consistency Rules

Tài liệu này là nguồn quy ước giao diện chính thức cho Frontend của **MovieRec** (`frontend/src/`), được thiết kế theo định hướng **Screening Room & Film Archive** của quy trình **`unslop`**.

---

## 1. Định hướng Thẩm mỹ (`5-Line Direction`)

- **Product:** Nền tảng khám phá, lưu trữ và gợi ý điện ảnh cá nhân hóa ứng dụng Lọc cộng tác (`Biased SVD`, `Item-based KNN`, `User-based KNN`, `Popularity WR`).
- **Character:** Điềm tĩnh, biên tập điện ảnh (*Editorial Cinema*) và chuẩn xác học thuật — lấy cảm hứng từ **Criterion Channel**, **MUBI** và **Letterboxd**.
- **World:** Phòng chiếu phim và kho lưu trữ tư liệu (*Screening Room & Film Archive*) — nền than chì ấm (`#141413`), ánh đèn máy chiếu hổ phách (`#e5a00d`) và giấy lưu trữ ngà ấm (`#f7f4ee`) ở chế độ sáng.
- **Moments:** Poster phim tỉ lệ `2:3` viền mảnh `1px`; bảng điều khiển chỉ số thực nghiệm (`RMSE`, `MAE`, `Precision@10`, `3-Fold CV`) trình bày như phiếu kiểm định kỹ thuật.
- **Signature:** Thẻ định danh lưu trữ monospace **`<ArchivalTag />`** (`SVD · 4.42`, `KNN · 4.18`, `WR · 3.95`).

---

## 2. Hệ thống Design Tokens (`src/styles.css`)

| Vai trò | Dark Mode (`Warm Graphite`) | Light Mode (`Warm Paper`) | Cách dùng |
| :--- | :---: | :---: | :--- |
| **Background Deep (`--bg-deep`)** | `#0f0f0e` | `#efeae1` | Nền chân trang, vùng chiếu rạp |
| **Page Background (`--bg`)** | `#141413` | `#f7f4ee` | Nền chính toàn trang và thanh điều hướng |
| **Card Surface (`--bg-card`)** | `#1a1918` | `#fdfbf7` | Nền thẻ phim, bảng thống kê, hộp hội thoại |
| **Raised Surface (`--bg-raised`)** | `#232220` | `#f2ede4` | Trạng thái hover, thẻ `ArchivalTag`, nút phụ |
| **Primary CTA (`--primary`)** | `#efe9de` (chữ `#141413`) | `#181715` (chữ `#fdfbf7`) | Nút hành động chính tương phản cao |
| **Projector Amber (`--accent`)** | `#e5a00d` | `#b45309` | Màu nhấn duy nhất cho điểm sao, cột đỉnh biểu đồ và viền active |
| **Primary Text (`--text`)** | `#efe9de` | `#181715` | Tiêu đề, nội dung chính |
| **Secondary Text (`--text-secondary`)** | `#aaa398` | `#57534e` | Mô tả phụ, nhãn điều hướng |
| **Muted Text (`--muted`)** | `#8a847a` | `#78716c` | Metadata, dấu thời gian |

---

## 3. Quy tắc Component, Biểu tượng & Chuyển động

1. **Cấm tuyệt đối các dấu hiệu AI Slop:**
   - Không dùng dải màu tím–chàm (`#6366f1`, `#8b5cf6`), không dùng bóng phát sáng màu neon, không dùng viên thuốc `border-radius: 999px` tràn lan.
   - Không dùng emoji làm biểu tượng giao diện; mọi biểu tượng phải thông qua component `<Icon name="..." size={16} />` (`strokeWidth="1.5"`, `currentColor`).
2. **Typography & Con số học thuật:**
   - Chữ giao diện dùng `Instrument Sans` (chỉ dùng 3 mức độ đậm `400`, `500`, `600`).
   - Mọi số liệu (`RMSE`, `MAE`, điểm sao, thứ hạng `#1..#30`, năm phát hành, mã phiên bản) dùng `JetBrains Mono` với `font-variant-numeric: tabular-nums`.
3. **Biểu đồ 1 màu nhấn (`BarChart`):**
   - Chỉ tô màu `--accent` cho cột đạt giá trị cao nhất (*peak bar*), các cột còn lại dùng màu trung tính `--border-strong`.
4. **Hệ thống chuyển động & Điều hướng đa thiết bị:**
   - Hiệu ứng chuyển trang `.app-route-stage`, chuông thông báo AI `NotificationDropdown` trên thanh điều hướng và thanh `MobileBottomNav` trên màn hình di động (`≤ 900px`), bắt buộc hỗ trợ `@media (prefers-reduced-motion: reduce)`.
