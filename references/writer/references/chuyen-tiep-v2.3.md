# Chuyển Auto365 Writer từ V2.2 R3 lên V2.3

Chuẩn V2.3 hợp nhất ngày 14/11/2026. Bản Writer trước trên GitHub là V2.2 R3, commit `1301f3fe8f70aa16f221ab59df7989ca6843cc97`.

## Nguồn

- [Markdown V2.3 công khai](Auto365_V2.3_2026-11-14.md).
- [JSON V2.3 công khai](grading_spec_V2.3_2026-11-14.json).
- [Nền chi tiết R1 có sẵn](Auto365_V2.2_R1_base_extracted.md) chỉ truy nguyên điều chưa thay. Phiếu chấm hiện hành vẫn cần xác nhận được duyệt.

SHA-256 của Markdown gốc là `81fb8521fba2bb7d55de45019bccb47950c01343324a8f4ea2b4e6579608ed5d`. SHA-256 của JSON gốc là `39354d30fefcc930720fe20cc1ad1144111b20e37824a117578085637ff00512`. Bản GitHub ẩn liên kết Library, Drive, Docs, Sheets nội bộ và dùng đường dẫn tương đối cho tệp tham chiếu. Các hash trên dùng để truy nguyên tài liệu đầu vào.

## Ưu tiên và khác biệt vận hành

Áp dụng khung chung V2.3 cho mọi ngành, vai trò và cấp kiểm. Đọc Phần V cho phim cách nhiệt, Phần VI cho bi gầm, Phần III cho điều khoản kỹ thuật và R1 cho định nghĩa chi tiết còn hiệu lực. Phần I, II, IV và các ví dụ ghi dữ kiện tại thời điểm rà soát. Đọc `description` và `evaluation_instruction` trong mỗi quy tắc JSON V2.3.

Giữ BS01–BS08, N1–N8, IMG01–IMG10 và L1–L10. Mười hai tiêu chí có tổng 100 điểm với C = 30, S = 30, G = 25, U = 15. Ngưỡng đạt là tổng 95, SEO 28,50 và GEO 23,75. Chốt điểm khi có phiếu chi tiết được duyệt và bằng chứng phù hợp. Với CX, ghi `null` ở phần chưa xác nhận và báo điểm phần đã kiểm theo đúng mẫu số. Hạng mục không áp dụng cần lý do và xử lý theo phiếu được duyệt.

Ghi kết quả cho nội dung, SEO/GEO, IT/HTML, sau xuất bản và theo dõi hiệu suất. Mỗi kết luận có cấp kiểm, tập mẫu, môi trường và giới hạn. Đối chiếu HTML nguồn và DOM sau render trong template thật, gồm head, widget, schema, bộ lọc, bảng dự phòng và CTA. Xác minh chủ đích của `noindex` ở trang giao dịch/phân trang.

Với bi gầm, xác nhận theo đúng xe, đời, phiên bản, thị trường, hiện trạng, mã đèn và phương án. Ghi riêng lens và kích thước toàn cụm, nguồn điện và điều khiển, can thiệp thực tế và phạm vi bảo hành. Tách phiên bản nhiệt màu khi mua với khả năng đổi màu khi sử dụng. Ghi trạng thái tương thích và bằng chứng thi công theo từng nguồn.

Áp dụng Mục 6.11 cho bài cũ ở mọi tuyến. Kiểm vai trò, nguồn, truy vấn, index/canonical, liên kết, chuyển đổi và giá trị hồ sơ trước khi chọn giữ, cập nhật, trình hợp nhất, chờ xác minh hoặc trình thay đổi truy cập. Chỉ đề xuất chuyển hướng 301 đến nội dung kế thừa tương đương. Dùng tên tệp gợi ý `V23_{Rx}` và ưu tiên định dạng người dùng đã chọn.

## Tình huống cần giữ đúng

| Tình huống | Kết quả |
| --- | --- |
| Đã có điểm của 12 tiêu chí, thiếu phiếu được duyệt | Ghi chưa đủ căn cứ chốt điểm và xác định phiếu cần đối chiếu |
| Lens 3 inch, chưa rõ pát/khoảng hở | Ghi CX cho khả năng lắp vừa |
| Thiết bị 12 V, chưa rõ điều khiển | Xác minh điều khiển và chẩn đoán tải trước khi đề xuất bộ giải mã |
| Có hồ sơ xác nhận tương thích, chưa có ca thực tế | Mô tả đúng phạm vi tương thích đã xác nhận |
| Bộ lọc báo 0/0, bảng dự phòng có SKU | Kiểm HTML nguồn, DOM và các trạng thái bộ lọc |
| 0 lượt nhấp trong 90 ngày hoặc hai bài cùng xe | Đối chiếu vai trò, truy vấn, index, liên kết, chuyển đổi và giá trị riêng |
| Đã kiểm một template | Chốt đúng mẫu và môi trường đã kiểm |
| Thiếu dữ liệu CrUX | Ghi giới hạn dữ liệu người dùng và dùng phép đo lab để điều tra |
