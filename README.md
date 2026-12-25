# SEO Social 2.0 • Auto365

Skill soạn bài Facebook Page và Group từ hồ sơ xe thực tế tại Auto365. Mỗi kênh có nội dung, bình luận đầu tiên và album riêng. Bộ kiểm tra chạy ngoại tuyến và không tự đăng bài.

Repo công khai này đặt [SKILL.md](SKILL.md) ở thư mục gốc. Gói đã có Writer V2.3 ngày 14/11/2026, chuẩn Content và HTML, Grading Spec 133 điều khoản, mẫu brief, mẫu bàn giao và các script Python. Không cần cài Writer riêng.

**Nhánh thử nghiệm dev/social-2.0**. Bản ổn định 1.4 ở main và tag v1.4.0. Xem [quy trình, schema và lệnh 2.0](references/social2.md). Mọi hồ sơ vận hành ở ngoài repo. Ví dụ công khai đều là dữ liệu kiểm thử giả lập.

**Kiểm soát trước bàn giao**. Kiểm model, cấu hình xe, vai trò combo và bằng chứng từng câu trong cả bình luận. Phiếu tự khai chỉ là DECLARED_ONLY và không đủ bàn giao. Codex và Claude Code có thể điều phối reviewer riêng khi phiên hỗ trợ. Python chưa xác thực được phiên native. Standard cho phép điều phối viên trực tiếp nhận phản biện native trong context độc lập trên một ứng dụng. Strict yêu cầu chứng thực mạnh, hiện hỗ trợ phiếu người thật ký OpenSSH. Xem [quy trình và giới hạn](references/social2.md).

## Giao việc

> Dùng SEO Social tìm một ca nâng cấp đèn mới nhất trong mục Xe thực tế Auto365. Soạn riêng bài Page Auto365 Trụ Sở Chính và Group Cộng Đồng Độ Đèn, chọn ảnh, kiểm tra nguồn, phản biện độc lập, tự sửa và gửi anh bản cuối để duyệt.

Chọn Codex hoặc Claude Code. Mỗi ứng dụng tự điều phối các bước trên khi có quyền truy cập nguồn, vision và subagent riêng. Không cần mở ứng dụng còn lại. Điều phối viên quản lý hồ sơ, lệnh và mã tạm. Mặc định Standard. Nếu muốn Strict, yêu cầu ngay từ đầu. Hồ sơ trước bản RC cần tạo revision mới để khóa chế độ và phản biện lại. ZIP sau prepare có review-summary.md. Kiểm tra eligible trước khi trình duyệt.

## Cài trên máy mới

Cần Git, Python 3.11 trở lên, Pillow và jsonschema. Có thể clone qua HTTPS mà không cần đăng nhập GitHub. Chọn một lệnh PowerShell theo ứng dụng đang dùng. Nếu thư mục đích đã tồn tại, kiểm tra bản hiện có trước khi cài.

**Codex**

```powershell
git clone --branch dev/social-2.0 https://github.com/dinhsang1302/seo-social.git "$HOME/.agents/skills/seo-social"
```

Theo [tài liệu Codex](https://developers.openai.com/codex/skills/), dùng ~/.agents/skills cho tài khoản. Nếu bản cũ đã nhận ~/.codex/skills/seo-social, cập nhật tại đó, tránh cài trùng.

**Claude Code**

```powershell
git clone --branch dev/social-2.0 https://github.com/dinhsang1302/seo-social.git "$HOME/.claude/skills/seo-social"
```

Vào đúng thư mục vừa clone theo ứng dụng, tạo môi trường riêng rồi dùng Python của môi trường này cho mọi lệnh. Ví dụ trên Windows cho Codex, thay .agents bằng .claude nếu dùng Claude Code.

```powershell
Set-Location "$HOME/.agents/skills/seo-social"
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe scripts/test_social2.py -v
```

Trên macOS/Linux dùng python3 và .venv/bin/python. Chỉ bước cài thư viện cần tải gói. Dùng đường dẫn tới Python trong .venv thay cho python ở các lệnh bên dưới nếu chưa kích hoạt môi trường.

Mở phiên mới sau khi cài. Cập nhật từ trong thư mục vừa clone bằng `git pull --ff-only`.

## Kiểm tra và sử dụng

Mở PowerShell trong thư mục vừa clone và chạy các lệnh sau để kiểm tra chuẩn Writer, thư viện mô-đun và bộ chấm Social. Trên Windows có thể thay `python` bằng `py -3`.

```powershell
python scripts/review.py --rules C1 U1
python scripts/modules.py
python scripts/test_social.py
python scripts/test_social2.py -v
python scripts/test_hardening.py -v
python scripts/test_standalone.py -v
python scripts/test_release.py -v
python -m pip check
python scripts/check_links.py
```

Ví dụ yêu cầu cho Codex hoặc Claude Code

> Dùng seo-social tìm một ca đèn mới tại Xe thực tế Auto365. Soạn riêng cho Page Auto365 Trụ Sở Chính và Group Cộng Đồng Độ Đèn, kèm bình luận, ảnh và phần cần xác minh. Chỉ soạn nháp.

Đọc [quy trình](SKILL.md) và [phiếu theo kênh](references/review.md). Tệp HTML tĩnh chỉ giúp thu thập bằng chứng. Phiếu khởi tạo chưa có điểm, cần kiểm nội dung và ảnh thực tế. Lưu hồ sơ ca xe bên ngoài repo. Cài đặt không tự tạo lịch hay đăng Facebook. Khi đăng cần phiên trình duyệt có quyền và phê duyệt cụ thể.

## Chạy thử 2.0

Mỗi album Page và Group cần ảnh cos và pha riêng biệt, đúng xe và đúng ca lắp. Ảnh minh họa không cần EXIF hay biên bản chụp. Xem [cách kiểm cặp cos và pha](references/social2.md#đối-chiếu-ảnh-cos-và-pha).

```powershell
python scripts/route.py write lighting both
python examples/demo.py "$HOME/seo-social-demo"
python scripts/social2.py prepare "$HOME/seo-social-demo" T
python scripts/social2.py final "$HOME/seo-social-demo" T
```

Dùng thư mục mới. Mẫu cố ý thiếu căn cứ và dùng ảnh minh họa. Cả hai lệnh cuối phải dừng với mã 2 khi chưa có reviewer. Xem [hướng dẫn](references/social2.md) để chạy phản biện thật, kiểm claim, hình ảnh, lưu lịch sử, lập hồ sơ thương hiệu và đối chiếu chỉ số kinh doanh. Không đăng tự động. Điểm 95 mỗi kênh vẫn là điều kiện cần. Chỉ final mã 0 và phản biện độc lập thật mới đủ trình người duyệt.

GitHub Actions chạy kiểm thử Python trên dữ liệu giả lập. Benchmark AI phải chạy riêng và ghi rõ loại nhãn. Không đưa lịch sử, tài liệu nguồn riêng, ảnh, hồ sơ khách hàng hoặc kết quả thực vào Git.

## Phiếu Social 2.0 · 9 tiêu chí

Chọn [mẫu](references/voice-library.md) và đọc [phản hồi](references/voice-feedback.md) trước khi viết. Thực hiện [phiếu tự kiểm](references/social-score.md) cho từng kênh. Mỗi bản cần 95/100 cùng các mức tối thiểu theo nhóm. Tối đa 3 vòng tự sửa. Lập kế hoạch SEO riêng từng kênh trước khi viết. Chạy --init, nhập seo_plan, chấm riêng giọng từng kênh từ 19/20 và chạy --voice trước khi điền tám nhóm còn lại, gồm 6 tiêu chí SEO cộng đúng 12 điểm tối đa. Phiếu cũ cần chấm lại trên revision mới, giữ lịch sử. Writer và Reviewer chấm độc lập theo [phiếu 2.0](references/social-score.md). Nghiệm thu cộng điểm thấp hơn của từng tiêu chí. Ví dụ hai bên cùng chấm 97 nhưng trừ 3 điểm ở hai mục khác nhau thì điểm chốt là 94, chưa đạt. Phiếu 1.4 chỉ dùng đối chiếu lịch sử. Script kiểm tra hồ sơ, các điều kiện chặn và phép cộng. Kết quả “ĐỦ TRÌNH DUYỆT” chưa xác nhận độc lập chất lượng nội dung, độ chính xác của thông số hay quyền đăng.

Mỗi kênh cần ít nhất một ảnh. Có thể dùng chung ảnh giữa Page và Group. Trong từng album, không lặp ID hoặc nội dung tệp. Bài đèn cần cả ảnh cos và pha riêng biệt của cùng xe trên mỗi kênh. Cờ lighting, ngành đã khai báo hoặc cụm từ về đèn trong nội dung và bình luận có thể kích hoạt kiểm tra cos và pha cho cả hai kênh. Nhận diện theo từ khóa vẫn có thể nhầm hoặc bỏ sót. Script kiểm tra tệp và mã SHA-256. Người duyệt vẫn cần mở ảnh để xác nhận nội dung, quyền sử dụng và thông tin riêng tư.

## Thư viện hướng dẫn

Đã tích hợp [11 mô-đun](references/modules/README.md) dưới dạng hướng dẫn và tài liệu tham chiếu. Chỉ cần gọi seo-social. Không cần cài thêm từng skill. Không có bộ crawler hay dịch vụ phân tích ngoài đi kèm.

```sh
python scripts/modules.py
python scripts/modules.py seo-images copywriting
python scripts/cases.py trang1.html --lighting
```

Lệnh cuối đọc HTML đã lưu của mục Xe thực tế, lọc theo ngành và xếp mới nhất trước. Ngày có thể ở dạng DD/MM/YYYY hoặc YYYY-MM-DD, có hoặc không có giờ HH:MM. Ca thiếu ngày hoặc sai định dạng được liệt kê trong skipped. Nếu không đọc được ca nào, script báo lỗi. Kiểm tra nguồn trực tiếp trước khi đề xuất.
