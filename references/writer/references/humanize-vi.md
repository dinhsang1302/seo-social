# Rà "văn AI" tiếng Việt (humanize-vi) v1.0 — 30/11/2026

Chuyển thể từ blader/humanizer (MIT, dựa trên Wikipedia "Signs of AI writing"), viết lại cho văn tiếng Việt ngành ô tô. Mục đích: bài đọc như người làm nghề viết, **không đổi dữ kiện, claim, số liệu, giới hạn, link, câu bắt buộc của chuẩn**. Không nhằm lách máy dò AI.

## Thứ tự ưu tiên
Chuẩn dự án (V2.2/V2.3, câu bắt buộc, câu cấm, mẫu bài) > file này. Câu giới hạn phạm vi, câu phân biệt "thay/bổ sung", ghi chú nguồn, khung CTA/FAQ của mẫu **không phải** văn AI, giữ nguyên.

## Cách chạy (bước rà cuối, sau khi viết xong, trước chấm điểm/build)
1. Chạy `python <gốc skill>/scripts/humanize_check.py <file.html|.md>` để lấy danh sách nghi vấn (chỉ là gợi ý, không chặn).
2. Đọc lại toàn bài theo 6 nhóm dưới. Nhóm A và mục 22–24 thấy một lần là sửa; mục ghi *(yếu)* chỉ sửa khi có thêm dấu hiệu khác gần đó.
3. Viết lại câu bị bắt bằng **dữ kiện của ca** (xe, đời, việc đã làm, số đo, giá, thời điểm). Không có dữ kiện thay thế thì xóa câu, đừng thay bằng câu sáo khác.
4. Chạy lại script, ghi 1 dòng kết quả vào hồ sơ QA ("humanize: x nghi vấn → y còn lại, lý do giữ").

## A. Dàn dựng thay vì nói thẳng
1. **Đối lập làm màu** — "Không chỉ là X, mà còn là Y", "Không phải X, mà là Y", "X không đơn thuần là…", "Đây không chỉ là…". Giữ khi nó loại một hiểu nhầm có thật (thay đèn hỏng ≠ nâng cấp; giá thiết bị ≠ giá lắp). Sai: "Bi gầm không chỉ là phụ kiện, mà là người bạn đồng hành." Đúng: "Bi gầm chiếu vùng gần đầu xe, bù cho đèn chính khi trời mưa."
2. **Câu chốt kêu, câu cụt gây ấn tượng** — cuối đoạn kiểu "Và đó chính là sự khác biệt.", "Đơn giản vậy thôi.", "An toàn là trên hết.", câu một-hai chữ đứng riêng. Xóa hoặc thay bằng dữ kiện.
3. **Triết lý suông** — "Ánh sáng là đôi mắt của chiếc xe", "Đầu tư cho an toàn là đầu tư cho chính mình".
4. **Rào trước khi vào ý** — "Hãy cùng tìm hiểu…", "Bạn có biết…?", "Câu trả lời sẽ khiến bạn bất ngờ", "Điều quan trọng nhất là…", "Thực tế thì sao?". Vào thẳng ý.
5. **Cãi với người vô hình** — bác bỏ phản đối chưa ai nêu ("Nhiều người nghĩ… nhưng thực ra…") khi không có nguồn cho thấy hiểu lầm đó phổ biến.

## B. Nhịp câu theo công thức
6. **Bộ ba ép** — "nhanh chóng, tiện lợi và tiết kiệm", "sang trọng, đẳng cấp, tinh tế". Giữ số ý thật có (1, 2 hay 4), không gom cho đủ ba.
7. **Mở câu lặp** — nhiều câu/đoạn liền nhau cùng mở bằng "Ngoài ra", "Bên cạnh đó", "Đặc biệt", "Không những thế", "Hơn nữa", "Với…".
8. **Gạch ngang dài làm keo nối** *(yếu)* — "—" chêm khắp nơi. Dùng dấu phẩy, dấu chấm, ngoặc đơn. Dấu "–" trong khoảng số (2019–2022) và tiêu đề mẫu thì giữ.
9. **Rào đón chồng** *(yếu)* — "có thể phần nào giúp cải thiện đáng kể", "về cơ bản gần như". Một mức đúng nguồn là đủ.
10. **Cặp từ ghép trang trí** *(yếu)* — "bền bỉ – ổn định", "sáng rõ – an toàn" liên tục.
11. **Bị động, mất chủ thể** *(yếu)* — "được thực hiện", "được tiến hành" chồng nhau. Nói ai làm: "Kỹ thuật viên tháo cản trước".

## C. Thổi phồng, mượn uy tín
12. **Từ AI hay dùng** — "hoàn hảo", "đỉnh cao", "vượt trội", "tối ưu", "đột phá", "bước ngoặt", "nâng tầm", "trải nghiệm tuyệt vời", "giải pháp toàn diện", "hành trình", "đồng hành", "chinh phục mọi cung đường", "không thể bỏ qua", "lựa chọn hàng đầu", "an tâm tuyệt đối", "mang lại", "đóng vai trò quan trọng", "góp phần", "khẳng định vị thế".
13. **Ý nghĩa thổi phồng** — "đánh dấu bước tiến", "tương lai đầy hứa hẹn", đoạn "Thách thức và triển vọng" kiểu khuôn.
14. **Liên hệ mơ hồ** — "gắn liền với", "liên quan đến" thay vì nói quan hệ cụ thể.
15. **Đuôi "giúp/góp phần…" rỗng** — "…, giúp nâng cao trải nghiệm lái", "…, góp phần đảm bảo an toàn". Thay bằng hệ quả đo được hoặc xóa.
16. **Ngôn ngữ bán hàng** — "lung linh", "ấn tượng mạnh", "thu hút mọi ánh nhìn", "đẳng cấp". Cũng là rủi ro claim vượt nguồn.
17. **Uy tín vay mượn** — "chuyên gia khuyên", "nhiều khách hàng đánh giá", "theo các nghiên cứu" không có nguồn cụ thể. Có nguồn thì ghi nguồn, không thì xóa.
18. **Né "là/có"** — "sở hữu", "được trang bị", "mang trong mình", "tự hào là". Thường "có"/"là" đủ.

## D. Định dạng theo thói quen
19. **In đậm trang trí** — in đậm cả cụm dài, mỗi câu một chỗ đậm. Nhãn đậm ở danh sách/khung mẫu thì theo mẫu.
20. **Tiêu đề trang trí** — emoji, mũi tên, dấu "!" trong H2/H3; tiêu đề kiểu "Bí quyết…", "Tất tần tật…" không đúng loại trang.
21. **Ngoặc kép cong lẫn thẳng** *(yếu)* — thống nhất một kiểu theo bài mẫu.

## E. Dấu vết chatbot và bản nháp
22. **Câu thừa chatbot** — "Hy vọng bài viết hữu ích", "Chúc bạn có lựa chọn phù hợp", "Nếu có thắc mắc đừng ngần ngại…" (CTA mẫu thì giữ).
23. **Câu né kiểu mô hình** — "theo thông tin mới nhất mà tôi có", "có vẻ như", "dường như" khi nguồn đã rõ.
24. **Lặp tiêu đề ở câu đầu** — H2 "Giá lắp bi gầm Santa Fe" rồi câu đầu "Giá lắp bi gầm Santa Fe là…". Vào số liệu luôn.
25. **Nói về bài thay vì về xe** — "Bài viết này sẽ…", "Trong phần tiếp theo…", "Bảng dưới đây so sánh…". Chú thích bảng/hình theo mẫu thì giữ.

## F. Viết sai người đọc
26. **Giảng lại điều người đọc biết** — định nghĩa "bi gầm là gì" trong bài case cho người đã tìm đúng xe; giải thích lặp cùng một ý ở mở bài, thân bài, FAQ.

## Không sửa
Trích dẫn, tên riêng, tên sản phẩm, câu chuẩn bắt buộc, câu giới hạn/miễn trừ, ghi chú nguồn và thời điểm, nhãn "Ảnh minh họa", CTA/FAQ địa chỉ theo mẫu, nội dung HTML/schema/alt kỹ thuật ngoài câu chữ.

## Tự hỏi cuối
- Che tên xe đi, câu này dùng nguyên cho bài khác được không? Được → viết lại bằng dữ kiện ca.
- Đọc to lên, thợ hoặc tư vấn viên có nói câu này với khách không? Không → sửa.
