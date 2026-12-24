# SEO Social

Skill cho Claude: rà bài mới mục đèn trên auto365.vn, soạn bài page Facebook và bài group Cộng Đồng Độ Đèn chuẩn SEO/AEO/GEO, gửi Sang duyệt, rồi dùng Chrome đăng lên page và group sau khi Sang đồng ý.

## Skill làm gì
- Chọn 1 bài đèn mới trên auto365.vn (ưu tiên case xe thật có ảnh trước và sau), đối chiếu thông số trên x-light.vn.
- Soạn bài page công khai: dòng đầu là cụm khách hay tìm, câu thứ hai trả lời thẳng, thân bài chia mục, 4 đến 6 hashtag, link để ở comment đầu.
- Soạn bài group riêng, giọng chia sẻ cộng đồng, có lưu ý hữu ích và câu mời bình luận.
- Chờ Sang duyệt đúng nội dung rồi mới đăng; lịch tự động chỉ soạn, không đăng.

## Cấu trúc
```
seo-social/
  SKILL.md
```

## Cách cài
**Claude Code:** chép thư mục `seo-social` vào `~/.claude/skills/` (hoặc `.claude/skills/` trong dự án).

```
git clone https://github.com/dinhsang1302/seo-social.git
mkdir -p ~/.claude/skills && cp -r seo-social/seo-social ~/.claude/skills/
```

**Claude trên web/app:** nén thư mục `seo-social` thành file .zip, rồi tải lên ở phần Skills trong cài đặt của Claude.
