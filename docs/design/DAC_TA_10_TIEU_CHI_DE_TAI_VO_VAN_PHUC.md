# ĐẶC TẢ 10 TIÊU CHÍ ĐỀ TÀI ĐỒ ÁN CƠ SỞ 2 (THEO MẪU THẦY VÕ VĂN PHÚC)

- **Sinh viên thực hiện:** Phan Quốc Duy — **MSSV:** `235019` — **Ngày sinh:** `23/02/2005` — **Lớp:** `DH23TIN05`
- **Giảng viên hướng dẫn:** Thầy Võ Văn Phúc
- **Đơn vị:** Khoa Công nghệ Thông tin — Trường Đại học Nam Cần Thơ

---

## 1. Tên đề tài
**XÂY DỰNG WEBSITE GỢI Ý PHIM CÁ NHÂN HÓA ỨNG DỤNG TRÍ TUỆ NHÂN TẠO SỬ DỤNG LỌC CỘNG TÁC DỰA TRÊN ĐÁNH GIÁ NGƯỜI DÙNG**  
*(Building an AI-Powered Personalized Movie Recommendation Website Using Collaborative Filtering Based on User Ratings)*

---

## 2. Mục tiêu đề tài

- Giúp người dùng tìm phim, chấm điểm và khám phá phim chưa chấm dựa trên lịch sử đánh giá.
- Dùng phương pháp xếp hạng theo độ phổ biến làm mốc so sánh với các mô hình lọc cộng tác. Đánh giá riêng khả năng dự đoán điểm và khả năng xếp hạng danh sách 10 phim.
- Cho phép tài khoản chưa có đánh giá xem phim phổ biến. Khi đã có điểm và có mô hình hoạt động, hệ thống có thể dùng Item-KNN để cập nhật gợi ý trước lần huấn luyện lại tiếp theo.
- Lưu dữ liệu, tham số, mô hình và kết quả để có thể chạy lại thí nghiệm và đối chiếu với Chương 5.

## 3. Yêu cầu chi tiết của đề tài

1. **Phân tích nhu cầu.** Mô tả các thao tác của khách, thành viên và quản trị viên. So sánh nguồn dữ liệu và giải thích lý do chọn MovieLens.
2. **Kiến trúc.** React hiển thị giao diện, FastAPI tiếp nhận yêu cầu và gọi thư viện gợi ý trong cùng ứng dụng, PostgreSQL lưu dữ liệu. Các mô hình gợi ý được nạp trực tiếp trong tiến trình backend.
3. **Cơ sở dữ liệu.** Trình bày khóa chính, khóa ngoại và quá trình chuẩn hóa đến 3NF cho 15 bảng nghiệp vụ trên PostgreSQL 17.11, bao gồm bảng liên kết `movie_genres`. Dữ liệu gốc và điểm thành viên được lưu ở hai bảng riêng. Khi ghép dữ liệu để huấn luyện, hệ thống dùng hai tiền tố `ml:` và `web:` để tránh trùng mã người dùng.
4. **Tài khoản.** Đăng ký, đăng nhập, băm mật khẩu bằng bcrypt, xác thực bằng JWT và phân quyền thành viên, quản trị viên. Khách có thể duyệt các nội dung công khai.
5. **Quản lý phim.** Thêm, sửa, gán nhiều thể loại. Khi nhận yêu cầu xóa, hệ thống ẩn phim đã có đánh giá và xóa phim chưa có đánh giá.
6. **Quản lý thể loại.** Khi thêm hoặc đổi tên, hệ thống bỏ khoảng trắng ở hai đầu, chỉ nhận từ 1 đến 50 ký tự và từ chối tên trùng, không phân biệt chữ hoa, chữ thường. Đổi cách viết của chính tên đang sửa vẫn giữ liên kết với các phim. Danh mục MovieLens có 19 thể loại. Bộ nhập bỏ qua nhãn `(no genres listed)` của 34 phim chưa phân loại.
7. **Quản lý người dùng.** Quản trị viên xem lịch sử đánh giá và danh sách muốn xem của từng tài khoản, mặc định 10 phim mỗi trang. Mỗi dòng có tên phim, năm phát hành và ngày thêm. Ghi chú riêng chỉ hiển thị cho chủ tài khoản.
8. **Tra cứu.** Tìm nhanh bằng Ctrl + K, lọc theo thể loại, khoảng năm phát hành và số lượt chấm tối thiểu, sắp xếp kết quả.
9. **Chi tiết phim.** Xem thông tin và phân bố điểm. Khi có mã video phù hợp, người dùng có thể chọn giữa các video khác nhau, giảm sáng và mở video trên YouTube. Khi thiếu mã, trang cung cấp liên kết tìm trailer theo tên và năm phát hành. Website chỉ hỗ trợ xem trước.
10. **Bảng xếp hạng.** Cho phép điều chỉnh trọng số Bayes, xem phim được đánh giá cao nhưng ít người chấm và phim đứng đầu từng thể loại.
11. **Đánh giá và bình luận.** Thêm, sửa, xóa điểm từ 0,5 đến 5,0 sao theo bước 0,5. Hỗ trợ che nội dung tiết lộ cốt truyện và hiển thị nhãn “Fan cứng” theo điều kiện điểm và độ dài bình luận.
12. **Hồ sơ cá nhân.** Tải lần lượt các trang đánh giá để thống kê và xuất lịch sử. Tệp JSON chứa điểm, bình luận, phim muốn xem kèm ghi chú và tối đa 12 phim vừa xem trên thiết bị. Khi khôi phục, người dùng xác nhận tài khoản đích. Hệ thống hỗ trợ cả tệp cũ dùng `watchlist_ids` và báo riêng số mục đã ghi, mục lỗi, mục bỏ qua.
13. **Chuẩn bị dữ liệu.** Đối chiếu mã băm SHA-256, kiểm tra dữ liệu đánh giá, xử lý bản ghi trùng và chia theo thời gian chấm của từng người dùng. Lưu tệp trước và sau xử lý để kiểm chứng.
14. **Gợi ý phổ biến.** Xếp hạng bằng điểm trung bình có trọng số Bayes. Dùng làm mốc đối chứng và gợi ý cho người chưa chấm phim.
15. **Item-KNN.** Tính độ tương đồng cosin trên điểm đã trừ trung bình từng người dùng. Khi có dữ liệu phù hợp, hệ thống nêu tối đa hai phim tương tự đã được chấm từ 3,5 sao. Nếu thiếu phim để minh họa, hệ thống giải thích cách dự đoán dựa trên các phim đã chấm.
16. **Biased SVD.** Ước lượng độ lệch của người dùng và phim, sau đó phân rã ma trận phần dư bằng `scipy.sparse.linalg.svds`. Bước khảo sát đặc trưng dùng 25 nhân tố. Cấu hình được chọn để đánh giá ở Chương 5 dùng 15 nhân tố. Gợi ý SVD hiển thị điểm dự đoán dựa trên hồ sơ ở lần huấn luyện gần nhất.
17. **Thực nghiệm.** So sánh bốn phương pháp gồm trọng số Bayes, User-KNN, Item-KNN và Biased SVD. Thử 18 cấu hình, chọn theo RMSE trên tập xác thực và kiểm định chéo ba phần trên tập huấn luyện gộp với tập xác thực. Dùng tập kiểm tra riêng cho đánh giá cuối.
18. **Gợi ý trên website.** Chế độ tự động chọn giữa phổ biến, Item-KNN và Biased SVD. Mỗi phim có lý do và phương pháp thực tế, kể cả phim phổ biến được bổ sung khi thiếu láng giềng. Màn hình so sánh chỉ đếm phim trùng giữa SVD và KNN khi hai mô hình thực sự trả kết quả. Màn hình đối chiếu hai phim dùng độ tương đồng thể loại nếu thiếu dữ liệu KNN.
19. **Quản trị và báo cáo.** Thống kê, nhập dữ liệu, huấn luyện nền, kiểm tra mô hình trước khi phát hành, kích hoạt lại phiên bản cũ và ghi nhật ký gợi ý. Quản trị viên xuất danh mục phim dạng CSV. Thành viên xuất lịch sử đánh giá và danh sách gợi ý từ màn hình tương ứng.
20. **Kiểm thử.** Ngày 26/12/2026, MovieRec đạt 34/34 ca pytest trên PostgreSQL 17.11 và 5/5 ca JavaScript. Bảng 5.5 tổng hợp các ca Python. Bảng 5.6–5.11 và G.1 mô tả dữ liệu, thao tác, kết quả mong đợi và thực tế của từng ca. Phụ lục E liệt kê các ca gốc. Bảng G.1 trình bày 8 ca bổ sung.

**Minh chứng cho các yêu cầu 6, 7, 9, 12 và 16**

| Thao tác đã kiểm tra | Kết quả quan sát |
|---|---|
| Đổi tên một thể loại thành tên đã có, kèm khoảng trắng và khác kiểu chữ | API từ chối với mã 409. Đổi riêng kiểu chữ của chính tên đó vẫn giữ liên kết phim. |
| Mở tài khoản thử có 101 phim muốn xem | Quản trị viên mở được trang 2 trong 11 trang. Phản hồi chi tiết không chứa ghi chú riêng. |
| Mở trang phim với dữ liệu video mô phỏng | Hai mã khác nhau cho phép chuyển video. Mã lặp được loại bỏ. Khi thiếu mã, trang chỉ dẫn đến tìm kiếm trên YouTube. |
| Khôi phục và xuất lại tệp JSON trong Chrome | Ghi được 201 đánh giá, 101 phim muốn xem và 1 phim gần đây. Một mã phim không tồn tại gây lỗi. Một mục trùng và một mục sai bị bỏ qua. |
| So sánh kết quả với tài khoản mới và tài khoản đã huấn luyện | Tài khoản mới nhận phim phổ biến, sau khi chấm nhận Item-KNN. Hồ sơ đã được học trả về dự đoán SVD. |

Ca tự động JS01 kiểm tra việc đọc đủ ba trang, gồm 401 đánh giá và 101 phim muốn xem. Lần thử trên Chrome ở bảng trên dùng 201 đánh giá. Dữ liệu thử tách riêng với dữ liệu MovieLens dùng cho Bảng 5.1–5.3 và 5.12–5.15. Việc phát video thực tế phụ thuộc nhà cung cấp.

## 4. Công cụ – công nghệ sử dụng

| Thành phần | Công nghệ và vai trò |
|---|---|
| Giao diện | React 18, Vite, HTML, CSS, JavaScript |
| Máy chủ | Python, FastAPI, REST API và JSON |
| Cơ sở dữ liệu | PostgreSQL 17.11, SQLAlchemy ORM, Alembic |
| Xác thực | PyJWT với HS256 và bcrypt |
| Dữ liệu và mô hình | pandas và NumPy xử lý dữ liệu, scikit-learn tìm láng giềng, SciPy phân rã ma trận thưa |
| Thực nghiệm và kiểm tra | Jupyter Notebook, Matplotlib, pytest, Node.js, Git, GitHub Actions và Docker Compose |

Lần chạy dùng cho Chương 5 có mã `20261128-225013`. Thông tin môi trường ghi nhận SciPy 1.18.1, scikit-learn 1.9.1 và không ghi nhận phiên bản scikit-surprise. Mã huấn luyện thực thi Biased SVD bằng SciPy. Scikit-surprise được nêu trong đăng ký. Các số liệu ở Chương 5 thuộc bản cài đặt bằng SciPy.

## 5. Tài liệu tham khảo

Mười tài liệu sử dụng trong báo cáo sáu chương

1. Aggarwal C. C. (2016), Recommender Systems: The Textbook. Springer International Publishing, Cham.
2. FastAPI (không năm), [Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/), truy cập ngày 16/12/2026.
3. GroupLens (2018), MovieLens Latest Small Dataset, tệp README của bản phát hành ngày 26/09/2018. University of Minnesota.
4. Harper F. M. and Konstan J. A. (2015), “The MovieLens datasets: History and context”, ACM Transactions on Interactive Intelligent Systems, 5(4), Article 19, pp. 19:1–19:19.
5. Koren Y., Bell R. and Volinsky C. (2009), “Matrix factorization techniques for recommender systems”, IEEE Computer, 42(8), pp. 30–37.
6. PostgreSQL Global Development Group (không năm), [PostgreSQL 17 — pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html), truy cập ngày 16/12/2026.
7. Resnick P., Iacovou N., Suchak M., Bergstrom P. and Riedl J. (1994), “GroupLens: An open architecture for collaborative filtering of netnews”, Proceedings of the 1994 ACM Conference on Computer Supported Cooperative Work, pp. 175–186.
8. Sarwar B., Karypis G., Konstan J. and Riedl J. (2001), “Item-based collaborative filtering recommendation algorithms”, Proceedings of the 10th International Conference on World Wide Web, pp. 285–295.
9. scikit-learn (2026), [*NearestNeighbors*](https://scikit-learn.org/1.9/modules/generated/sklearn.neighbors.NearestNeighbors.html). [scikit-learn 1.9.1 documentation](https://pypi.org/project/scikit-learn/1.9.1/), accessed on 29/12/2026.
10. SciPy (2026), [*scipy.sparse.linalg.svds*](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L99). [SciPy v1.18.1](https://pypi.org/project/scipy/1.18.1/), GitHub, accessed on 29/12/2026.

Tài liệu đọc thêm về scikit-learn và thư viện Surprise trong đề cương

11. Pedregosa F. và cộng sự (2011), [Scikit-learn: Machine Learning in Python](https://jmlr.org/papers/v12/pedregosa11a.html), Journal of Machine Learning Research, 12, 2825–2830.
12. Hug N. (2020), [Surprise: A Python library for recommender systems](https://joss.theoj.org/papers/10.21105/joss.02174), Journal of Open Source Software, 5(52), 2174.

## 6. Phạm vi đề tài

- **Dữ liệu.** MovieLens `ml-latest-small` có 9.742 phim trong danh mục. Trong đó, 9.724 phim có ít nhất một lượt chấm. Tổng cộng có 100.836 lượt đánh giá của 610 người dùng.
- **Chia tập.** Theo thứ tự thời gian của từng người dùng, tập huấn luyện có 70.580 lượt, tập xác thực có 15.145 lượt và tập kiểm tra có 15.111 lượt. Sau khi chọn tham số, bốn phương pháp được huấn luyện lại trên 85.725 lượt của hai tập đầu.
- **Dự đoán điểm.** RMSE và MAE được tính trên 13.875 lượt hợp lệ. Có 1.236 lượt kiểm tra thuộc về phim chưa từng xuất hiện trong hai tập đầu.
- **Xếp hạng.** Tính Precision@10 và Recall@10 trên 582 người có ít nhất một phim đạt từ 4,0 sao trong tập kiểm tra. Độ phủ là tỷ lệ phim khác nhau xuất hiện trong các danh sách gợi ý trên 8.604 phim của tập dùng để huấn luyện lại.
- **Vận hành.** Website dùng cả dữ liệu MovieLens và đánh giá trên web khi huấn luyện phiên bản phục vụ người dùng. Kết quả so sánh thuật toán và phân tích sai số chỉ dùng MovieLens. Các ca kiểm thử chức năng dùng môi trường riêng.

## 7. Đối tượng nghiên cứu

Đề tài nghiên cứu cách dùng lịch sử đánh giá để dự đoán điểm và xếp hạng phim chưa chấm. Ma trận 610 người dùng và 9.742 phim có khoảng 98,30% ô trống. User-KNN là phương pháp đối chứng ngoại tuyến. Ba phương pháp còn lại tham gia gợi ý trên website.

## 8. Nơi áp dụng

MovieRec phục vụ tra cứu, chấm điểm và gợi ý phim trong phạm vi đồ án. Có thể dùng hệ thống để minh họa quy trình thực nghiệm và tích hợp mô hình vào ứng dụng web tại Khoa Công nghệ Thông tin. Việc triển khai trên nền tảng thương mại hoặc chuyển sang lĩnh vực khác cần đánh giá riêng.

## 9. Tính khả thi

Website có thể trình diễn trên máy cá nhân. Trong lần kiểm tra chuyển dữ liệu và phục hồi bản sao lưu ở Chương 5, 142.519 dòng thuộc 15 bảng khớp với nguồn. Trong số đó có 100.836 lượt đánh giá MovieLens và 38 lượt trên website, gồm 20 lượt kèm bình luận. Đây là số liệu tại thời điểm kiểm tra. Poster, thông tin mở rộng và trailer phụ thuộc vào nguồn bên ngoài.

## 10. Điểm mạnh và giới hạn của đề tài

| Câu hỏi đánh giá | Kết quả trên tập kiểm tra |
|---|---|
| Phương pháp nào dự đoán điểm sát nhất? | Biased SVD có RMSE 0,8721 và MAE 0,6710 sao. |
| Phương pháp nào tìm được nhiều phim phù hợp trong 10 vị trí đầu nhất? | User-KNN dẫn đầu với Precision@10 đạt 5,52% và Recall@10 đạt 6,89%. |
| Phương pháp nào bao phủ danh mục rộng nhất? | Item-KNN đạt độ phủ 21,77%. |
| Nhóm nào dễ gặp sai số lớn? | Nhóm 0,5–2 sao chiếm 13,89% số lượt đủ điều kiện nhưng có 374 trong 438 lượt SVD sai trên 2 sao (85,39%). |
| Vì sao dự đoán sát vẫn có thể bỏ sót phim? | Trong 2.897 lượt đạt từ 4 sao và có sai số SVD tối đa 0,5 sao, 2.793 lượt nằm ngoài Top 10. |

[Bảng 5.12–5.15](../Bao_Cao_Do_An_CS2_Phan_Quoc_Duy_235019.pdf#page=74) phân tích sai số theo điểm thật và số lượt chấm của phim. Với 1–9, 10–49 và từ 50 lượt chấm ở hai tập đầu, MAE của SVD lần lượt là 0,6841, 0,6626 và 0,6699 sao. Số lượt chấm tăng chưa bảo đảm sai số giảm đều.

Khi chưa có điểm hoặc chưa có mô hình hoạt động, MovieRec gợi ý theo độ phổ biến. Khi hồ sơ mới có điểm hoặc vừa thay đổi, hệ thống có thể dùng Item-KNN và bổ sung phim phổ biến nếu thiếu láng giềng. Biased SVD được dùng tự động khi mô hình đã học hồ sơ hiện tại. Phim mới chưa có đánh giá vẫn là một hạn chế. Hướng phát triển là kết hợp thông tin nội dung với tín hiệu từ đánh giá.
