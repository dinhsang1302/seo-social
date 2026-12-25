"""Make every substantive sentence visible for independent semantic review."""
import re
from identity import match, norm
from social_check import need

# This lexicon triggers additional source checks. It cannot establish semantic truth.
FEATURES = {
    'chuyển màu': re.compile(r'\b(?:đổi|chuyển|điều chỉnh|thay đổi|chỉnh)\s+(?:nhiệt |sắc |nhiệt độ )?màu\b|'
                             r'(?<!trắng )(?<!vàng )\b(?:tự |tự động |sẽ )?(?:ngả|chuyển sang|đổi sang) (?:vàng|trắng)\b'),
    'đổi sắc': re.compile(r'\b(?:đổi|chuyển) sắc\b(?! màu)'),
    'gây chói': re.compile(r'\bgây (?:lóa|chói)\b'),
    'ảnh hưởng': re.compile(r'\bảnh hưởng\b'),
    'phát sinh lỗi': re.compile(r'\b(?:phát sinh|báo|gây) lỗi\b'),
    'tầm chiếu': re.compile(r'\bchiếu xa hơn\b'),
    'mức tăng': re.compile(r'\bgấp (?:đôi|hai|ba|bốn|năm|\d+)\b'),
    'hỗ trợ': re.compile(r'\bhỗ trợ\b'),
    'tương thích': re.compile(r'\btương thích\b'),
    'xác nhận': re.compile(r'\bxác (?:minh|nhận)\b'),
    'cảm biến': re.compile(r'\bcảm biến\b'),
    'chuẩn IP': re.compile(r'\bip[0-6x]k?[0-9x]k?\b'),
    'bảo hành': re.compile(r'\bbảo hành\b'),
    'chống chói': re.compile(r'\b(?:chống|giảm|hạn chế) (?:lóa|chói)\b'),
    'tự động': re.compile(r'\btự động\b'),
}
QUALIFIERS = ('trọn đời','vĩnh viễn','tuyệt đối','giữ nguyên','tự động')
NEGATIVE = re.compile(r'\b(?:không|chưa|chẳng)(?: (?:thể|có|được|còn|hề|gây|hỗ trợ|tự động|tự|giữ nguyên|làm|làm mất)){0,3} $')


def facets(text):
    for clause in re.split(r'[,;.!?]|\b(?:nhưng|(?<!không )(?<!chưa )còn|và)\b',text.casefold()):
        part=norm(clause)
        for name,pattern in FEATURES.items():
            for hit in pattern.finditer(part):
                neg=bool(NEGATIVE.search(part[:hit.start()]))
                if name=='bảo hành' and re.match(
                        r' (?:không|chưa|chẳng) (?:còn |được )*giữ nguyên\b',part[hit.end():]):
                    neg=True
                qualifiers={q for q in QUALIFIERS if q in part}
                if name in ('mức tăng','chuẩn IP'):
                    qualifiers.add(hit[0])
                if name in ('chuyển màu','đổi sắc'):
                    if re.search('mưa|thời tiết',part):
                        qualifiers.add('weather')
                    if re.search(r'\btự\b',part):
                        qualifiers.add('automatic')
                yield name,neg,qualifiers


# Only bind explicit optical roles. A general SKU or trim colour is not a beam.
ROLE = r'(?:tâm\s+|trợ\s+)?(?:chiếu\s+xa(?:\s*\(pha\))?|pha)|chiếu\s+gần(?:\s*\(cos\))?|cos'
KELVIN = r'\d{3,5}\s*(?:°?\s*k|kelvin)\b'
BEAM = re.compile(
    rf'\b(?P<roles>(?:{ROLE})(?:\s*(?:/|và)\s*(?:{ROLE}))*)(?!\w)'
    r'(?:\s*(?:[:,–-]\s*)?(?:có|cho|là|ở|mức|ánh sáng|nhiệt màu|màu|trắng|vàng|nắng|nhẹ|ngả|lần lượt|vùng sáng|hơi)\b)*'
    rf'\s*[:–-]?\s*(?P<values>{KELVIN}(?:\s*/\s*{KELVIN})*)',re.I)


def beam_pairs(text):
    for hit in BEAM.finditer(text):
        roles=[]
        for part in re.split(r'/|\bvà\b',hit['roles'].casefold()):
            label=norm(part)
            if label.startswith('tâm '):
                roles.append('tâm pha')
            elif label.startswith('trợ '):
                roles.append('trợ pha')
            else:
                roles.append('cos' if label.startswith(('cos','chiếu gần')) else 'pha')
        values=[int(n) for n in re.findall(r'\d+',hit['values'])]
        if len(values)==1:
            values*=len(roles)
        # Multiple selectable temperatures are not evidence of the fitted mode.
        if len(roles)==len(values):
            for role,value in zip(roles,values):
                yield hit.start(),role,value


def verify_facets(sentence,linked,key,products=()):
    facts=[]
    for start,role,value in beam_pairs(sentence):
        prefix=re.split(r'[.;!?\n]',sentence[:start])[-1]
        named={p['product'] for p in products if match(prefix,p)}
        matches=[cid for cid,c in linked.items()
                 if (len(named)!=1 or c['product'] in named)
                 and any((r,v)==(role,value) for _,r,v in beam_pairs(c['quote']))]
        need(matches,f'{key}: cần nguồn đúng {role} {value}K cho cấu hình này')
        facts.append(dict(feature=f'{role} {value}K',claim_ids=matches))
    for name,neg,quals in facets(sentence):
        matches=[cid for cid,c in linked.items() if any(
            n==name and negative==neg and quals<=attrs
            and (not MEASURED.search(norm(sentence)) or c['kind']=='measurement')
            for n,negative,attrs in facets(c['quote']))]
        need(matches,key+': thiếu nguồn '+name+' đúng điều kiện hoặc phủ định')
        facts.append(dict(feature=name,negative=neg,qualifiers=sorted(quals),claim_ids=matches))
    return facts


def preference_question(sentence):
    body=norm(sentence)
    if not sentence.endswith('?') or re.search(
            r'\b(?:tự động|cảm biến|đồng bộ|tích hợp|công suất|để|vì|giúp|nhờ|khi|có thể)\b',body):
        return False
    return bool(re.search(r'\b(?:thích|chọn|ưa|muốn|hay lắp|thường lắp|lắp)\b.*\b(?:nào|gì|hay)\b',body))


TECH = re.compile(r'\b(?:lắp|gá|pát|điện|chống|bật|tắt|chip|công suất|tự động|đồng bộ|'
                  r'đấu|thiết bị|điều khiển|tín hiệu|tích hợp|cảm biến|hỗ trợ|tương thích)\b')


def units(text):
    clean = re.sub(r'https?://\S+|#\w+',lambda m:' '*len(m[0]),text)
    for m in re.finditer(r'.+?(?:[.!?…]+(?=\s|$)|(?=\n|$))',clean):
        value=m[0].strip()
        if re.search(r'\w',value):
            start=m.start()+len(m[0])-len(m[0].lstrip())
            yield start,start+len(value),value


MEASURED = re.compile(r'\b(?:đo được|kết quả đo|đo (?:tại|trên|thực tế|ở|sau)|số đo (?:cho thấy|trên)|đã đo)\b')
ATTRIBUTED = re.compile(r'\b(?:theo hãng|theo nhà sản xuất|hãng công bố|hãng cho biết)\b')


def numbers(text):
    # Ignore URL slugs, hashtags and model numbers embedded in words.
    clean = re.sub(r'https?://\S+|#\w+', lambda m: ' '*len(m[0]), text)
    return [(m.start(), m.end(), re.sub(r'\s+', '', m[0].lower()).replace(',', '.'))
            for m in re.finditer(r'(?<!\w)\d+(?:[.,]\d+)?(?:\s*(?:°?\s*k|kelvin|lux|lm|mm|cm|km|kw|w|v|a|hz|mah|inch|m|%|°)(?!\w))?(?!\w)', clean, re.I)]


def verify_origin(sentence, linked, key):
    body=norm(sentence)
    measured=bool(MEASURED.search(body))
    if measured:
        values={n for _,_,n in numbers(sentence)}
        need(any(c['kind']=='measurement' and (' '+norm(c['conditions'])+' ') in (' '+body+' ')
                 and values<={n for _,_,n in numbers(c['quote'])}
                 and MEASURED.search(norm(c['quote'])) for c in linked.values()),
             key+': cần phép đo đúng xe và điều kiện đo')
    for c in linked.values():
        if c['kind']=='manufacturer' or (c['kind']=='product' and ATTRIBUTED.search(norm(c['quote']))):
            need(ATTRIBUTED.search(body),key+': thiếu dẫn lời hãng')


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
            verify_origin(sentence, linked, key)
            parts=verify_facets(sentence,linked,key,data['products'])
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
