# Phiếu tự kiểm Social 1.3

Đánh giá bản nháp riêng từng kênh. Không dùng thang web của Writer, không hứa thứ hạng hay tương tác. Người biên tập tự chấm từng nhóm bằng số nguyên kèm căn cứ cụ thể và lý do trừ. Điểm tối đa khi đáp ứng trọn phần áp dụng, nửa điểm tối đa khi thiếu ý quan trọng, 0 khi không đáp ứng. Chưa đủ căn cứ ghi null và không chốt tổng. Không tự điền điểm cho đủ. Không trừ hai lần cho một lỗi.

| Trường | Tối đa | Câu hỏi khi đọc lại |
|---|---:|---|
| facts | 20 | Xe, đời, phiên bản, vị trí, sản phẩm, cơ sở, giá và kết quả khớp nguồn nào? |
| voice | 20 | Page đúng giọng Trụ Sở Chính? Group có chi tiết nghề, không giả khách, không kể ảnh theo số hay xưng hô gượng? |
| seo | 15 | Đúng ý định, tên xe và hạng mục dễ tìm, từ khóa tự nhiên? |
| aeo | 10 | Có thể trích ngay câu giải đáp thắc mắc mà không cần bấm link? Không ép đặt câu hỏi. |
| geo | 10 | Người đọc biết nguồn, phạm vi, bằng chứng và giới hạn áp dụng? Không chấm khả năng AI thực sự dẫn nguồn. |
| depth | 10 | Có lý do, thông tin giúp lựa chọn hoặc giải thích kỹ thuật vượt phần mô tả ảnh? |
| action | 5 | Page có bước tiếp hữu ích, Group có góc trao đổi hoặc ích lợi thực tế? Không ép CTA hay hashtag. |
| images | 10 | Đã xem ảnh đúng ca, có vai trò, đúng thứ tự, phù hợp đoạn viết và không lộ thông tin riêng? |

## Chấm riêng giọng trước khi tính tổng

Sau --init, điền reviewer, pending, rewrites, samples, lesson, readback, warning_review, gates.natural và scores.voice cho từng kênh. Giữ điểm khác ở null. Chỉ đánh dấu từng voice_checks khi đọc liền caption và bình luận thấy đạt.

- no_faq — không ghép hỏi đáp, mở và kết bằng câu hỏi tư vấn.
- no_script — không đọc như kịch bản chào hàng hay dạy khách chọn sản phẩm.
- no_web_summary — có một câu chuyện riêng của xe, không thu nhỏ các đề mục website.
- no_awkward_repeat — rà từ, cụm từ, cách mở câu, nhịp đoạn và ý lặp ngay cả khi đổi từ.

20 khi đọc trôi chảy, đúng kênh, không còn chỗ gượng. 19 khi còn một hạn chế nhỏ, ghi rõ ở câu nào. Từ 18 trở xuống nếu còn phải sửa nhịp, cách xưng hô hoặc ý lặp. Một mục false chặn dù điểm cao. Máy cảnh báo từ xuất hiện từ 5 lần, cụm hai từ 3 lần, mở câu trùng, danh sách đánh số. Giải thích từng cảnh báo trong warning_review. Máy chặn cụm hai từ từ 4 lần, hai dấu hỏi hoặc nhãn FAQ rõ ràng. Tính cả bình luận, loại URL và hashtag khỏi phép đếm. Máy không xác định được mọi câu gượng.

Chạy python scripts/social_check.py THU_MUC Rx --voice. Chỉ khi ĐẠT GIỌNG mới điền 7 điểm còn lại và hoàn tất các gates. Giữ voice-pass.json cạnh phiếu. Kiểm cuối đối chiếu chữ, ảnh và nhận xét giọng với lần đã chấm. Phiếu 1.2 cần lập lại ở revision mới, giữ lịch sử và tự đọc lại.

## Quy trình bắt buộc

1. Trong thư mục riêng của revision lưu page.md, group.md, comments.json dạng mảng hai chuỗi theo thứ tự Page, Group và draft-Rx.json. Thay Rx bằng revision. Manifest có revision, source (URL chuẩn hoặc chuỗi rỗng khi chỉ có ảnh), page, group (tên đích), order (hai mảng ID ảnh), images (mỗi mục gồm id, file tương đối, hash SHA-256). Dùng tên ID.webp khi thiếu file. Lưu nguồn và hồ sơ ảnh theo review.md.
2. Chạy python scripts/social_check.py THU_MUC Rx --init. Mã 1 là mới lập phiếu, chưa được bàn giao. Không ghi đè phiếu. Sửa nội dung thì tạo revision mới. Ghi samples là 3–5 mã mẫu đúng kênh, lesson là điều học được. rewrites là danh sách chung, ban đầu rỗng. Mỗi vòng tự sửa thêm một dòng ghi revision trước, nguyên nhân và thay đổi, giữ toàn bộ lịch sử khi chuyển revision. Tối đa ba vòng sau bản đầu, không đếm lần kiểm thiếu hồ sơ. Hết lượt vẫn lỗi thì dừng, báo lý do. Không sửa điểm để vượt ngưỡng. Đọc nguồn, xem ảnh, đối chiếu cả hai bài và bình luận, điền social-review.json theo hai bước ở trên. reviewer ghi đúng vai trò tự kiểm. scores là từng cặp [điểm, căn cứ]. readback ghi ý chính, chỗ đã biên tập và khác biệt giữa hai kênh. warning_review giải thích từng cảnh báo nếu có.
3. Chỉ đánh dấu true khi đã kiểm từng điều kiện. claims đúng dữ kiện và không suy diễn, natural tự nhiên đúng vai, useful có giá trị thực, distinct hai bài khác góc, link đúng nguồn đã mở, visual ảnh đúng bài và riêng tư. Chỉ có ảnh thì ghi rõ lý do không có link và kiểm nguồn ảnh. pending ghi riêng quyền đăng, quyền sử dụng và lịch sử trùng còn thiếu. Ảnh chưa rõ quyền chỉ để xem xét nội bộ. Không tự công khai.
4. Chạy lại không có --init, lưu kết quả cùng revision. Chỉ trả bản hoàn chỉnh khi mã 0, tổng và nhận xét đủ hai kênh. Mã 2 thì tự sửa và chạy lại, nếu vướng dữ kiện báo rõ phần thiếu. Không lấy tổng cao bù lỗi chặn. Mỗi kênh phải đạt ít nhất 95/100, facts 20/20, voice 19/20, seo 13/15, aeo 8/10, geo 8/10 và không còn lỗi chặn. Không lấy trung bình hai kênh. Ngưỡng giống nhau 85% là cảnh báo chặn bản sao gần trùng, không phải điểm đậu. Đọc thủ công cả bình luận và các câu chưa bị máy phát hiện.
5. Đối chiếu bản xem trước và gói xuất với bài, bình luận, ảnh đã chấm. Báo điểm và hạn chế ngoài caption, không in phiếu vào bài. Kết quả chỉ cho phép trình duyệt nội bộ. Không thay duyệt của chủ kênh.
