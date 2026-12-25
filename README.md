# SEO Social • Auto365

Skill đặt ngay tại thư mục gốc. Gói riêng tư này có sẵn Writer V2.3 ngày 14/11/2026, chuẩn Content và HTML, Grading Spec 133 điều khoản, mẫu brief, mẫu bàn giao và hai script dùng thư viện chuẩn Python. Các liên kết tài liệu nội bộ đã được ẩn trong bản phân phối.

## Cài trên máy mới

Cần Git, quyền đọc repo và Python 3.9 trở lên để chạy script. Đăng nhập đúng tài khoản GitHub khi Git yêu cầu. Chọn một lệnh trong PowerShell theo ứng dụng đang dùng. Nếu đã có thư mục seo-social, kiểm tra bản hiện có trước khi cài.

**Codex**

```powershell
git clone https://github.com/dinhsang1302/seo-social.git "$HOME/.codex/skills/seo-social"
```

**Claude Code**

```powershell
git clone https://github.com/dinhsang1302/seo-social.git "$HOME/.claude/skills/seo-social"
```

Mở phiên mới sau khi cài. Cập nhật từ trong thư mục vừa clone bằng `git pull --ff-only`.

## Kiểm tra và sử dụng

Từ thư mục skill, chạy `python scripts/review.py --rules C1 U1` để kiểm tra SHA-256 của chuẩn và đọc hai điều khoản. Trên Windows có thể thay python bằng py -3. Không cần cài Writer riêng.

> Dùng seo-social tìm một ca đèn mới tại Xe thực tế Auto365. Soạn riêng cho Page Auto365 Trụ Sở Chính và Group Cộng Đồng Độ Đèn, kèm bình luận, ảnh và phần cần xác minh. Chỉ soạn nháp.

Đọc [quy trình](SKILL.md) và [phiếu theo kênh](references/review.md). Tệp HTML tĩnh chỉ giúp thu thập bằng chứng. Phiếu khởi tạo chưa có điểm, cần kiểm nội dung và ảnh thực tế. Lưu hồ sơ ca xe bên ngoài repo. Cài đặt không tự tạo lịch hay đăng Facebook. Khi đăng cần phiên trình duyệt có quyền và phê duyệt cụ thể.

## Máy đã clone bản Standalone

Trong thư mục clone cũ, nếu chưa có chỉnh sửa riêng, chuyển sang repo chung rồi cập nhật.

```sh
git remote set-url origin https://github.com/dinhsang1302/seo-social.git
git pull --ff-only origin main
```

## Tự kiểm Social 1.4

Chọn [mẫu](references/voice-library.md) và đọc [phản hồi](references/voice-feedback.md) trước khi viết. Thực hiện [phiếu tự kiểm](references/social-score.md) cho từng kênh. Mỗi bản cần 95/100 cùng các mức tối thiểu theo nhóm. Tối đa 3 vòng tự sửa. Lập kế hoạch SEO riêng từng kênh trước khi viết. Chạy --init, nhập seo_plan, chấm riêng giọng từng kênh từ 19/20 và chạy --voice trước khi điền bảy nhóm còn lại, gồm 6 tiêu chí SEO cộng đúng 15 điểm tối đa. Phiếu cũ cần chấm lại trên revision mới, giữ lịch sử. Không tự công khai.

## Thư viện hướng dẫn

Đã tích hợp [11 mô-đun](references/modules/README.md) dưới dạng hướng dẫn và tài liệu tham chiếu. Chỉ cần gọi seo-social. Không cần cài thêm từng skill. Không có bộ crawler hay dịch vụ phân tích ngoài đi kèm.

```sh
python scripts/modules.py
python scripts/modules.py seo-images copywriting
python scripts/cases.py trang1.html --lighting
```

Lệnh cuối đọc HTML đã lưu của mục Xe thực tế, lọc theo ngành và xếp mới nhất trước. Kiểm tra nguồn trực tiếp trước khi đề xuất.
