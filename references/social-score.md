# Phiếu tự kiểm Social 2.0

Đánh giá bản nháp riêng từng kênh. Không dùng thang web của Writer, không hứa thứ hạng hay tương tác. Người biên tập tự chấm từng nhóm bằng số nguyên kèm căn cứ cụ thể và lý do trừ. Điểm tối đa khi đáp ứng trọn phần áp dụng, nửa điểm tối đa khi thiếu ý quan trọng, 0 khi không đáp ứng. Chưa đủ căn cứ ghi null và không chốt tổng. Không tự điền điểm cho đủ. Không trừ hai lần cho một lỗi.

| Trường | Tối đa | Câu hỏi khi đọc lại |
|---|---:|---|
| facts | 20 | Xe, đời, phiên bản, vị trí, sản phẩm, cơ sở và kết quả khớp nguồn nào? |
| voice | 20 | Page đúng giọng Trụ Sở Chính? Group có chi tiết nghề, không giả khách, không kể ảnh theo số hay xưng hô gượng? |
| seo | 12 | Đúng ý định, tên xe và hạng mục dễ tìm, từ khóa tự nhiên? |
| aeo | 8 | Có thể trích ngay câu giải đáp thắc mắc mà không cần bấm link? Không ép đặt câu hỏi. |
| geo | 8 | Người đọc biết nguồn, phạm vi, bằng chứng và giới hạn áp dụng? Không chấm khả năng AI thực sự dẫn nguồn. |
| depth | 6 | Có lý do, thông tin giúp lựa chọn hoặc giải thích kỹ thuật vượt phần mô tả ảnh? |
| need | 8 | Bất tiện có cụ thể, đúng nhu cầu và phân biệt tình huống chung với lời chủ xe? |
| experience | 10 | Người đọc hiểu thêm điều gì hữu ích về sản phẩm khi dùng trên xe? Không tự cho điểm vì có link, lời khuyên, CTA hay hashtag. |
| images | 8 | Đã xem ảnh đúng ca, có vai trò, đúng thứ tự, phù hợp đoạn viết và không lộ thông tin riêng? |

Writer điền channels trong social-review.json, Reviewer điền grading trong independent.json theo cùng thang. Với mỗi kênh, cộng min(Writer, Reviewer) của từng nhóm trong 9 nhóm. Không so tổng trước, không cộng điểm phụ lần hai. Mọi điểm trừ phải ghi lý do cụ thể trong cặp [điểm, căn cứ]. Không có điểm tự động cho trường còn thiếu. Không dùng điểm tự kiểm để trình duyệt. Quy đổi sàn theo tỷ lệ cũ, làm tròn lên.

## Kế hoạch trước khi viết và 12 điểm SEO

Lập seo_plan cho từng kênh. Ghi angle (service, product hoặc community), industry (ngành), need (nhu cầu cụ thể), primary (truy vấn chính), secondary (truy vấn phụ hoặc chi tiết hỗ trợ), tag_reason (lý do chọn hoặc bỏ thẻ). Dùng lời người đọc. Không suy lượng tìm từ vài kết quả. Kế hoạch được lưu cùng lần duyệt giọng.

- Dịch vụ ưu tiên dòng xe và dịch vụ cụ thể ở phần mở nếu tự nhiên. Ví dụ lắp bi gầm cho VF 7, dán phim cách nhiệt cho VF 8, lắp camera 360 cho Fortuner. Chọn theo đúng hạng mục của xe.
- Sản phẩm ưu tiên quan hệ xe, sản phẩm và công dụng. Chỉ dùng đủ ba trong một câu khi dễ đọc. Không tự thêm mã hoặc đời.
- Cộng đồng có thể mở bằng hiện tượng thực tế, nối nhu cầu với xe và hạng mục khi giải thích. Không ép nhắc lại câu mở Page.
- Page có thể dùng tên cơ sở, xe, dịch vụ cụ thể, thêm hãng khi có ích. Group thường 0–2 thẻ. Đây là gợi ý biên tập. Không thưởng số lượng, không dùng hashtag thay nội dung. Tên thương hiệu của Page Trụ Sở Chính nếu gắn thẻ phải là #Auto365TruSoChinh.

Sau khi qua --voice mới điền seo_detail. Mỗi dòng là [điểm nguyên, căn cứ trích từ bài hoặc nguồn và lý do trừ]. Nhập tổng và nhận xét vào scores.seo. Script đối chiếu tổng, không cộng hai lần. Không cộng điểm chỉ vì khớp chuỗi.

| Trường | Tối đa | Căn cứ chấm |
|---|---:|---|
| intent | 2 | Đúng nhu cầu và trả lời đúng điều người đọc muốn biết theo tuyến. |
| vehicle_service | 2 | Nối tự nhiên xe với dịch vụ hoặc thao tác thực tế. Group có thể giải thích qua cấu hình. Không bắt đúng thứ tự hoặc ghép nguyên cụm. |
| product | 2 | Đúng SKU, phiên bản và vai trò. Không có SKU thì giải thích giới hạn và dùng hạng mục xác minh được. |
| placement | 2 | Ý chính dễ nhận ra sớm, tên sản phẩm đặt cạnh lời giải thích. Không ép mọi thứ vào câu đầu. |
| website | 2 | Xe, chi tiết và chủ đề khớp bài gốc. Nếu chỉ có ảnh, nêu rõ giới hạn và đối chiếu hồ sơ ảnh. |
| hashtags | 2 | Dùng đúng thẻ cho chủ đề, kênh và thương hiệu hoặc giải thích được vì sao bỏ. Không nhồi thẻ. |

Đủ điểm khi có căn cứ trọn vẹn. Thiếu một phần trừ theo mức ảnh hưởng, không chấm trùng cùng lỗi. Lỗi nhồi từ gây gượng phải sửa trước khi qua bước giọng. Không suy từ điểm sang thứ hạng hoặc lượt tiếp cận.

## Chấm riêng giọng trước khi tính tổng

Kiểm tra cả hai kênh và bình luận. Với fit, yêu cầu nối nhu cầu với quyết định nâng cấp. Với benefit và use, yêu cầu tác dụng cụ thể trong lúc dùng xe. Nếu chỉ có hiện trạng dẫn sang quyết định của xưởng hoặc cấu tạo thay cho trải nghiệm, cho mục tương ứng 0 và sửa trước khi cộng điểm. Không thưởng thêm cho số chip, hình dạng chóa hay công suất. Giữ tên mẫu, phiên bản, nhiệt màu và chế độ có ích. Với Group, giải thích lý do cần chi tiết kỹ thuật bị cảnh báo trong warning_review.

Kiểm tra trước khi cộng điểm. Mỗi kênh phải có experience.pain gắn với opening, claim_id và rubric.need. Nếu bỏ tên xe và trang bị mà vẫn chưa rõ bất tiện cụ thể trước nâng cấp, cho need = 0 và dừng. Không bù bằng điểm SEO, trải nghiệm sau lắp hoặc bình luận. Nhu cầu thẩm mỹ có thể là màu đèn cũ chưa hợp mắt khi có nguồn. Không bịa lỗi kỹ thuật.

Sau --init, nhập seo_plan đã chuẩn bị, điền reviewer, pending, rewrites, samples, lesson, readback, warning_review, gates.natural và scores.voice cho từng kênh. Giữ điểm khác ở null. Chỉ đánh dấu từng voice_checks khi đọc liền caption và bình luận thấy đạt.

- standalone_caption — ẩn album và đọc cả bình luận. Nêu trong readback điều người đọc vẫn hiểu khi đảo hoặc giảm ảnh. Chặn bài chỉ tả hình, phụ thuộc vị trí hay số lượng ảnh. Máy chỉ bắt được một số cụm từ.
- no_faq — không ghép hỏi đáp, mở và kết bằng câu hỏi tư vấn.
- technical_scope — đối chiếu từng mô tả kỹ thuật với chính xe và phiên bản. Khẳng định trực tiếp cách vận hành đã xác nhận. Ghi rõ căn cứ ở facts, phân biệt tính năng, phép đo và nhận xét người dùng. Không tự làm mạnh câu khi thiếu nguồn. Máy chỉ cảnh báo một số cách kể thử nghiệm, người biên tập phải kiểm nghĩa.
- complete_ending — mở, thân và kết cùng một trọng tâm. Đọc riêng đoạn kết và đối chiếu với thân. Không kết bằng lời dặn nhận xe, quảng cáo chung hay lặp ý. Trong readback nêu điều mới ở kết và điểm khác với kênh kia.
- no_script — không đọc như kịch bản chào hàng hay dạy khách chọn sản phẩm.
- no_web_summary — vào thẳng dịch vụ hoặc chi tiết kỹ thuật riêng của xe. Không kể chuyện, dẫn cảnh, hỏi mồi hoặc thu nhỏ các đề mục website.
- no_awkward_repeat — rà từ, cụm từ, cách mở câu, nhịp đoạn và ý lặp ngay cả khi đổi từ.

20 khi đọc trôi chảy, đúng kênh, không còn chỗ gượng. 19 khi còn một hạn chế nhỏ, ghi rõ ở câu nào. Từ 18 trở xuống nếu còn phải sửa nhịp, cách xưng hô hoặc ý lặp. Một mục false chặn dù điểm cao. Máy cảnh báo từ xuất hiện từ 5 lần, cụm hai từ 3 lần, mở câu trùng, danh sách đánh số. Giải thích từng cảnh báo trong warning_review. Máy chặn cụm hai từ từ 4 lần, hai dấu hỏi hoặc nhãn FAQ rõ ràng. Tính cả bình luận, loại URL và hashtag khỏi phép đếm. Máy không xác định được mọi câu gượng.

Chạy python scripts/social_check.py THU_MUC Rx --voice. Chỉ khi ĐẠT GIỌNG mới điền 8 điểm còn lại và hoàn tất các gates. Giữ voice-pass.json cạnh phiếu. Kiểm cuối đối chiếu chữ, ảnh và nhận xét giọng với lần đã chấm. Phiếu trước 2.0 cần lập lại ở revision mới, giữ lịch sử và tự đọc lại.

Kiểm cả caption và bình luận cho mọi kênh. Loại giá, chi phí, VAT và lời mời hỏi giá kể cả khi trang nguồn có giá trọn gói. Chấm giá trị sử dụng của sản phẩm, không yêu cầu nội dung bán hàng để đủ điểm experience.

## Kiểm nguồn sản phẩm trên xe

Mỗi lần viết, kiểm lại từng mã sản phẩm trên trang web. Lưu URL, mục nguồn, đặc tính và cách áp dụng trên chiếc xe vào hồ sơ. Trong điểm product, đối chiếu đặc tính với đúng sản phẩm và phiên bản. Trong facts, tách tính năng thiết kế khỏi kết quả đã đo trên xe. Đọc lại cả hai bài và bỏ phần tả phong cảnh thay cho hiệu quả sản phẩm.

## Bài combo

Với combo, khai báo combo_products là mảng tên sản phẩm khác nhau trong draft-Rx.json. Khi chấm sau bước giọng, mỗi kênh điền combo_review gồm quote (trích nguyên câu hoặc đoạn trong thân bài về trải nghiệm dùng chung), evidence (căn cứ và giới hạn) và verified (chỉ true sau khi tự kiểm). Máy đối chiếu đoạn trích và hồ sơ với combo đã khai báo. Người biên tập kiểm tra vai trò từng sản phẩm, lợi ích khi phối hợp và tình huống cụ thể. Thiếu thì sửa trước khi bàn giao. Ghi căn cứ trong depth, không cộng điểm mới. Không bắt bài một sản phẩm nêu lợi ích combo.

## Bài đèn

Ghi lighting=true trong manifest, đánh dấu beam là cos hoặc pha cho từng ảnh chiếu đường đã kiểm. Hai ảnh phải khác nhau, đúng xe và có mặt ở từng kênh. Đối chiếu đúng ca lắp và chùm sáng từng chế độ. Chấp nhận ảnh chiếu lên bảng tại xưởng. Ảnh chỉ thấy đèn bật trên xe chưa đủ. Không chấm điều kiện chụp hay EXIF. Với 4 ảnh, chọn thêm 2 ảnh xe hoặc chi tiết. Không thuật lại album trong bài.

Ghi verified_kelvin là danh sách số nguyên nhiệt màu được phép nêu cho ca này, để [] khi không nêu. Đối chiếu từng nhiệt màu với thiết bị trong facts, cả bài và bình luận. Máy kiểm danh sách, người biên tập kiểm đúng quan hệ thiết bị và thông số. Không suy số chế độ đổi màu từ phiên bản bán riêng, màu viền hoặc ảnh cos, pha. Không trộn nhiệt màu ca khác vào bài.

## Quy trình bắt buộc

1. Trong thư mục riêng của revision lưu page.md, group.md, comments.json dạng mảng hai chuỗi theo thứ tự Page, Group và draft-Rx.json. Thay Rx bằng revision. Manifest có revision, source (URL chuẩn hoặc chuỗi rỗng khi chỉ có ảnh), page, group (tên đích), order (hai mảng ID ảnh), images (mỗi mục gồm id, file tương đối, hash SHA-256). Khi bỏ trường file, script tìm ID.webp. Mỗi mảng trong order phải có ít nhất một ID thuộc images. ID là số nguyên hoặc chuỗi không trống, duy nhất trong images. Có thể dùng lại ảnh giữa hai kênh. Trong cùng album, mỗi ID và mỗi nội dung tệp chỉ xuất hiện một lần. Ảnh đã chọn phải nằm trong thư mục revision, có dữ liệu và khớp SHA-256. Lưu nguồn và hồ sơ ảnh theo review.md.
2. Chạy python scripts/social_check.py THU_MUC Rx --init. Mã 1 là mới lập phiếu, chưa được bàn giao. Không ghi đè phiếu. Sửa nội dung thì tạo revision mới. Ghi samples là 3–5 mã mẫu đúng kênh, lesson là điều học được. rewrites là danh sách chung, ban đầu rỗng. Mỗi vòng tự sửa thêm một dòng ghi revision trước, nguyên nhân và thay đổi, giữ toàn bộ lịch sử khi chuyển revision. Tối đa ba vòng sau bản đầu, không đếm lần kiểm thiếu hồ sơ. Hết lượt vẫn lỗi thì dừng, báo lý do. Không sửa điểm để vượt ngưỡng. Đọc nguồn, xem ảnh, đối chiếu cả hai bài và bình luận, điền social-review.json theo hai bước ở trên. reviewer ghi đúng vai trò tự kiểm. scores là từng cặp [điểm, căn cứ]. readback ghi ý chính, chỗ đã biên tập và khác biệt giữa hai kênh. warning_review giải thích từng cảnh báo nếu có.
3. Chỉ đánh dấu true khi đã kiểm từng điều kiện. claims đúng dữ kiện và không suy diễn, natural tự nhiên đúng vai, useful có giá trị thực, distinct hai bài khác góc, link đúng nguồn đã mở, visual ảnh đúng bài và riêng tư. Chỉ có ảnh thì ghi rõ lý do không có link và kiểm nguồn ảnh. pending ghi riêng quyền đăng, quyền sử dụng và lịch sử trùng còn thiếu. Ảnh chưa rõ quyền chỉ để xem xét nội bộ. Không tự công khai.
4. Lưu phiếu Writer trước khi đọc phiếu Reviewer. Phải qua phản biện độc lập và dùng python scripts/social2.py final THU_MUC Rx để kết luận. Lệnh social_check.py không cờ chỉ kiểm phiếu Writer 2.0. Chỉ trả bản hoàn chỉnh khi final có mã 0, tổng và nhận xét đủ hai kênh. Mã 2 thì tự sửa và chạy lại, nếu vướng dữ kiện báo rõ phần thiếu. Không lấy tổng cao bù lỗi chặn. Mỗi kênh phải đạt ít nhất 95/100, facts 20/20, voice 19/20, seo 11/12, aeo 7/8, geo 7/8 và không còn lỗi chặn. Không lấy trung bình hai kênh. Ngưỡng giống nhau 85% là cảnh báo chặn bản sao gần trùng, không phải điểm đậu. Đọc thủ công cả bình luận và các câu chưa bị máy phát hiện.
5. Đối chiếu bản xem trước và gói xuất với bài, bình luận, ảnh đã chấm. Giữ điểm và phản biện nội bộ trừ khi được hỏi. Báo giới hạn chặn duyệt ngoài caption. Kết quả chỉ cho phép trình duyệt nội bộ. Không thay duyệt của chủ kênh.

## Social 2.0 · Trải nghiệm sử dụng

Chấm trong experience 10 điểm, giữ tổng 100. 2 điểm cho vấn đề cụ thể cần cải thiện (nhu cầu chung có cơ sở hoặc mong muốn có nguồn của chủ xe, chỉ kể thiếu trang bị chưa đủ), 2 cho sự phù hợp của giải pháp, 2 cho đặc tính gắn công dụng, 2 cho tình huống sử dụng, 2 cho kết bài giải quyết nhu cầu mà không lặp. Nếu thiếu nhu cầu hoặc gán lời chủ xe khi không có nguồn, chặn cả bài dù đủ điểm. Ghi mã câu mở, thân và câu kết trong căn cứ depth. Reviewer độc lập kiểm experience từng kênh. Thiếu trải nghiệm ở thân hoặc kết, hay chỉ ghép lợi ích sáo rỗng, phải sửa dù tổng đạt 95. Áp dụng cả bài đơn và combo.

Điền depth_detail theo thứ tự need, fit, benefit, use, closing. Mỗi mục 0 nếu thiếu hoặc sai, 1 nếu có căn cứ nhưng còn hạn chế, 2 nếu rõ và đủ. Mục 0 chặn duyệt. Tổng phải bằng scores.experience. Reviewer độc lập gắn mã câu cho cả năm mục theo blind.md. Luôn kết bằng trải nghiệm sử dụng nối về nhu cầu ban đầu. Không kết bằng cách thử tại xưởng, hướng dẫn nhận xe hoặc CTA.
