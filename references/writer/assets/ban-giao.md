# Bộ bàn giao và tự kiểm Auto365 Writer — V2.3

Áp [chuyển tiếp/nguồn hiện hành](../references/chuyen-tiep-v2.3.md), nền V2.2 R1 và phần sửa R2/R3. Đây là tự kiểm Writer, không thay reviewer độc lập. Phiên bản chuẩn V2.3 tách revision bài Rx. Không đổi nhãn điểm cũ hoặc giả chữ ký/người duyệt.

## Bộ ba bài hoàn chỉnh

| File | Nội dung |
| --- | --- |
| `01_{MaBai}_V23_{Rx}.pdf` | Bài cho khách: H1, toàn bài, bảng/ảnh/chú thích/link, không điểm/CX/mã QC/placeholder |
| `02_{MaBai}_V23_{Rx}_Full_SEO_Pack.md` | Toàn bài khớp PDF, brief/nguồn/Data Matrix/SEO Pack/Image Pack, tự đánh giá theo phạm vi |
| `03_{MaBai}_V23_{Rx}_CMS.md` | Mapping trường/vị trí chèn, ảnh/ALT/caption/link/metadata/schema/CTA, dữ liệu dùng chung/phụ thuộc/kiểm triển khai |

Tên là mẫu, dùng mã/revision bài thật, ghi chuẩn V2.3 và trạng thái nguồn riêng. Đánh giá/U3 có thể trong02 hoặc03, không bắt file4. Ảnh/source đính kèm hoặc link team truy cập được. Định dạng/phạm vi người dùng chốt ưu tiên; chỉ HTML khi yêu cầu, IT-only giao source/tài nguyên+MD dùng bộ Content sẵn, không viết lại bộ ba. Chỉ đoạn/dàn ý không nhận bộ đầy đủ.

PDF phải render xem tiếng Việt, bảng, media, link, ngắt trang và đối chiếu Full MD; HTML được giao kiểm đúng phạm vi. Thiếu công cụ/nguồn ghi chưa hoàn tất và CX đúng lớp, không nhận đã tạo/U3 đạt. Không lấy PDF chứng minh widget/lead chạy trên production.

## Full SEO Pack và nguồn

Dùng [brief/Data Matrix/Image Pack](phieu-brief.md). Ghi title/meta/H1/heading/câu trả lời theo vai trò, từ khóa/intent, URL/canonical/môi trường, link đi-đến/anchor/ngày kiểm, ảnh/ALT/caption/vị trí/OG/schema, author/reviewer thật/ngày, cấu hình/giá/phạm vi/nguồn. Lưu baseline và tách phần bài khách đọc khỏi hồ sơ nội bộ.

Local có version chuẩn dịch vụ/nhóm điểm/ngoại lệ, cơ sở/Maps đúng nơi, tiếp nhận khác case. Lời hứa CTA có nguồn, giữ xe–dịch vụ–cấu hình–điểm, trạng thái sau gửi/nơi nhận/giờ/SLA thật. Ghi đầu mối dữ kiện, vị trí phụ thuộc và kết quả đối chiếu sau đổi. Tuyến phim có ma trận đặc tính, cặp URL/đoạn trùng/giá trị bổ sung và quyết định biên tập R3; không dùng ngưỡng trùng để tự gộp/xóa.

Image Pack có Asset ID/URL/nguồn-quyền/vai trò/claim-cấp bằng chứng/xe-SKU-vị trí-cơ sở/filename-ALT-caption/width-height-format-bytes/rendition/vị trí-hero-OG-schema/QC người-ngày-trạng thái/mapping URL. QC nguồn/bản xuất và bản chèn, không làm hồ sơ ảnh trùng riêng.

## Một bảng trạng thái và điểm

| Tiêu chí | Tối đa | Điểm xác nhận hoặc null khi CX | Trạng thái/phạm vi | Bằng chứng/vị trí/tác động/cách sửa |
| --- | ---: | --- | --- | --- |
| C1 dữ kiện chính xác | 10 | | | |
| C2 đầy đủ cho quyết định | 10 | | | |
| C3 tự nhiên/hữu ích | 10 | | | |
| S1 intent/URL/phân vai | 10 | | | |
| S2 on-page/tổ chức | 10 | | | |
| S3 liên kết/triển khai | 10 | | | |
| G1 trả lời rõ/truy nguyên | 10 | | | |
| G2 lập luận/giới hạn | 10 | | | |
| G3 nguồn/người xác nhận | 5 | | | |
| U1 hiển thị/đa thiết bị | 5 | | | |
| U2 hành động/tương tác | 5 | | | |
| U3 hồ sơ/đồng bộ | 5 | | | |

C30/S30/G25/U15; tổng100; ngưỡng đầy đủ tổng≥95, S≥28,50, G≥23,75 trên số gốc. Khi đủ tổng/10=tổng÷10, SEO/10=S÷30×10, GEO/10=G÷25×10. CX không0/điểm tối đa; không xóa tiêu chí hoặc chia lại100. Ví dụ C/S/G82/85, U1–U3CX, **tổng production chưa chốt**. Không dùng dải100/90–99/50–89/0–49%, bước trừ cố định hoặc khoảng tối đa V1.9 làm luật mới.

| Nhóm đã kiểm | Điểm xác nhận/mẫu số chính phần đã kiểm | Phần CX | Có đủ phạm vi chốt tổng/ngưỡng không |
| --- | --- | --- | --- |

BS/N/IMG/L không có điểm riêng; trạng thái **ĐẠT/CHƯA ĐẠT/CX/không áp dụng có lý do** theo nhiệm vụ/giai đoạn. Một bằng chứng tham chiếu nhiều mã, không phạt lặp cùng tác động. Không biến mọi required không đạt thành FAIL toàn bộ; P0 chặn phần tương ứng, P1 có vị trí/tác động/đầu mối. Thiếu quyền/công cụ là CX, không NA. Lỗi đã xác nhận ở phần được giao vẫn chưa đạt phần đó dù phần khác CX.

| Nhóm | Nội dung cần đối chiếu |
| --- | --- |
| BS01–08 | Nguồn/cấp bằng chứng; xe điện khi liên quan; lựa chọn/quyết định; giá/giá trị; ảnh/QC; metadata/phụ thuộc; hành động/tiếp nhận; nghiệm thu/đo |
| N1–08 | Thực thể/vai trò; thông tin điểm; dịch vụ xác nhận; bằng chứng; giá/hậu mãi; nguồn/người; truy cập; hồ sơ/theo dõi |
| IMG01–10 | Vai trò ảnh; nhận diện/crop; filename/URL; ALT/caption; kích thước/format; truy cập img; responsive/loading; metadata/sitemap; quyền/claim; hồ sơ/QC/theo dõi |

Đọc nguyên nghĩa từng mã trong nguồn JSON kèm revision_addenda; bảng trên là điều hướng, không thay rule. Không thêm V18-N như bộ hiện hành. P0_01–09 trong JSON là nhóm dữ kiện/case/giá-thông tin mâu thuẫn/thực thể-quyền lợi/lời hứa/quyền ảnh/truy cập-CTA/URL-sitemap/đồng bộ-tuyên bố kết quả, không đổi từ BLOCK cũ bằng số thứ tự.

## L1–L10 hiện hành: không dùng nghĩa L cũ

| Mã | Kiểm triển khai |
| --- | --- |
| L1 | URL/môi trường/title/meta/H1/canonical/revision |
| L2 | Nội dung/bảng/nguồn/link/mục lục đọc được; không shortcode thô |
| L3 | Ảnh/video/tài sản/ALT/caption/responsive/lazy đúng |
| L4 | Schema đúng vai trò/hiển thị, @id/địa chỉ/tọa độ/sameAs |
| L5 | Robots/noindex/noimageindex/X-Robots/CDN/WAF; GET/type/body đúng |
| L6 | Sitemap bài/ảnh/canonical/URL hợp lệ, kiểm sau CDN |
| L7 | Mobile/desktop/bảng/chữ/thao tác/CTA; header/DOM/hiệu năng theo phạm vi |
| L8 | Gọi/Maps/chọn điểm/form/ngữ cảnh/trạng thái lỗi-thành công/bước tiếp |
| L9 | Tracking: nhấp/yêu cầu/nhận lead/lịch/đơn và dữ liệu mô phỏng |
| L10 | Bàn giao/người kiểm/lỗi mở và theo dõi index/search riêng |

Với từng mã BS/N/IMG/L ghi: **mã/trạng thái/lý do áp dụng/giai đoạn/revision/URL hoặc asset/bằng chứng-vị trí/người-ngày/công cụ-giới hạn/lỗi-tác động/đầu mối/cách đóng**. HTTP200 không tự chứng minh bot/index; lab không tự là CWV field. Mọi check áp dụng cần đúng bản triển khai. Nguồn quét137URL là lịch sử, không kiểm hiện tại.

## Kết luận và U3

Đối chiếu file01 ↔ toàn bài file02 ↔ SEO/Image Pack/đánh giá ↔ CMS file03, cùng revision nguồn/dữ kiện/media/giá/link/CTA. Giữ ngày xuất bản gốc; sửa thật mới đổi ngày cập nhật, ngày kiểm riêng. Phiếu cũ/tên file không chứng minh U3.

Chỉ chốt đủ ba ngưỡng khi đã kiểm đầy đủ và không P0/điều kiện áp dụng còn mở. Kết luận riêng **nội dung / SEO-GEO / IT-HTML / sau xuất bản / theo dõi hiệu suất**; demo/staging/production là môi trường kiểm. CX=>chưa đủ bằng chứng phần đó, lỗi/P0 xác nhận=>chưa đạt phần đó. Không dùng chất lượng Content thay kiểm backend/production hoặc hiệu quả kinh doanh.

## Chỉ dẫn CMS và quyền thay đổi

Mapping URL/metadata/ảnh/ALT/caption/schema/CTA/ngày theo nguồn duyệt; Article+BreadcrumbList theo nhóm tư vấn R2, registry @id/quan hệ đúng, sameAs đúng hồ sơ; không review/Offer giả. Tách bản hiện hành/historical case, cùng nguồn giá giữa widget/bảng/form/schema, fallback shortcode không lộ mã, header không nhân đôi.

llms.txt tùy chọn không điểm GEO; đã public sai thì sửa đồng bộ theo quyền. GET qua CDN kiểm HTTP/type/UTF-8/body/JSON-LD/soft404; ghi compressed transfer và decoded body với điều kiện có nén thực. Runbook/hai phiên/CDN không tự authorize clear cache/WAF. Chính sách bot/platform tra hiện hành khi triển khai, không nguồn lịch sử thành xác nhận.

Năm nhóm cần thẩm quyền/phê duyệt lưu vết: AI/training control, WAF, tài sản URL/canonical/301/noindex đã index, danh tính/địa chỉ/tọa độ/giá/chính sách chưa xác nhận, ảnh/dữ liệu riêng chưa có quyền. Phân biệt đề xuất với đã làm; không thực hiện ngoài phạm vi.

## Theo dõi khi được giao

| Lượt/revision câu hỏi | Nền tảng/model/chế độ/tìm web | Ngày giờ/múi giờ/vị trí biết được | Câu nguyên văn/toàn phản hồi | Nguồn URL và mở đối chiếu claim | Mức không có/nhắc/link chung/link sát claim | Cơ sở đúng/sai/sai lệch | Mẫu hợp lệ/lỗi-thiếu/đối chứng |
| --- | --- | --- | --- | --- | --- | --- | --- |

Q1–Q6 ×5 bề mặt ×3lượt =90/mốc khi đủ khả dụng; không lẫn5 tín hiệu độc lập nền với5bề mặt. Nhóm URL đối chứng khi thử, không mớm thương hiệu, đọc URL chỉ định riêng. Web/Image/multimodal/Discover/Search AI riêng; nhắc tên/citation không tự Recommended. Lead/lịch/đơn có mã CRM/nguồn/cohort/mẫu số/độ trễ, không click=đơn. Không tự API phí/automation/gửi lead thật.

| Lỗi/CX/P1/việc | Lớp/phạm vi/tác động | Nguồn cần bổ sung/cách sửa/điều kiện đóng | Người thực tế/quyền cần | Trạng thái |
| --- | --- | --- | --- | --- |

Khi sửa theo Reviewer, đồng bộ các trường phụ thuộc và ghi người duyệt thực tế.

## Điều kiện V2.3 trước chốt số điểm

Ghi nguồn, phiên bản, ngày, người duyệt, phạm vi và trạng thái xác nhận của phiếu chi tiết đang dùng. Dùng bảng điểm nền R1 để truy nguyên trọng số kế thừa. Nếu thiếu phiếu được duyệt hoặc bằng chứng trọng yếu, ghi chưa đủ căn cứ và tổng điểm `null`. Lỗi đã xác nhận vẫn chặn phần bị ảnh hưởng. Tính hạng mục không áp dụng theo phiếu được duyệt.

Mỗi kết luận ghi V2.3, cấp bài/URL, template/component hoặc toàn website, tập mẫu, môi trường, bằng chứng và giới hạn đã kiểm. Ghi kết quả theo năm giai đoạn gồm nội dung, SEO/GEO, IT/HTML, sau xuất bản và theo dõi hiệu suất.

Với bi gầm, ghi đúng tổ hợp xe, đời, phiên bản, thị trường, hiện trạng, mã đèn và phương án. Data Matrix ghi riêng cơ khí, nguồn cấp, điều khiển, chẩn đoán tải, thông số mỗi đèn/cặp, giá, ba phạm vi bảo hành, hồ sơ ca và quyền tư liệu. Khi mới có xác nhận tương thích, mô tả đúng phạm vi được xác nhận.

Với IT/HTML, ghi HTML nhúng hay toàn trang. Kiểm H1, head, metadata và ID trùng, ảnh hưởng của CSS/JS trong template thật và các trạng thái bộ lọc. Đối chiếu HTML nguồn, DOM, bảng/thẻ dự phòng và số đếm. Khi dùng `--compressed`, đọc `Content-Encoding` thực tế và ghi riêng số byte truyền với số byte của thân phản hồi sau giải nén.

Khi rà bài cũ ở mọi tuyến, dùng Mục 6.11 để chọn giữ, cập nhật, trình hợp nhất, chờ xác minh hoặc trình thay đổi truy cập. Chỉ đề xuất 301 đến trang kế thừa tương đương và kiểm lại sau khi triển khai.
