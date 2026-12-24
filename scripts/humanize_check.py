#!/usr/bin/env python3
"""Rà nhanh dấu hiệu "văn AI" tiếng Việt theo references/humanize-vi.md.

Chỉ gợi ý, không chặn (luôn exit 0). Người viết đọc lại từng nghi vấn và quyết.
Dùng: python humanize_check.py bai.html [bai2.md ...] [--json]
"""
import html
import json
import re
import sys
from pathlib import Path

# (mã mục, tên, regex) — regex chạy trên văn bản thường, không phân biệt hoa thường
PATTERNS = [
    ("1", "Đối lập làm màu", r"không (chỉ|đơn thuần|đơn giản|phải)( là)?[^.!?]{0,80}?\b(mà|mà còn|mà là)\b|không chỉ dừng lại|đây không (chỉ|đơn thuần) là"),
    ("2", "Câu chốt kêu", r"(đó chính là|chính là điều|đơn giản vậy thôi|an toàn là trên hết|và đó là lý do|sự khác biệt nằm ở đây)"),
    ("3", "Triết lý suông", r"(đôi mắt của (chiếc )?xe|đầu tư cho an toàn|an toàn không bao giờ thừa|chi tiết nhỏ,? (tạo nên )?khác biệt lớn)"),
    ("4", "Rào trước khi vào ý", r"(hãy cùng (tìm hiểu|khám phá|điểm qua)|bạn có biết|câu trả lời (sẽ|có thể) khiến|điều quan trọng nhất là|thực tế thì sao|cùng .{0,20} tìm hiểu ngay)"),
    ("5", "Cãi với người vô hình", r"(nhiều người (vẫn )?(nghĩ|cho rằng|lầm tưởng)|không ít người (nghĩ|cho rằng))"),
    ("12", "Từ AI hay dùng", r"(hoàn hảo|đỉnh cao|vượt trội|tối ưu|đột phá|bước ngoặt|nâng tầm|trải nghiệm tuyệt vời|giải pháp toàn diện|hành trình|đồng hành|chinh phục mọi cung đường|không thể bỏ qua|lựa chọn hàng đầu|an tâm tuyệt đối|đóng vai trò (quan trọng|then chốt)|góp phần|khẳng định vị thế|mang lại)"),
    ("13", "Ý nghĩa thổi phồng", r"(đánh dấu (một )?bước|tương lai (đầy )?hứa hẹn|thách thức và triển vọng|kỷ nguyên mới)"),
    ("15", "Đuôi giúp/góp phần rỗng", r",\s*(giúp|góp phần|mang lại) (nâng cao|cải thiện|đảm bảo|tăng cường|tối ưu)"),
    ("16", "Ngôn ngữ bán hàng", r"(lung linh|ấn tượng mạnh|thu hút mọi ánh nhìn|đẳng cấp|sang trọng bậc nhất|cực kỳ|vô cùng|tuyệt đẹp|siêu (sáng|bền|đẹp))"),
    ("17", "Uy tín vay mượn", r"(chuyên gia (khuyên|cho rằng|khuyến cáo)|nhiều khách hàng đánh giá|theo (các|nhiều) nghiên cứu|được đông đảo)"),
    ("18", "Né là/có", r"(sở hữu|mang trong mình|tự hào là|tự hào mang)"),
    ("22", "Câu thừa chatbot", r"(hy vọng bài viết|chúc (bạn|anh chị|quý khách) (có|lựa chọn)|đừng ngần ngại|bài viết trên đây|cảm ơn (bạn )?đã (đọc|theo dõi))"),
    ("23", "Câu né kiểu mô hình", r"(theo thông tin (mới nhất )?mà tôi|có vẻ như|dường như|tôi không thể)"),
    ("25", "Nói về bài thay vì xe", r"(bài viết (này|dưới đây) (sẽ|giúp)|trong (phần|bài) (tiếp theo|này,? chúng (ta|tôi))|dưới đây là|như đã đề cập)"),
]

OPENERS = ["ngoài ra", "bên cạnh đó", "đặc biệt", "không những thế", "hơn nữa", "thêm vào đó", "với", "nhờ", "điều này"]


def to_text(raw: str, is_html: bool) -> str:
    if is_html:
        raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
        raw = re.sub(r"(?i)</(p|h[1-6]|li|tr|td|th|figcaption|div|br)\s*>|<br\s*/?>", "\n", raw)
        raw = re.sub(r"<[^>]+>", " ", raw)
        raw = html.unescape(raw)
    return raw


def sentences(text: str):
    for line in text.splitlines():
        line = re.sub(r"\s+", " ", line).strip()
        if not line:
            continue
        for s in re.split(r"(?<=[.!?…])\s+", line):
            if s.strip():
                yield s.strip()


def check(path: Path):
    raw = path.read_text(encoding="utf-8", errors="replace")
    is_html = path.suffix.lower() in (".html", ".htm")
    text = to_text(raw, is_html)
    sents = list(sentences(text))
    hits = []
    for code, name, rx in PATTERNS:
        r = re.compile(rx, re.IGNORECASE)
        for s in sents:
            m = r.search(s)
            if m:
                hits.append({"muc": code, "ten": name, "khop": m.group(0), "cau": s[:220]})
    # 7. mở câu lặp: cùng từ mở đầu trong 3 câu liên tiếp, hoặc từ nối dùng >=3 lần cả bài
    low = [s.lower() for s in sents]
    for op in OPENERS:
        n = sum(1 for s in low if s.startswith(op + " ") or s.startswith(op + ","))
        if n >= 3:
            hits.append({"muc": "7", "ten": "Mở câu lặp", "khop": op, "cau": f"mở câu bằng '{op}' {n} lần"})
    for i in range(len(low) - 2):
        w = [x.split(" ")[0].strip(",") for x in low[i:i + 3]]
        if len(w[0]) > 1 and w[0] == w[1] == w[2]:
            hits.append({"muc": "7", "ten": "Mở câu lặp", "khop": w[0], "cau": sents[i][:220]})
    # 8, 19, 20: mật độ
    words = max(1, len(re.findall(r"\w+", text)))
    em = text.count("—")
    if em and em / words * 1000 > 3:
        hits.append({"muc": "8", "ten": "Gạch ngang dài dày (yếu)", "khop": "—", "cau": f"{em} dấu — / {words} từ"})
    if is_html:
        strong = len(re.findall(r"(?i)<(strong|b)\b", raw))
        if strong / words * 1000 > 15:
            hits.append({"muc": "19", "ten": "In đậm dày", "khop": "<strong>", "cau": f"{strong} chỗ đậm / {words} từ"})
        for h in re.findall(r"(?is)<h[1-6][^>]*>(.*?)</h[1-6]>", raw):
            ht = re.sub(r"<[^>]+>", "", h)
            if re.search(r"[!←-⇿✀-➿\U0001F300-\U0001FAFF]", ht):
                hits.append({"muc": "20", "ten": "Tiêu đề trang trí", "khop": ht[:40], "cau": ht[:220]})
    return {"file": str(path), "so_tu": words, "nghi_van": hits}


def main(argv):
    as_json = "--json" in argv
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 0
    results = [check(f) for f in files]
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    for r in results:
        print(f"== {r['file']} ({r['so_tu']} từ): {len(r['nghi_van'])} nghi vấn")
        for h in r["nghi_van"]:
            print(f"  [{h['muc']}] {h['ten']} «{h['khop']}» → {h['cau']}")
    print("Chỉ là gợi ý: giữ câu giới hạn/câu chuẩn bắt buộc; sửa bằng dữ kiện ca (xem humanize-vi.md).")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
