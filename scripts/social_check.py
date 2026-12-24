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

MAX = dict(facts=20, voice=20, seo=15, aeo=10, geo=10, depth=10, action=5, images=10)
MINIMUM = dict(facts=20, voice=19, seo=13, aeo=8, geo=8)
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


VOICE = ('no_faq', 'no_script', 'no_web_summary', 'no_awkward_repeat')

def scan_voice(text):
    clean = re.sub(r'https?://\S+|#\w+', '', text.lower())
    sentences = [re.findall(r'\w+', s) for s in re.split(r'[.!?…\n]+', clean)]
    sentences = [s for s in sentences if s]
    notes, blocks = [], []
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
    return notes, blocks


def hq_name_issue(page, text):
    if not re.search(r'auto365.*(?:trụ sở chính|trusochinh|tpthuduc)', page, re.I):
        return False
    body = re.sub(r'https?://\S+', '', text, flags=re.I)
    body = re.sub(r'#Auto365TruSoChinh\b|(?<![#\w])Auto365 Trụ Sở Chính\b', '', body)
    return bool(re.search(r'(?<!\w)auto365(?:\b|trusochinh\b)', body, re.I))


def snapshot(folder, revision):
    need(re.fullmatch(r'[\w.-]+', revision), 'Revision không hợp lệ')
    manifest = folder / ('draft-' + revision + '.json')
    meta = json.loads(read(manifest))
    need(meta['revision'] == revision, 'Sai revision')
    source = meta['source']
    comments = json.loads(read(folder/'comments.json'))
    need(isinstance(comments, list) and len(comments) == len(meta['order']) == 2, 'Thiếu bài/album')
    assets = {a['id']: a for a in meta['images']}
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
        notes, blocks = scan_voice(text+'\n'+comment)
        warnings[ch].extend(notes)
        issues.extend(ch+': '+b for b in blocks)
        if ch == 'page' and re.search(r'\b(bên em|nếu anh|anh gửi em)\b', text+'\n'+comment, re.I):
            issues.append('Page dùng giọng inbox')
        if re.search(r'\bmình\b',text+'\n'+comment,re.I) and re.search(r'\bcác bác\b',text+'\n'+comment,re.I):
            issues.append(ch + ': xưng mình và gọi các bác')
        ids = meta['order'][i]
        need(isinstance(ids,list) and len(set(ids)) == len(ids), 'Sai hoặc trùng vị trí ảnh')
        for key in ids:
            a = assets[key]
            path = a.get('file', str(key)+'.webp')
            img = (folder/path).resolve()
            need(folder.resolve() in img.parents, 'Ảnh ngoài thư mục revision')
            digest = hashlib.sha256(img.read_bytes()).hexdigest()
            need(a['hash'] == digest, 'Sai ảnh ' + path)
            payload.append(digest)
    if SequenceMatcher(None,*normalized,autojunk=False).ratio() >= .85:
        issues.append('Hai caption quá giống nhau, cần biên tập riêng')
    sig = hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    return sig, issues, warnings


def evaluate(folder, revision, init=False, voice=False):
    sig, issues, warnings = snapshot(folder, revision)
    path = folder/'social-review.json'
    result = dict(revision=revision, fingerprint=sig, issues=issues, warnings=warnings, publish=False)
    if init:
        form = dict(revision=revision, fingerprint=sig, reviewer='', pending=[], rewrites=[],
                    channels={k:dict(scores={n:[None,''] for n in MAX},
                    voice_checks=dict.fromkeys(VOICE), gates=dict.fromkeys(GATES), samples=[], lesson='', readback='', warning_review='') for k in CHANNELS})
        with path.open('x',encoding='utf8') as f:
            json.dump(form,f,ensure_ascii=False,indent=2)
        return dict(result,status='CHƯA CHẤM')
    form = json.loads(read(path))
    need(form['revision']==revision and form['fingerprint']==sig, 'Dữ liệu đổi sau khi lập phiếu. Tạo revision mới.')
    need(nonempty(form['reviewer']) and isinstance(form['pending'],list), 'Thiếu người tự kiểm hoặc ghi chú')
    history = form.get('rewrites')
    need(isinstance(history,list) and all(nonempty(x) for x in history), 'Thiếu lịch sử tự sửa')
    need(len(history)<=MAX_REWRITES, 'Đã vượt 3 vòng tự sửa, cần người duyệt')
    library = read(Path(__file__).resolve().parents[1]/'references/voice-library.md')
    available = set(re.findall(r'^### ([PG][0-9]+) ', library, re.M))
    result.update(rubric='1.3', rewrites=len(history), minimum=MINIMUM, pass_total=PASS)
    stamp = folder/'voice-pass.json'
    record = dict(fingerprint=sig, rubric=result['rubric'])
    for ch in CHANNELS:
        item=form['channels'][ch]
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
        record[ch]=dict(score=item['scores']['voice'], checks=checks, readback=item['readback'],
                        warnings=item['warning_review'])
    if issues:
        return dict(result,status='DỪNG TỰ SỬA' if len(history)==MAX_REWRITES else 'CẦN SỬA')
    if voice:
        need(all(v[0] is None for c in form['channels'].values() for k,v in c['scores'].items() if k!='voice'),
             'Chấm riêng giọng trước các tiêu chí khác')
        stamp.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
        return dict(result,status='ĐẠT GIỌNG')
    need(stamp.exists() and json.loads(read(stamp))==record,'Cần chạy --voice trước khi cộng điểm')
    totals = {}
    for ch in CHANNELS:
        item=form['channels'][ch]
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
