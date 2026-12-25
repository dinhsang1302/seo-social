"""Make every substantive sentence visible for independent semantic review."""
import re
from identity import norm
from social_check import need

# This lexicon triggers additional source checks. It cannot establish semantic truth.
FEATURES = {
    'chuyển màu': re.compile(r'\b(?:đổi|chuyển|điều chỉnh|thay đổi|chỉnh)\s+(?:nhiệt |sắc |nhiệt độ )?màu\b|'
                             r'\b(?:tự |tự động |sẽ )?(?:ngả|chuyển sang|đổi sang) (?:vàng|trắng)\b'),
    'bảo hành': re.compile(r'\bbảo hành\b'),
    'chống chói': re.compile(r'\b(?:chống|giảm|hạn chế) (?:lóa|chói)\b'),
    'tự động': re.compile(r'\btự động\b'),
}
QUALIFIERS = ('trọn đời','vĩnh viễn','tuyệt đối','giữ nguyên','tự động')
NEGATIVE = re.compile(r'\b(?:không|chưa|chẳng)(?: thể| có| hỗ trợ| tự động| tự)? $')


def facets(text):
    for clause in re.split(r'[,;.!?]|\b(?:nhưng|còn|và)\b',text.casefold()):
        part=norm(clause)
        for name,pattern in FEATURES.items():
            for hit in pattern.finditer(part):
                neg=bool(NEGATIVE.search(part[:hit.start()]))
                qualifiers={q for q in QUALIFIERS if q in part}
                if name=='chuyển màu':
                    if re.search('mưa|thời tiết',part):
                        qualifiers.add('weather')
                    if re.search(r'\btự\b',part):
                        qualifiers.add('automatic')
                yield name,neg,qualifiers


def verify_facets(sentence,linked,key):
    facts=[]
    for name,neg,quals in facets(sentence):
        matches=[cid for cid,c in linked.items() if any(
            n==name and negative==neg and quals<=attrs
            for n,negative,attrs in facets(c['quote']))]
        need(matches,key+': thiếu nguồn '+name+' đúng điều kiện hoặc phủ định')
        facts.append(dict(feature=name,negative=neg,qualifiers=sorted(quals),claim_ids=matches))
    return facts


def preference_question(sentence):
    return bool(sentence.endswith('?') and re.search(
        r'\b(?:thích|chọn|ưa|muốn)\b.*\b(?:kiểu|cách|loại|mẫu|phương án) nào\b',norm(sentence))
        and not re.search(r'\b(?:tự động|cảm biến|đồng bộ|tích hợp|công suất)\b',norm(sentence)))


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
                need(excluded and not list(facets(sentence)) and (not TECH.search(body) or
                     (excluded['kind']=='editorial' and preference_question(sentence))),
                     f'{key}: câu chưa có bằng chứng hoặc phân loại: {sentence}')
                used.add((loc,sentence))
            row=dict(id=key,text=sentence,claim_ids=list(linked))
            parts=verify_facets(sentence,linked,key)
            if parts:
                row['facets']=parts
            result.append(row)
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
        for part in s.get('facets',[]):
            need(refs.intersection(part['claim_ids']),key+': reviewer chưa xác nhận '+part['feature'])
        if not r['supported']:
            errors.append(key+' '+s['text']+' — '+r['reason'])
    return errors
