"""Read one or more saved Auto365 category pages, newest first."""
import argparse
import json
import sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

def parse_case_date(raw):
    for fmt in ('%d/%m/%Y %H:%M', '%d/%m/%Y', '%Y-%m-%d %H:%M', '%Y-%m-%d'):
        try:
            dt = datetime.strptime(raw.strip(), fmt)
        except ValueError:
            continue
        return dt.isoformat(timespec='minutes') if '%H' in fmt else dt.date().isoformat()
    return None


class Cases(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = {}
        self.skipped = []
        self.row = None
        self.field = None
        self.next_url = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get('class') or '').split()
        if tag == 'a':
            self.row = self.field = None
            url = urljoin('https://auto365.vn/tin-tuc/xe-thuc-te-tai-auto365', a.get('href') or '')
            if urlsplit(url).netloc != 'auto365.vn' or not url.startswith('https://auto365.vn/'):
                return
            if 'next' in (a.get('rel') or '').split():
                self.next_url = url
            if 'nr-case' in classes and a.get('href'):
                self.row = dict(url=url, service=a.get('data-dv'), category=a.get('data-loai'), title='', date='')
        elif self.row:
            if tag == 'time':
                self.field = 'date'
            if 'nr-case-work' in classes:
                self.field = 'title'

    def handle_data(self, data):
        if self.row and self.field:
            self.row[self.field] += data

    def handle_endtag(self, tag):
        if tag in ('span','time'):
            self.field = None
        if tag == 'a' and self.row:
            row = self.row
            self.row = self.field = None
            row['title'] = row['title'].strip()
            raw = row['date'].strip()
            row['date'] = parse_case_date(raw)
            if not row['date']:
                self.skipped.append(dict(url=row['url'], date=raw, reason='Thiếu hoặc sai ngày'))
                return
            if row['date'] > self.rows.get(row['url'], {}).get('date',''):
                self.rows[row['url']] = row

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser()
    p.add_argument('html', nargs='+', type=Path)
    p.add_argument('--lighting', action='store_true')
    args = p.parse_args()
    parser = Cases()
    for path in args.html:
        parser.next_url = None
        parser.feed(path.read_text(encoding='utf-8-sig'))
        parser.close()
    if not parser.rows and parser.skipped:
        p.error('Không có ca nào đọc được ngày: ' + json.dumps(parser.skipped, ensure_ascii=False))
    if not parser.rows:
        p.error('Không đọc được thẻ ca xe. Kiểm tra lại trang hoặc cấu trúc HTML.')
    rows = sorted(parser.rows.values(), key=lambda r:r['date'], reverse=True)
    if args.lighting:
        rows = [r for r in rows if r['service'] == 'Nâng cấp ánh sáng']
    print(json.dumps(dict(scanned=len(parser.rows), skipped=parser.skipped, next_url=parser.next_url, cases=rows), ensure_ascii=False, indent=2))
