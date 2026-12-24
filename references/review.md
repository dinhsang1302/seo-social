# Phiếu nội bộ cho mỗi ca

Chép các trường review_output_contract và applicability_policy từ --policy vào hồ sơ theo cấp kiểm. Khóa URL, revision, ngày, vai trò trang, ngành, môi trường, nguồn, người kiểm thực tế, phiếu được duyệt nếu có. Tách tự kiểm khỏi duyệt độc lập. Với từng phát hiện ghi mã, trạng thái, vị trí, bằng chứng, ảnh hưởng, cách sửa, chủ trì, kết quả kiểm lại. Ghi KHÔNG ÁP DỤNG kèm lý do, CX khi chưa kiểm. Đọc P0_01 đến P0_09, BS01–08, N1–8, IMG01–10, L1–10 theo phạm vi. Không cộng điểm riêng hoặc trừ lặp.

## Website nguồn

- Nội dung C1–C3. Đối chiếu từng ý với URL, đoạn, ảnh và ngày. Khóa xe/phiên bản, hạng mục, SKU, vị trí, cơ sở, giá và điều kiện, bảo hành. Phân biệt hãng công bố, quan sát tại ca và đo/thử có hồ sơ. Kiểm lý do lựa chọn, đánh đổi, tính hữu ích, văn phong. Mâu thuẫn thì loại ý hoặc yêu cầu bằng chứng.
- SEO/GEO S1–S3, G1–G3. Kiểm intent, vai trò URL, tiêu đề, tổ chức nội dung, liên kết, câu trả lời, căn cứ, giới hạn, tác giả và người xác nhận. Rà bài cũ theo mục 6.11 khi phù hợp.
- IT/HTML theo Phần III, mục 12–13 nền và U1–U3 cùng điều khoản liên quan. Đối chiếu GET, status, canonical, robots, title, description, H1, JSON-LD với nội dung, shortcode lộ, ảnh src/srcset/alt, link và CTA. Xem DOM render, mobile, desktop, luồng liên hệ và sự khớp revision riêng khi được giao. HTML tĩnh chỉ cung cấp dấu hiệu. Không xác nhận backend, hiển thị hay U3 từ một tệp. Không gửi form thật.
- Kết luận riêng Content, SEO/GEO, IT/HTML, sau xuất bản, hiệu suất. Lỗi HTML ngoài phạm vi Facebook ghi riêng. Chặn link sai đích hoặc ý sai ảnh hưởng bản đăng. Không tự sửa CMS.
- Đúng phiếu đã duyệt, đủ bằng chứng mới chốt số theo scoring và final_decision_logic. C30 + S30 + G25 + U15. Tổng ≥95/100, S≥28,5, G≥23,75 trước làm tròn và không còn lỗi chặn áp dụng. CX là null, chỉ báo phần đã kiểm trên mẫu số tương ứng. Không tự quy đổi. Không lấy điểm web làm điểm Social.

## Từng bản Page và Group

Kiểm riêng từng bản bằng ĐẠT / CHƯA ĐẠT / CX / KHÔNG ÁP DỤNG có lý do. Không dùng điểm web cho Facebook. Bắt buộc tự chấm riêng theo [thang Social 100 điểm](social-score.md) trước khi bàn giao.

| Phần | Đối chiếu |
|---|---|
| C1–C3, BS/N | Từng claim, quyết định và điều kiện, không bịa, đúng giọng Page hoặc cộng đồng |
| S1–S3, G1–G3 | Ý định, cụm xe + dịch vụ, câu trả lời, căn cứ và link bình luận khớp bài gốc. HTML/schema của Facebook ngoài phạm vi |
| IMG | Mở từng ảnh thật, kiểm nguồn, quyền, riêng tư, biển số, cùng xe, vị trí, khả năng so sánh, thứ tự và bản di động. ALT chỉ để tìm ứng viên |
| U1–U3 | Khả năng đọc khi có preview, CTA, đúng danh tính, revision, ảnh và đích. Ghi riêng phần cần kiểm sau đăng |

Lập Image Pack gọn theo mục 11 cho ảnh đã chọn. Bỏ ảnh chưa có quyền hoặc chưa kiểm. Dữ kiện trọng yếu chưa rõ thì bỏ hoặc giữ bản nháp. Ghi lỗi cần sửa, phần chờ xác minh và điều kiện duyệt từng đích. Không suy hiệu quả SEO từ điểm hoặc việc có link.
