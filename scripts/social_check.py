"""Offline editorial gate. Never posts. Input is a revision directory."""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlsplit

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from humanize_check import check

DEPTH_KEYS = ('need','fit','benefit','use','closing')
RUBRIC = '2.0'
MAX = dict(facts=20, voice=20, seo=12, aeo=8, geo=8, need=8, experience=10, depth=6, images=8)
MINIMUM = dict(facts=20, voice=19, seo=11, aeo=7, geo=7)
SEO = dict(intent=2, vehicle_service=2, product=2, placement=2, website=2, hashtags=2)
PLAN = ('angle','industry','need','primary','secondary','tag_reason')
ANGLES = ('service','product','community')
PASS = 95
MAX_REWRITES = 3
GATES = ('claims', 'natural', 'useful', 'distinct', 'link', 'visual')
CHANNELS = ('page', 'group')


def need(test, msg):
    if not test:
        raise ValueError(msg)


def read(p):
    return p.read_text(encoding='utf-8-sig').strip()


def nonempty(x):
    return isinstance(x, str) and bool(x.strip())


VOICE = ('no_faq', 'no_script', 'no_web_summary', 'no_awkward_repeat', 'standalone_caption', 'complete_ending', 'technical_scope')

def mentions_cost(text):
    body = re.sub(r'https?://\S+', '', text, flags=re.I)
    return bool(re.search(
        r'\b(?:chi\s*phí|vat|thuế|báo\s*giá|bảng\s*giá|giá\s*bán|ưu đãi|khuyến mãi|bao nhiêu tiền|tiền công|phí lắp)\b'
        r'|(?<!đánh )\bgiá\b(?! (?:trị|đỡ|treo))|\d[\d., ]*\s*(?:đồng|triệu|nghìn|vnđ|vnd|đ|tr)\b|₫',
        body, re.I))


def handover_ending(text):
    body = re.sub(r'#\w+', '', text).strip()
    ending = re.split(r'[.!?…\n]+', body.rstrip('.!?…'))[-1]
    return bool(re.search(r'\b(?:nên|nhớ|đừng quên|hãy)\b.{0,45}\b(?:kiểm tra|xem|thử)\b.{0,45}\b(?:nhận xe|bàn giao)\b', ending, re.I))


def lighting_copy_issues(text, channel):
    """Catch common shortcuts. Reviewers still verify the owner's need and the benefit."""
    clean=' '.join(re.sub(r'https?://\S+', '', text.casefold()).split())
    notes,blocks=[],[]
    if re.search(r'\b(?:chưa|không) (?:có|được trang bị|trang bị) (?:sẵn )?(?:đèn|bi) gầm'
                 r'(?: nguyên bản)?[, ]+(?:nên|vì vậy|do đó|thế nên)\b[^.!?;]{0,65}'
                 r'\b(?:lắp|gắn|bổ sung|nâng cấp|trang bị)\b',clean):
        blocks.append('Nối giải pháp với nhu cầu sử dụng, không lấy thiếu trang bị làm lý do duy nhất')
    parts=re.findall(r'\b(?:(?:\d+|một|hai|ba|bốn|sáu|chín) (?:chip led|mắt trợ pha|nhân led)'
                     r'|flip chip|chóa phản xạ|(?:hình|dạng) (?:elip|ellipse)|\d+\s*lm)\b',clean)
    if parts:
        target=blocks if channel=='page' or len(parts)>1 else notes
        target.append('Rà chi tiết cấu tạo ('+', '.join(parts)+'). Ưu tiên thao tác và lợi ích khi lái xe')
    return notes,blocks


def scan_voice(text, channel='page'):
    clean = re.sub(r'https?://\S+|#\w+', '', text.lower())
    sentences = [re.findall(r'\w+', s) for s in re.split(r'[.!?…\n]+', clean)]
    sentences = [s for s in sentences if s]
    notes, blocks = lighting_copy_issues(text,channel)
    if re.search(r'\b(?:mặt|phần) đường'
                 r'(?: (?:ngay|phía|trước|sau|đầu|xe|hai|bên|gần|sát|giờ|đã|trở nên)){0,7}'
                 r' sáng (?:trắng|vàng)\b', ' '.join(clean.split())):
        blocks.append('Gắn màu với ánh sáng của đèn, diễn đạt riêng điều nhìn thấy khi lái xe')
    if re.search(r'\b(?:khi|lúc|qua|sau khi)\s+(?:thử(?: nghiệm)?|test|kiểm tra)\s+(?:tại|ở)\s+xưởng\b',clean):
        notes.append('Tách cơ chế vận hành đã xác nhận khỏi kết quả thử tại xưởng')
    words = Counter(w for s in sentences for w in s if len(w)>1)
    notes.extend(f'Từ lặp {n} lần: {w}' for w,n in words.items() if n>=5)
    pairs = Counter(' '.join(pair) for s in sentences for pair in zip(s,s[1:]))
    for pair,n in pairs.items():
        if n>=3:
            (blocks if n>=4 else notes).append(f'Cụm lặp {n} lần: {pair}')
    starts = Counter(' '.join(s[:2]) for s in sentences if len(s)>=2)
    notes.extend('Lặp mở câu: '+w for w,n in starts.items() if n>=2)
    if clean.count('?')>=2 or re.search(r'(?im)^\s*(faq|hỏi|đáp|trả lời nhanh|câu hỏi thường gặp)\s*[:：]',clean):
        blocks.append('Dạng FAQ hoặc nhiều câu hỏi')
    if len(re.findall(r'(?m)^\s*\d+[.)]\s+',clean))>=2:
        notes.append('Rà bố cục liệt kê kiểu bài web')
    if re.search(r'\b(?:ảnh|hình|tấm)(?:\s+ảnh)?\s+(?:đầu(?!\s+xe)(?:\s+tiên)?|cuối|thứ\s+\w+|số\s+\d+|\d+|bên\s+(?:trái|phải)|tiếp theo)\b',clean):
        blocks.append('Phụ thuộc thứ tự ảnh trong album')
    if re.search(r'\b(?:để ý|nhìn|xem|lướt|vuốt)\s+(?:kỹ\s+|qua\s+)?(?:tấm\s+)?(?:ảnh|hình)\b',clean):
        notes.append('Đọc lại khi ẩn album, tránh dẫn người xem qua từng ảnh')
    return notes, blocks


def hq_name_issue(page, text):
    if not re.search(r'auto365.*(?:trụ sở chính|trusochinh|tpthuduc)', page, re.I):
        return False
    body = re.sub(r'https?://\S+', '', text, flags=re.I)
    body = re.sub(r'#Auto365TruSoChinh\b|(?<![#\w])Auto365 Trụ Sở Chính\b', '', body)
    return bool(re.search(r'(?<!\w)auto365(?:\b|trusochinh\b)', body, re.I))


def image_id(value):
    return type(value) is int or nonempty(value)


def album_assets(meta):
    order = meta.get('order')
    need(isinstance(order, list) and len(order) == len(CHANNELS),
         'Cần hai album theo thứ tự Page, Group')
    for ch, ids in zip(CHANNELS, order):
        need(isinstance(ids, list) and ids, ch + ': album cần ít nhất một ảnh')
        need(all(image_id(key) for key in ids) and len(set(ids)) == len(ids),
             ch + ': ID ảnh không hợp lệ hoặc bị trùng')

    images = meta.get('images')
    need(isinstance(images, list) and images, 'Thiếu danh sách ảnh trong images')
    assets = {}
    for entry in images:
        need(isinstance(entry, dict) and image_id(entry.get('id')), 'ID ảnh không hợp lệ')
        key = entry['id']
        need(key not in assets, f'ID ảnh bị trùng trong images: {key}')
        assets[key] = entry
    return assets


def snapshot(folder, revision):
    need(re.fullmatch(r'[\w.-]+', revision), 'Revision không hợp lệ')
    manifest = folder / ('draft-' + revision + '.json')
    meta = json.loads(read(manifest))
    need(isinstance(meta, dict) and meta.get('revision') == revision, 'Sai revision')
    source = meta['source']
    comments = json.loads(read(folder/'comments.json'))
    need(isinstance(comments, list) and len(comments) == len(CHANNELS), 'Thiếu bình luận')
    assets = album_assets(meta)
    payload = [meta, comments]
    issues, warnings, normalized = [], {}, []
    if source and (urlsplit(source).scheme != 'https' or not urlsplit(source).hostname):
        issues.append('URL nguồn không hợp lệ')
    for i, ch in enumerate(CHANNELS):
        file = folder/(ch+'.md')
        text = read(file)
        comment = comments[i]
        need(text and nonempty(meta[ch]) and isinstance(comment, str), 'Thiếu nội dung hoặc đích ' + ch)
        payload.append(text)
        normalized.append(' '.join(re.findall(r'\w+', text.lower())))
        if re.search(r'https?://|www\.', text, re.I):
            issues.append(ch + ': link trong thân')
        if re.findall(r'https?://\S+', comment, re.I) != ([source] if source else []):
            issues.append(ch + ': link bình luận không khớp')
        warnings[ch] = [h['ten'] for h in check(file)['nghi_van']]
        if ch == 'page' and any(hq_name_issue(meta[ch], part) for part in (text, comment)):
            issues.append('Page riêng: dùng Auto365 Trụ Sở Chính và #Auto365TruSoChinh hoặc lược tên')
        if mentions_cost(text+'\n'+comment):
            issues.append(ch+': bỏ giá, chi phí và VAT trong bài và bình luận')
        if handover_ending(text):
            issues.append(ch+': kết bài thành lời dặn nhận xe')
        notes, blocks = scan_voice(text+'\n'+comment,ch)
        warnings[ch].extend(notes)
        issues.extend(ch+': '+b for b in blocks)
        if ch == 'page' and re.search(r'\b(bên em|nếu anh|anh gửi em)\b', text+'\n'+comment, re.I):
            issues.append('Page dùng giọng inbox')
        if re.search(r'\bmình\b',text+'\n'+comment,re.I) and re.search(r'\bcác bác\b',text+'\n'+comment,re.I):
            issues.append(ch + ': xưng mình và gọi các bác')
        ids = meta['order'][i]
        seen = set()
        for key in ids:
            need(key in assets, f'{ch}: thiếu ID ảnh {key} trong images')
            a = assets[key]
            path = a.get('file', str(key)+'.webp')
            need(nonempty(path) and not Path(path).anchor, ch + ': cần đường dẫn ảnh tương đối')
            img = (folder/path).resolve()
            need(folder.resolve() in img.parents, 'Ảnh ngoài thư mục revision')
            need(img.is_file(), f'{ch}: thiếu tệp ảnh {path}')
            data = img.read_bytes()
            need(data, f'{ch}: tệp ảnh rỗng {path}')
            digest = hashlib.sha256(data).hexdigest()
            need(a.get('hash') == digest, 'Sai ảnh ' + path)
            need(digest not in seen, f'{ch}: trùng nội dung ảnh {path}')
            seen.add(digest)
            payload.append(digest)
    if SequenceMatcher(None,*normalized,autojunk=False).ratio() >= .85:
        issues.append('Hai caption quá giống nhau, cần biên tập riêng')
    sig = hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    return sig, issues, warnings


def lighting_content(text):
    # Strong product/service terms only. A passing reference to a dashboard light is not a lighting job.
    body = re.sub(r'https?://\S+', '', text, flags=re.I)
    return bool(re.search(
        r'\b(?:bi\s*(?:gầm|led|laser|xenon)|đèn\s*(?:gầm|cos|pha|chiếu gần|chiếu xa)'
        r'|(?:độ|lắp|nâng cấp)\s+(?:thêm\s+)?đèn|nâng cấp ánh sáng)\b'
        r'|#(?:lapbigam|doden|nangcapden|biled|bigam)', body, re.I))


def lighting_issues(images, text, kelvin):
    errors=[]
    beams={k:{a['hash'] for a in images if a.get('beam')==k} for k in ('cos','pha')}
    if not all(beams.values()) or beams['cos'] & beams['pha']:
        errors.append('Album đèn cần hai ảnh khác nhau, một cos và một pha đúng ca')
    if not isinstance(kelvin,list) or any(type(v) is not int or v<=0 for v in kelvin):
        errors.append('Thiếu danh sách nhiệt màu đã xác minh của xe')
    else:
        values={int(n) for n in re.findall(r'(?<!\d)(\d{3,5})\s*°?\s*[kK]\b',text)}
        if values-set(kelvin):
            errors.append('Nhiệt màu ngoài cấu hình đã xác minh')
    return errors


def combo_ok(review, text):
    return (isinstance(review, dict) and review.get('verified') is True
            and nonempty(review.get('evidence')) and nonempty(review.get('quote'))
            and review['quote'].strip() in text)


def evaluate(folder, revision, init=False, voice=False):
    sig, issues, warnings = snapshot(folder, revision)
    path = folder/'social-review.json'
    result = dict(rubric=RUBRIC, stage="writer", revision=revision, fingerprint=sig, issues=issues, warnings=warnings, publish=False)
    if init:
        form = dict(rubric=RUBRIC, revision=revision, fingerprint=sig, reviewer='', pending=[], rewrites=[],
                    channels={k:dict(scores={n:[None,''] for n in MAX},
                    depth_detail=dict.fromkeys(DEPTH_KEYS),
                    combo_review=dict(quote='', evidence='', verified=None),
                    seo_plan=dict.fromkeys(PLAN,''), seo_detail={n:[None,''] for n in SEO},
                    voice_checks=dict.fromkeys(VOICE), gates=dict.fromkeys(GATES), samples=[], lesson='', readback='', warning_review='') for k in CHANNELS})
        with path.open('x',encoding='utf8') as f:
            json.dump(form,f,ensure_ascii=False,indent=2)
        return dict(result,status='CHƯA CHẤM')
    form = json.loads(read(path))
    need(form.get('rubric')==RUBRIC, 'Cần phiếu Social 2.0 mới')
    need(form['revision']==revision and form['fingerprint']==sig, 'Dữ liệu đổi sau khi lập phiếu. Tạo revision mới.')
    need(nonempty(form['reviewer']) and isinstance(form['pending'],list), 'Thiếu người tự kiểm hoặc ghi chú')
    history = form.get('rewrites')
    need(isinstance(history,list) and all(nonempty(x) for x in history), 'Thiếu lịch sử tự sửa')
    need(len(history)<=MAX_REWRITES, 'Đã vượt 3 vòng tự sửa, cần người duyệt')
    library = read(Path(__file__).resolve().parents[1]/'references/voice-library.md')
    available = set(re.findall(r'^### ([PG][0-9]+) ', library, re.M))
    result.update(rewrites=len(history), minimum=MINIMUM, pass_total=PASS)
    meta=json.loads(read(folder/('draft-'+revision+'.json')))
    comments=json.loads(read(folder/'comments.json'))
    stamp = folder/'voice-pass.json'
    record = dict(fingerprint=sig, rubric=result['rubric'])
    copies = {ch:read(folder/(ch+'.md'))+'\n'+comments[i] for i,ch in enumerate(CHANNELS)}
    lighting = meta.get('lighting') or any(lighting_content(text) for text in copies.values())
    for ch in CHANNELS:
        plan = form['channels'][ch].get('seo_plan')
        need(isinstance(plan, dict), ch + ': thiếu kế hoạch SEO 2.0')
        if re.search(r'\b(đèn|bi gầm|bi led|lighting|tăng sáng|ánh sáng)\b', str(plan.get('industry','')), re.I):
            lighting = True
    for ch in CHANNELS:
        item=form['channels'][ch]
        plan=item.get('seo_plan',{})
        need(isinstance(plan,dict) and all(nonempty(plan.get(k)) for k in PLAN)
             and plan['angle'] in ANGLES, ch+': thiếu kế hoạch SEO 2.0 hoặc sai tuyến bài')
        if lighting:
            i=CHANNELS.index(ch)
            selected=[a for a in meta['images'] if a['id'] in meta['order'][i]]
            issues.extend(ch+': '+x for x in lighting_issues(selected,copies[ch],meta.get('verified_kelvin')))
        detail=item.get('seo_detail',{})
        need(isinstance(detail,dict) and set(detail)==set(SEO),ch+': cần đủ 6 tiêu chí SEO')
        if voice:
            need(all(v[0] is None for v in detail.values()),ch+': chấm giọng trước điểm SEO chi tiết')
        score,note=item['scores']['voice']
        checks=item.get('voice_checks',{})
        if type(score) is not int or not MINIMUM['voice']<=score<=MAX['voice'] or not nonempty(note):
            issues.append(f'{ch}: voice {score}, cần 19–20 và căn cứ')
        for key in VOICE:
            if checks.get(key) is not True:
                issues.append(ch+': '+key+' chưa đạt')
        if item['gates']['natural'] is not True or not nonempty(item['readback']):
            issues.append(ch+': chưa đạt đọc lại tự nhiên')
        if warnings[ch] and not nonempty(item['warning_review']):
            issues.append(ch+': chưa giải thích cảnh báo')
        record[ch]=dict(plan=plan, score=item['scores']['voice'], checks=checks, readback=item['readback'],
                        warnings=item['warning_review'])
    if issues:
        return dict(result,status='DỪNG TỰ SỬA' if len(history)==MAX_REWRITES else 'CẦN SỬA')
    if voice:
        need(all(v[0] is None for c in form['channels'].values() for k,v in c['scores'].items() if k!='voice'),
             'Chấm riêng giọng trước các tiêu chí khác')
        stamp.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
        return dict(result,status='ĐẠT GIỌNG')
    need(stamp.exists() and json.loads(read(stamp))==record,'Cần chạy --voice trước khi cộng điểm')
    products=meta.get('combo_products', [])
    need(isinstance(products,list) and all(nonempty(x) for x in products)
         and len(set(x.strip().casefold() for x in products))==len(products),
         'Sai danh sách combo_products')
    totals = {}
    result['seo'] = {}
    for ch in CHANNELS:
        item=form['channels'][ch]
        if len(products)>=2 and not combo_ok(item.get('combo_review'),read(folder/(ch+'.md'))):
            issues.append(ch+': thiếu đoạn trải nghiệm combo đã kiểm và căn cứ')
        refs = item.get('samples')
        need(isinstance(refs,list) and 3<=len(refs)<=5 and
             all(nonempty(x) and x in available and x.startswith(ch[0].upper()) for x in refs)
             and len(set(refs))==len(refs) and nonempty(item.get('lesson')),
             ch+': cần 3–5 mẫu khác nhau đúng kênh và nhận xét')
        scores=item['scores']
        need(set(scores)==set(MAX) and set(item['gates'])==set(GATES),'Sai bộ tiêu chí')
        need(nonempty(item['readback']), 'Chưa đọc lại ' + ch)
        if warnings[ch]:
            need(nonempty(item['warning_review']), 'Chưa xử lý cảnh báo ' + ch)
        for name,cap in MAX.items():
            points,note=scores[name]
            need(type(points) is int and 0<=points<=cap and nonempty(note), ch+': thiếu điểm/căn cứ '+name)
            if points < MINIMUM.get(name,1):
                issues.append(f'{ch}: {name} {points} < {MINIMUM.get(name,1)}')
        detail=item['seo_detail']
        for metric,limit in SEO.items():
            pts,reason=detail[metric]
            need(type(pts) is int and 0<=pts<=limit and nonempty(reason),
                 f'{ch}: sai điểm hoặc thiếu căn cứ SEO {metric}')
        subtotal=sum(detail[k][0] for k in SEO)
        need(scores['seo'][0]==subtotal, f'{ch}: điểm SEO phải bằng tổng 6 mục ({subtotal})')
        result['seo'][ch]=dict(total=subtotal, breakdown={k:detail[k][0] for k in SEO})
        totals[ch]=sum(x[0] for x in scores.values())
        if totals[ch] < PASS:
            issues.append(f'{ch}: tổng {totals[ch]} < {PASS}')
        for key in GATES:
            if item['gates'][key] is not True:
                issues.append(ch+': '+key+' chưa đạt')
    status = 'ĐỦ TRÌNH DUYỆT'
    if issues:
        status = 'DỪNG TỰ SỬA' if len(history)==MAX_REWRITES else 'CẦN SỬA'
    return dict(result,totals=totals,pending=form['pending'],status=status)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('revision')
    p.add_argument('--init',action='store_true')
    p.add_argument('--voice',action='store_true')
    a=p.parse_args()
    try:
        result=evaluate(a.folder,a.revision,a.init,a.voice)
    except (OSError,KeyError,ValueError,TypeError,IndexError) as e:
        result=dict(status='CHƯA ĐỦ HỒ SƠ',error=str(e),publish=False)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result['status'] in ('ĐỦ TRÌNH DUYỆT','ĐẠT GIỌNG') else (1 if result['status']=='CHƯA CHẤM' else 2))
