-- MovieRec • PostgreSQL 17 • Phan Quốc Duy, MSSV 235019
-- Trong pgAdmin, chọn CSDL MovieRec rồi mở Query Tool.
-- Bôi đen từng câu từ SELECT hoặc WITH đến dấu chấm phẩy rồi nhấn F5.
-- Sáu truy vấn chỉ đọc. Dùng các bảng nghiệp vụ trong lược đồ public.

-- 1. Đối chiếu mục 4.3.6 và Phụ lục B. Phân biệt ràng buộc UNIQUE với
--    chỉ mục duy nhất tạo riêng. Bỏ qua bảng nội bộ alembic_version.
WITH bang AS (
    SELECT c.oid
    FROM pg_catalog.pg_class AS c
    JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
    WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
      AND c.relname IN (
        'roles', 'users', 'genres', 'movies', 'movie_genres', 'movie_links',
        'ratings', 'watchlist_items', 'dataset_versions', 'dataset_ratings',
        'import_jobs', 'model_versions', 'training_runs', 'evaluation_results',
        'recommendation_events'
      )
)
SELECT (SELECT COUNT(*) FROM bang) AS so_bang,
       COUNT(*) FILTER (WHERE k.contype = 'p') AS khoa_chinh,
       COUNT(*) FILTER (WHERE k.contype = 'f') AS khoa_ngoai,
       COUNT(*) FILTER (WHERE k.contype = 'u') AS rang_buoc_unique,
       COUNT(*) FILTER (WHERE k.contype = 'c') AS rang_buoc_check,
       (SELECT COUNT(*) FROM pg_catalog.pg_index AS i
        JOIN bang AS b ON i.indrelid = b.oid) AS tong_chi_muc
FROM pg_catalog.pg_constraint AS k
JOIN bang AS b ON b.oid = k.conrelid;

-- 2. Kiểm tra ba cột có thể bị lập chỉ mục hai lần.
--    Cột rang_buoc trống nếu chỉ mục được tạo độc lập.
SELECT t.relname AS bang, a.attname AS cot, x.relname AS chi_muc,
       i.indisunique AS duy_nhat, k.conname AS rang_buoc
FROM pg_catalog.pg_index AS i
JOIN pg_catalog.pg_class AS t ON t.oid = i.indrelid
JOIN pg_catalog.pg_class AS x ON x.oid = i.indexrelid
JOIN pg_catalog.pg_attribute AS a
  ON a.attrelid = t.oid AND a.attnum = i.indkey[0]
LEFT JOIN pg_catalog.pg_constraint AS k
  ON k.conindid = i.indexrelid AND k.contype IN ('u', 'p')
WHERE t.relnamespace = 'public'::regnamespace
  AND i.indnatts = 1
  AND (t.relname, a.attname) IN (
      ('users', 'email'), ('users', 'username'), ('movies', 'movielens_id')
  )
ORDER BY bang, cot, chi_muc;

-- 3. UC04 / TC07. Chạy trước và sau khi demo_new chấm Inception (2010).
--    Khi sửa từ 4,0 xuống 2,5 rồi lên 5,0, số dòng vẫn là 1.
--    Trước khi chấm hoặc sau khi xóa điểm, số dòng là 0.
SELECT u.username, m.title, m.year, COUNT(r.id) AS so_dong,
       MAX(r.score) AS diem_hien_tai
FROM public.users AS u
CROSS JOIN public.movies AS m
LEFT JOIN public.ratings AS r ON r.user_id = u.id AND r.movie_id = m.id
WHERE u.username = 'demo_new' AND m.title = 'Inception' AND m.year = 2010
GROUP BY u.id, u.username, m.id, m.title, m.year;

-- 4. Kiểm tra số lượt và tổng điểm trên từng phim. Tính cả hai nguồn,
--    giữ mọi lượt bằng UNION ALL. Không ghép mã người dùng MovieLens
--    với mã tài khoản web. Kết quả 0 dòng nghĩa là hai tổng đều khớp.
WITH diem AS (
    SELECT movie_id, score FROM public.dataset_ratings
    UNION ALL
    SELECT movie_id, score FROM public.ratings
), tong AS (
    SELECT movie_id, COUNT(*) AS so_luot, SUM(score) AS tong_diem
    FROM diem GROUP BY movie_id
)
SELECT m.id, m.title, m.rating_count AS luot_da_luu,
       COALESCE(t.so_luot, 0) AS luot_tinh_lai,
       m.rating_sum AS tong_da_luu, COALESCE(t.tong_diem, 0) AS tong_tinh_lai
FROM public.movies AS m
LEFT JOIN tong AS t ON t.movie_id = m.id
WHERE m.rating_count IS DISTINCT FROM COALESCE(t.so_luot, 0)
   OR m.rating_sum IS DISTINCT FROM COALESCE(t.tong_diem, 0)
ORDER BY m.id;

-- 5. UC06. Sau khi mở Gợi ý AI, xem yêu cầu nào đã dùng phương án dự phòng.
--    Tỷ lệ này mô tả cách phục vụ yêu cầu, không đo độ chính xác của mô hình.
--    Dòng cuối (hai cột phương pháp trống) là tỷ lệ chung trên mọi lượt.
--    Chưa có dữ liệu thì tỷ lệ chung là NULL.
SELECT requested_method, served_method, COUNT(*) AS so_yeu_cau,
       COUNT(*) FILTER (WHERE fallback) AS luot_du_phong,
       ROUND(100.0 * COUNT(*) FILTER (WHERE fallback) / NULLIF(COUNT(*), 0), 2) AS ty_le_du_phong_pct
FROM public.recommendation_events
GROUP BY GROUPING SETS ((requested_method, served_method), ())
ORDER BY requested_method NULLS LAST, served_method;

-- 6. Đối chiếu Top 3 trên trang quản trị. Lấy tối đa 3 phim đang hiển thị
--    mỗi thể loại, có ít nhất 50 lượt chấm. Nếu bằng điểm, ưu tiên phim
--    có nhiều lượt hơn rồi tới mã phim nhỏ hơn. Xếp hạng theo điểm trung bình
--    của cả hai nguồn, tách biệt với gợi ý cá nhân hóa và Popularity WR.
WITH diem AS (
    SELECT movie_id, score FROM public.dataset_ratings
    UNION ALL
    SELECT movie_id, score FROM public.ratings
), thong_ke AS (
    SELECT movie_id, COUNT(*) AS so_luot, AVG(score) AS diem_tb
    FROM diem
    GROUP BY movie_id
    HAVING COUNT(*) >= 50
), xep_hang AS (
    SELECT g.name AS the_loai, m.title, m.year, t.so_luot, t.diem_tb,
           ROW_NUMBER() OVER (
               PARTITION BY g.id
               ORDER BY t.diem_tb DESC, t.so_luot DESC, m.id
           ) AS hang
    FROM thong_ke AS t
    JOIN public.movies AS m ON m.id = t.movie_id
    JOIN public.movie_genres AS mg ON mg.movie_id = m.id
    JOIN public.genres AS g ON g.id = mg.genre_id
    WHERE m.is_active
)
SELECT the_loai, hang, title, year, so_luot, ROUND(diem_tb::numeric, 3) AS diem_tb
FROM xep_hang
WHERE hang <= 3
ORDER BY the_loai, hang;
