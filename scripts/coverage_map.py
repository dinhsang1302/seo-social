"""Make every substantive sentence visible for independent semantic review."""
import re
from identity import norm
from social_check import need

# This lexicon triggers additional source checks. It cannot establish semantic truth.
COLOR = re.compile(r'\b(?:đổi|chuyển|điều chỉnh|thay đổi|chỉnh)\s+(?:nhiệt |sắc |nhiệt độ )?màu\b')
TECH = re.compile(r'\b(?:lắp|gá|pát|điện|chống|bật|tắt|chip|công suất|tự động|đồng bộ|'
                  r'đấu|thiết bị|điều khiển|tín hiệu|tích hợp|cảm biến|hỗ trợ|tương thích)\b')


def units(text):
    clean = re.sub(r'https?://\S+|#\w+',lambda m:' '*len(m[0]),text)
    for m in re.finditer(r'.+?(?:[.!?…]+(?=\s|$)|(?=\n|$))',clean):
        value=m[0].strip()
        if re.search(r'\w',value):
            start=m.start()+len(m[0])-len(m[0].lstrip())
            yield start,start+len(value),value


def sentence_map(data, proof, copies):
    result=[]
    exceptions=data.get('nonfactual',[])
    used=set()
    for loc,text in copies.items():
        spans=[]
        for c in proof:
            for u in c['uses']:
                if u['location']==loc:
                    spans.extend((m.start(),m.end(),c) for m in re.finditer(re.escape(u['excerpt']),text))
        for i,(start,end,sentence) in enumerate(units(text),1):
            key=f'{loc}.{i}'
            # A number, hashtag or noun in isolation cannot cover an entire sentence.
            linked={c['id']:c for a,b,c in spans if a<=start and b>=start+len(sentence.rstrip('.!?…'))}
            body=norm(sentence)
            if not linked:
                excluded=next((x for x in exceptions if x['location']==loc and x['text']==sentence),None)
                need(excluded and not TECH.search(body) and not COLOR.search(body),
                     f'{key}: câu chưa có bằng chứng hoặc phân loại: {sentence}')
                used.add((loc,sentence))
            quotes=[norm(c['quote']) for c in linked.values()]
            if COLOR.search(body):
                need(any(COLOR.search(q) and not re.search(r'\b(không|chưa)\b',q) and
                         (not re.search('thời tiết|trời mưa',body) or re.search('thời tiết|trời mưa',q))
                         for q in quotes),key+': thiếu nguồn chuyển màu')
            if 'tự động' in body:
                need(any('tự động' in q for q in quotes),key+': thiếu nguồn tự động')
            result.append(dict(id=key,text=sentence,claim_ids=list(linked)))
    need(len(used)==len(exceptions),'Phân loại ngoài nội dung')
    return result


def verify_scan(packet, report):
    expected={s['id']:s for s in packet['sentences']}
    scanned=report['coverage']
    need(set(scanned)==set(expected),'Phải kiểm từng câu trong cả hai caption và bình luận')
    errors=[]
    for key,s in expected.items():
        r=scanned[key]
        refs=set(r['claim_ids'])
        need(refs<=set(s['claim_ids']),key+': liên kết sai claim')
        if s['claim_ids'] and r['kind']!='technical':
            need(refs,key+': không thể bỏ qua nguồn bằng cách đổi loại câu')
        if r['kind']=='technical':
            need(refs,key+': thiếu claim kỹ thuật')
        if not r['supported']:
            errors.append(key+' '+s['text']+' — '+r['reason'])
    return errors
