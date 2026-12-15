-- Chỉ đọc. Chạy bằng psql -X -qAt khi đã dừng các tác vụ ghi.
\set ON_ERROR_STOP on
BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;
SET LOCAL TIME ZONE 'UTC';
SET LOCAL datestyle = 'ISO, YMD';

-- Băm từng dòng rồi sắp xếp để việc đổi thứ tự lưu trữ không làm sai kết quả.
SELECT format($stmt$
    SELECT 'table', %L, count(*),
           md5(coalesce(string_agg(digest, '' ORDER BY digest COLLATE "C"), ''))
    FROM (SELECT md5(row_to_json(r)::text) AS digest FROM public.%I r) AS rows_to_check
$stmt$, tablename, tablename)
FROM pg_tables WHERE schemaname = 'public'
ORDER BY tablename COLLATE "C"
\gexec

-- Kiểm tra cả giá trị và trạng thái của các bộ đếm, không gọi nextval().
SELECT format('SELECT ''sequence'', %L, last_value, is_called FROM public.%I',
              sequencename, sequencename)
FROM pg_sequences WHERE schemaname = 'public'
ORDER BY sequencename COLLATE "C"
\gexec
COMMIT;
