# SEO Social Auto365

Skill cho Codex và Claude Code. Lấy ca xe từ [Xe thực tế tại Auto365](https://auto365.vn/tin-tuc/xe-thuc-te-tai-auto365), kiểm dữ kiện và ảnh, soạn riêng bài Page và Group cùng hai bình luận dẫn về website. Có thể dùng ảnh có nguồn khi chưa có bài. Video YouTube là tư liệu bổ sung khi khớp ca.

## Cài đặt

Chép toàn bộ thư mục [seo-social](seo-social/) vào `~/.codex/skills/` hoặc `~/.claude/skills/`. Giữ nguyên các thư mục con. Các script dùng Python 3 và thư viện chuẩn.

## Ví dụ

> Tìm một ca đèn mới trên Auto365. Soạn cho Page Auto365 Trụ Sở Chính và Group Cộng Đồng Độ Đèn. Gửi hai bản, hai bình luận, thứ tự ảnh và các điểm cần xác minh để tôi duyệt.

Mặc định chỉ chuẩn bị. Chỉ đăng đúng nội dung, ảnh và đích đã được duyệt. Cài skill không tự tạo lịch chạy.

## Kiểm tra theo Writer V2.3

Đọc [quy trình](seo-social/SKILL.md). Bộ chuẩn ngày 14/11/2026 gồm 133 điều khoản. Website có 12 tiêu chí và 5 giai đoạn kiểm. Page và Group dùng các tiêu chí phù hợp, không quy đổi thành điểm web.

Cài riêng auto365-writer V2.3 ngày 14/11/2026 cạnh seo-social hoặc đặt biến môi trường AUTO365_WRITER_DIR tới thư mục chứa SKILL.md của Writer. Repo không kèm tài liệu và Grading Spec nội bộ. Nếu thiếu Writer, chỉ soạn nháp và ghi chưa chấm.

Chạy từ thư mục gốc repo với HTML đã lưu và URL thực của bài.

```sh
python seo-social/scripts/review.py --policy
python seo-social/scripts/review.py --rules C1 S2 G2 U1
python seo-social/scripts/review.py --html article.html --url "https://auto365.vn/duong-dan-bai" --out review.json
```

Script đọc HTML tĩnh, liệt kê ảnh ứng viên trong `#contents` và tạo phiếu chưa chấm. Cần kiểm ảnh thật, DOM hiển thị và bằng chứng trước khi kết luận. Giữ hồ sơ từng ca ngoài thư mục skill.
