# SEO Social • Auto365

Skill soạn bài Facebook Page và Group từ hồ sơ xe thực tế tại Auto365. Mỗi kênh có nội dung, bình luận đầu tiên và album riêng. Bộ kiểm tra chạy ngoại tuyến và không tự đăng bài.

Repo công khai này đặt [SKILL.md](SKILL.md) ở thư mục gốc. Gói đã có Writer V2.3 ngày 14/11/2026, chuẩn Content và HTML, Grading Spec 133 điều khoản, mẫu brief, mẫu bàn giao và các script Python. Không cần cài Writer riêng.

## Cài trên máy mới

Cần Git và Python 3.9 trở lên. Các script chỉ dùng thư viện chuẩn Python. Có thể clone qua HTTPS mà không cần đăng nhập GitHub. Chọn một lệnh PowerShell theo ứng dụng đang dùng. Nếu thư mục đích đã tồn tại, kiểm tra bản hiện có trước khi cài.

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

Mở PowerShell trong thư mục vừa clone và chạy các lệnh sau để kiểm tra chuẩn Writer, thư viện mô-đun và bộ chấm Social. Trên Windows có thể thay `python` bằng `py -3`.

```powershell
python scripts/review.py --rules C1 U1
python scripts/modules.py
python scripts/test_social.py
```

Ví dụ yêu cầu cho Codex hoặc Claude Code

> Dùng seo-social tìm một ca đèn mới tại Xe thực tế Auto365. Soạn riêng cho Page Auto365 Trụ Sở Chính và Group Cộng Đồng Độ Đèn, kèm bình luận, ảnh và phần cần xác minh. Chỉ soạn nháp.

Đọc [quy trình](SKILL.md) và [phiếu theo kênh](references/review.md). Tệp HTML tĩnh chỉ giúp thu thập bằng chứng. Phiếu khởi tạo chưa có điểm, cần kiểm nội dung và ảnh thực tế. Lưu hồ sơ ca xe bên ngoài repo. Cài đặt không tự tạo lịch hay đăng Facebook. Khi đăng cần phiên trình duyệt có quyền và phê duyệt cụ thể.

## Máy đã clone bản Standalone

Trong thư mục clone cũ, nếu chưa có chỉnh sửa riêng, chuyển sang repo chung rồi cập nhật.

```sh
git remote set-url origin https://github.com/dinhsang1302/seo-social.git
git pull --ff-only origin main
```

## Tự kiểm Social 1.4

Chọn [mẫu](references/voice-library.md) và đọc [phản hồi](references/voice-feedback.md) trước khi viết. Thực hiện [phiếu tự kiểm](references/social-score.md) cho từng kênh. Mỗi bản cần 95/100 cùng các mức tối thiểu theo nhóm. Tối đa 3 vòng tự sửa. Lập kế hoạch SEO riêng từng kênh trước khi viết. Chạy --init, nhập seo_plan, chấm riêng giọng từng kênh từ 19/20 và chạy --voice trước khi điền bảy nhóm còn lại, gồm 6 tiêu chí SEO cộng đúng 15 điểm tối đa. Phiếu cũ cần chấm lại trên revision mới, giữ lịch sử. Điểm do người biên tập hoặc AI tự chấm. Script kiểm tra hồ sơ, các điều kiện chặn và phép cộng. Kết quả “ĐỦ TRÌNH DUYỆT” chưa xác nhận độc lập chất lượng nội dung, độ chính xác của thông số hay quyền đăng.

Mỗi kênh cần ít nhất một ảnh. Có thể dùng chung ảnh giữa Page và Group. Trong từng album, không lặp ID hoặc nội dung tệp. Bài đèn cần cả ảnh cos và pha riêng biệt của cùng xe trên mỗi kênh. Cờ lighting, ngành đã khai báo hoặc cụm từ về đèn trong nội dung và bình luận có thể kích hoạt kiểm tra cos và pha cho cả hai kênh. Nhận diện theo từ khóa vẫn có thể nhầm hoặc bỏ sót. Script kiểm tra tệp và mã SHA-256. Người duyệt vẫn cần mở ảnh để xác nhận nội dung, quyền sử dụng và thông tin riêng tư.

## Thư viện hướng dẫn

Đã tích hợp [11 mô-đun](references/modules/README.md) dưới dạng hướng dẫn và tài liệu tham chiếu. Chỉ cần gọi seo-social. Không cần cài thêm từng skill. Không có bộ crawler hay dịch vụ phân tích ngoài đi kèm.

```sh
python scripts/modules.py
python scripts/modules.py seo-images copywriting
python scripts/cases.py trang1.html --lighting
```

Lệnh cuối đọc HTML đã lưu của mục Xe thực tế, lọc theo ngành và xếp mới nhất trước. Ngày có thể ở dạng DD/MM/YYYY hoặc YYYY-MM-DD, có hoặc không có giờ HH:MM. Ca thiếu ngày hoặc sai định dạng được liệt kê trong skipped. Nếu không đọc được ca nào, script báo lỗi. Kiểm tra nguồn trực tiếp trước khi đề xuất.
