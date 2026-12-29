# MovieRec Full-Stack AI Platform — Master Orchestrator (`AGENTS.md`)

Tài liệu này là **tổng chỉ huy quy tắc kiến trúc và giao diện (Master Orchestrator)** cho dự án **MovieRec** (*Xây dựng website gợi ý phim cá nhân hóa ứng dụng trí tuệ nhân tạo sử dụng lọc cộng tác dựa trên đánh giá người dùng* — Sinh viên: **Phan Quốc Duy**, MSSV: `235019`, Lớp: `DH23TIN05`, GVHD: **ThS. Võ Văn Phúc**).

---

## 1. Cấu trúc Dự án Monorepo

```text
movie-recommender/
├── 00_Tra_cuu_MovieRec.html # Tìm tệp trên máy theo tên, nhóm công việc hoặc định dạng
├── run_web.bat               # Mở web trên Windows sau khi cài đặt
├── .agents/
│   └── rules/
│       ├── backend.md        # Quy chuẩn kiến trúc FastAPI, SQLAlchemy 2.0 & RecSys AI
│       └── frontend.md       # Quy chuẩn giao diện unslop (Warm Graphite & Projector Amber)
├── backend/                  # FastAPI, SQLAlchemy 2.0, 15 bảng chuẩn hóa 3NF, Kiểm thử Pytest
│   ├── database/             # movierec_schema.dbml (dbdiagram.io) & schema_movierec.sql
│   ├── AUTHENTICATION_SETUP.md
│   └── ENTITY_OWNERSHIP.md
├── frontend/                 # React 18, Vite, Custom CSS Tokens (Warm Graphite / Warm Paper)
├── recsys/                   # Thư viện lõi AI: Popularity, User-KNN, Item-KNN, Biased SVD
├── ml/                       # Pipeline dữ liệu, trích xuất đặc trưng, GridSearch & 3-Fold CV
├── notebooks/                # Notebook thực nghiệm và requirements.txt
├── artifacts/                # Kết quả Baseline, GridSearch CV, Biểu đồ & File Model (.pkl)
├── data/                     # MovieLens gốc, dữ liệu xử lý và hình minh họa
├── scripts/                  # Cài đặt, kiểm tra notebook và thực nghiệm
│   └── reports/              # Công cụ báo cáo, sơ đồ, slide và requirements.txt
└── docs/                     # Báo cáo 6 chương (Word, PDF) và slide PDF
    ├── progress/             # PROGRESS.md và bản Chương 1–2 đã gửi
    ├── weekly/               # Báo cáo tuần 1–6
    ├── design/               # Đặc tả, UML và thiết kế CSDL
    └── defense/              # Demo, ghi chú thuyết trình và đóng gói
```

---

## 2. Quy tắc Định tuyến Quy chuẩn (`Routing Rules`)

Mọi thay đổi mã nguồn trong dự án phải tuân thủ nghiêm ngặt 2 tệp quy chuẩn nền tảng:
1. **[.agents/rules/backend.md](.agents/rules/backend.md):** Áp dụng cho toàn bộ tầng API (`backend/app/routers/`), dịch vụ nghiệp vụ (`backend/app/services/`), mô hình dữ liệu (`backend/app/models.py`) và thư viện lõi gợi ý (`recsys/`).
2. **[.agents/rules/frontend.md](.agents/rules/frontend.md):** Áp dụng cho toàn bộ giao diện người dùng (`frontend/src/`), tuân thủ tuyệt đối định hướng **Screening Room & Film Archive (`unslop`)**: nền than chì ấm (`#141413`), nút chính trắng ngà (`#efe9de`), 1 màu nhấn vàng hổ phách máy chiếu (`#e5a00d`), icon vector SVG nét mảnh `16px`, thẻ lưu trữ monospace `ArchivalTag` và hệ thống chuyển động mượt `motion.css`.

---

## 3. Quy trình 4 Bước Phát triển & Kiểm định Chất lượng (`Quality Gate`)

```text
[1. Schema & Plan] ──> [2. Backend & RecSys] ──> [3. Frontend Unslop UI] ──> [4. Pytest & Vite Build]
```

1. **Bước 1 — Thiết kế Dữ liệu & Giao thức:** Kiểm tra quyền sở hữu bảng trong `backend/ENTITY_OWNERSHIP.md` và giữ nguyên sự tách biệt namespace `"ml:<id>"` (MovieLens) với `"web:<id>"` (tài khoản Web).
2. **Bước 2 — Triển khai Backend & AI:** Đảm bảo không khóa luồng phục vụ chính khi huấn luyện mô hình (`BackgroundTasks`), kiểm tra tính hợp lệ (`validate_bundle`) trước khi kích hoạt mô hình mới.
3. **Bước 3 — Triển khai Frontend:** Không dùng gradient tím/neon, không dùng emoji trang trí làm icon UI, mọi số liệu thống kê và điểm dự đoán $\hat{r}_{u,i}$ bắt buộc dùng font `JetBrains Mono` (`tabular-nums`).
4. **Bước 4 — Kiểm định Tự động:**
   - Backend: `pytest -v`.
   - Frontend: `npm run build` (`vite build` `0 errors`).
