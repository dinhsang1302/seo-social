"""Offline evidence and image checks. No network or model calls."""
import hashlib
from html.parser import HTMLParser
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from jsonschema import Draft202012Validator
from PIL import Image, ImageOps

from identity import catalogue
from coverage_map import sentence_map
from social_check import CHANNELS, album_assets, lighting_content, need, read, snapshot

ROOT = Path(__file__).resolve().parents[1]
TTL = 30


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode())


def load(path):
    return json.loads(read(path))


def validate(name, data):
    schema = load(ROOT/'schemas'/(name+'.json'))
    err = next(Draft202012Validator(schema).iter_errors(data), None)
    if err:
        raise ValueError(f'{name} {err.json_path}: {err.message[:180]}')


def inside(folder, path):
    p = (folder/path).resolve()
    need(not Path(path).anchor and folder.resolve() in p.parents and p.is_file(),
         'Tệp không thuộc revision hoặc bị thiếu: '+path)
    return p


def numbers(text):
    # Ignore URL slugs, hashtags and model numbers embedded in words.
    clean = re.sub(r'https?://\S+|#\w+', lambda m: ' '*len(m[0]), text)
    return [(m.start(), m.end(), re.sub(r'\s+', '', m[0].lower()).replace(',', '.'))
            for m in re.finditer(r'(?<!\w)\d+(?:[.,]\d+)?(?:\s*(?:°?\s*k|kelvin|lux|lm|mm|cm|km|kw|w|v|a|hz|mah|inch|m|%|°)(?!\w))?(?!\w)', clean, re.I)]


def facts(folder, meta, copies):
    data = load(folder/'claims.json')
    validate('claims', data)
    products = {(p['product'], p['version']) for p in data['products']}
    need(len(products) == len(data['products']), 'Trùng mã và phiên bản')
    sources = {}
    for s in data['sources']:
        url = s['url']
        need(urlsplit(url).hostname and url not in sources, 'Nguồn trùng hoặc sai URL')
        path = inside(folder, s['file'])
        need(path.suffix.lower()=='.txt', 'Dùng bản nguồn văn bản .txt riêng')
        raw = path.read_bytes()
        need(digest(raw) == s['sha256'], 'Nguồn đổi, cần xác minh lại '+url)
        captured = date.fromisoformat(s['captured'])
        need(0 <= (date.today()-captured).days <= TTL, 'Nguồn cũ hoặc ở tương lai '+url)
        sources[url] = (s, raw.decode('utf-8-sig'), captured)
    ids, used, covered, proof = set(), set(), {k:set() for k in copies}, []
    fitted = set()
    for c in data['claims']:
        key = c['id']
        need(key not in ids, 'Trùng Claim ID '+key)
        ids.add(key)
        if c['status'] != 'verified':
            need(not any(c['fact'] in text for text in copies.values()), 'Dữ kiện chưa xác minh '+key)
        if not c['uses']:
            continue
        need(c['status'] == 'verified', 'Chưa xác minh '+key)
        product = (c['product'], c['version'])
        need(product in products, 'Sai phiên bản '+key)
        used.add(product)
        s, body, captured = sources[c['url']]
        need(captured <= date.fromisoformat(c['verified_on']) <= date.today(), 'Sai ngày '+key)
        need(c['quote'] in body and c['kind'] == s['kind'], 'Sai trích dẫn hoặc loại nguồn '+key)
        if c['kind']=='vehicle':
            fitted.add(product)
        if c['kind'] in ('vehicle', 'measurement'):
            need(c['scope'] == data['case_id'], 'Sai ca '+key)
            if c['kind'] == 'vehicle' and meta['source']:
                need(c['url'] == meta['source'], 'Sai URL ca '+key)
        allowed = {n for _, _, n in numbers(c['quote'])}
        need(all(n in allowed for _, _, n in numbers(c['fact'])), 'Số ngoài nguồn '+key)
        for u in c['uses']:
            loc, excerpt = u['location'], u['excerpt']
            need(excerpt in copies[loc], 'Sai vị trí '+key)
            if c['kind'] == 'manufacturer':
                need(re.search(r'\b(theo hãng|theo nhà sản xuất|hãng công bố|hãng cho biết)\b', excerpt, re.I)
                     and not re.search('đo được|đo thực tế', excerpt, re.I), 'Phải ghi rõ lời hãng '+key)
            for match in re.finditer(re.escape(excerpt), copies[loc]):
                for start, end, n in numbers(copies[loc]):
                    if match.start() <= start and end <= match.end() and n in allowed:
                        covered[loc].add((start, end))
        proof.append({k:v for k,v in c.items() if k not in ('status','verified_on')})
    required = {(p['product'],p['version']) for p in data['products'] if p.get('role')!='comparison'}
    need(fitted == required, 'Thiếu nguồn cấu hình từng sản phẩm trên xe')
    need(used == products, 'Thiếu bằng chứng cho sản phẩm')
    for loc, text in copies.items():
        for start, end, n in numbers(text):
            need((start,end) in covered[loc], f'{loc}: thiếu bằng chứng cho {n}')
    return data, proof


class ImageSources(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base = base
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag=='img':
            for name, value in attrs:
                if name in ('src','data-src','data-original') and value:
                    self.urls.add(urljoin(self.base,value))


def photos(folder, meta):
    assets = album_assets(meta)
    result, decoded = [], {}
    source_urls = None
    if meta.get('image_source_html'):
        raw = inside(folder,meta['image_source_html']).read_bytes()
        need(meta['source'] and digest(raw)==meta['website_html'], 'Sai bản HTML ca xe')
        parser = ImageSources(meta['source'])
        parser.feed(raw.decode('utf-8-sig'))
        parser.close()
        source_urls = parser.urls
    for channel, ids in zip(CHANNELS, meta['order']):
        seen = set()
        for index, key in enumerate(ids, 1):
            a = assets[key]
            if key not in decoded:
                p = inside(folder, a.get('file', str(key)+'.webp'))
                with Image.open(p) as im:
                    fmt, size = im.format, im.size
                    need(fmt in ('PNG','JPEG','WEBP') and Image.registered_extensions().get(p.suffix.lower()) == fmt,
                         'Sai định dạng '+p.name)
                    need(min(size) >= 64 and size[0]*size[1] <= 40000000 and not im.is_animated,
                         'Ảnh động hoặc kích thước không phù hợp '+p.name)
                    need(list(size) == a.get('size', list(size)), 'Sai kích thước '+p.name)
                    im.verify()
                with Image.open(p) as im:
                    pixels = ImageOps.exif_transpose(im).convert('RGBA')
                    px = (pixels.size, digest(pixels.tobytes()))
                decoded[key] = px, dict(id=key, sha256=a['hash'], format=fmt, size=list(size))
                if source_urls is not None:
                    need(a.get('url') in source_urls, 'URL ảnh không có trong HTML ca xe '+str(key))
                    decoded[key][1].update(listed_in=meta['source'],image_url_hash=digest(a['url'].encode()))
            px, info = decoded[key]
            need(px not in seen, 'Trùng điểm ảnh '+channel)
            seen.add(px)
            result.append(dict(info, channel=channel, position=index))
    return result


def inspect_case(folder, revision):
    sig, issues, _ = snapshot(folder, revision)
    need(not issues, str(issues))
    meta = load(folder/f'draft-{revision}.json')
    copies = {ch:read(folder/(ch+'.md')) for ch in CHANNELS}
    copies.update(zip(('page_comment','group_comment'), load(folder/'comments.json')))
    data, proof = facts(folder, meta, copies)
    combo = catalogue(data,proof,meta,copies)
    lighting = bool(meta.get('lighting') or any(map(lighting_content, copies.values()))
                    or any(lighting_content(p['product']) for p in data['products'])
                    or any(a.get('beam') for a in meta['images']))
    packet = dict(revision=revision, case_id=data['case_id'], vehicle=data['vehicle'],
                  destinations={k:meta[k] for k in CHANNELS}, products=data['products'],
                  combo=combo, lighting=lighting,
                  sources=[dict(url=s['url'],sha256=s['sha256'],captured=s['captured']) for s in data['sources']],
                  copies=copies, claims=proof, albums=photos(folder, meta))
    packet['sentences'] = sentence_map(data,proof,copies)
    packet['token'] = fingerprint([sig, data, packet])
    return packet, meta, data['writer']
