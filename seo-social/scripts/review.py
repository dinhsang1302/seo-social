"""Extract source evidence and create an ungraded Writer V2.3 worksheet."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin

import os

def writer_root():
    configured = os.environ.get("AUTO365_WRITER_DIR")
    roots = [Path(configured)] if configured else [
        Path(__file__).resolve().parents[2] / "auto365-writer",
        Path.home()/".codex/skills/auto365-writer",
        Path.home()/".claude/skills/auto365-writer",
    ]
    for path in roots:
        if (path / "references/grading_spec_V2.3_2026-11-14.json").is_file():
            return path / "references"
    raise SystemExit("Thiếu Writer V2.3. Đặt AUTO365_WRITER_DIR tới thư mục auto365-writer. Giữ kết quả CX.")

ROOT = writer_root()
sys.stdout.reconfigure(encoding="utf-8")

def checked(name, digest):
    data = (ROOT / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit("Sai SHA-256: " + name)
    return data.decode("utf-8-sig")

class Evidence(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.url = url
        self.capture = None
        self.data = {key: [] for key in ("title","h1","canonical","robots","description","jsonld","image_candidates","shortcode_candidates")}
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        a = {k:v or "" for k,v in attrs}
        if tag == "div" and (self.depth or a.get("id") == "contents"):
            self.depth += 1
        if tag in ("title","h1") or (tag == "script" and a.get("type") == "application/ld+json"):
            self.capture = tag
            self.buf = []
        if tag == "link" and "canonical" in a.get("rel","").lower().split():
            self.data["canonical"].append(urljoin(self.url,a["href"]) if a.get("href") else None)
        name = a.get("name","").lower()
        if tag == "meta" and name in ("description","robots"):
            self.data[name].append(a.get("content"))
        if tag == "img" and self.depth :
            self.data["image_candidates"].append({k:a.get(k) for k in ("src","srcset","alt")})
        if tag == "footer":
            self.depth = 0

    def handle_data(self, text):
        if self.capture:
            self.buf.append(text)
        if self.depth and "ATTACH_PRODUCT_" in text and self.capture != "script":
            self.data["shortcode_candidates"].append(text[:200])

    def handle_endtag(self, tag):
        if tag == "div" and self.depth:
            self.depth -= 1
        if tag != self.capture:
            return
        text = "".join(self.buf).strip()
        self.capture = None
        if tag == "script":
            try:
                obj = json.loads(text)
                self.data["jsonld"].append({"parsed":True,"root_type":obj.get("@type") if isinstance(obj,dict) else "array/other"})
            except ValueError:
                self.data["jsonld"].append({"parsed":False})
        else:
            self.data[tag].append(text)

def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--policy",action="store_true")
    mode.add_argument("--rules",nargs="+")
    mode.add_argument("--html",type=Path)
    p.add_argument("--url")
    p.add_argument("--out",type=Path)
    a = p.parse_args()
    checked("Auto365_V2.3_2026-11-14.md","81fb8521fba2bb7d55de45019bccb47950c01343324a8f4ea2b4e6579608ed5d")
    spec = json.loads(checked("grading_spec_V2.3_2026-11-14.json","39354d30fefcc930720fe20cc1ad1144111b20e37824a117578085637ff00512"))
    rules = {r["id"]:r for r in spec["rules"]}
    if a.policy:
        result = {k:v for k,v in spec.items() if k not in ("version_change","rules")}
    elif a.rules:
        missing = set(a.rules)-rules.keys()
        if missing:
            p.error("Mã không có trong spec: "+str(missing))
        result = [rules[k] for k in a.rules]
    else:
        if not a.url:
            p.error("--html cần --url")
        raw = a.html.read_bytes()
        parser = Evidence(a.url)
        parser.feed(raw.decode("utf-8-sig"))
        parser.close()
        rows = []
        for k in spec["scoring"]["criteria"]:
            row = dict.fromkeys(spec["review_output_contract"]["per_criterion_result_fields"])
            row.update(criterion_id=k, status="CX", max_points=rules[k]["max_points"])
            rows.append(row)
        result = dict(standard_version=spec["content_standard_version"],url=a.url,
            sha256=hashlib.sha256(raw).hexdigest(),scope="HTML tĩnh, ảnh chỉ là ứng viên trong #contents. Chưa kiểm DOM, quyền ảnh hoặc hiệu suất.",
            evidence=parser.data,criteria=rows,total=None,
            stages={s["id"]:"CX" for s in spec["final_decision_logic"]["stages"]})
    data = json.dumps(result,ensure_ascii=False,indent=2)
    if a.out:
        with a.out.open("x",encoding="utf-8") as f:
            f.write(data)
    else:
        print(data)

if __name__ == "__main__":
    main()
