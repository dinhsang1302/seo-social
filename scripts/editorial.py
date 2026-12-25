"""Structural checks for grounded editorial judgements, never an AI score."""
import re
from collections import Counter
from identity import norm
from social_check import CHANNELS, DEPTH_KEYS, lighting_copy_issues


def repetitive(notes):
    stems=Counter(' '.join(norm(t).split()[:4]) for t in notes)
    return max(stems.values(),default=0)>len(notes)/2


def cites(note,ids):
    return any(re.search(r'(?<!\w)'+re.escape(i)+r'(?!\w)',note,re.I) for i in ids)


def workshop_ending(sentences):
    tail=norm(' '.join(sentences[-2:]))
    # A workshop comparison is not a driving benefit.
    return bool(re.search(r'\b(?:tại xưởng|ở xưởng|xe đỗ|bảng căn|bảng thử|nghiệm thu)\b',tail)
                and re.search(r'\b(?:kiểm tra|so sánh|phân biệt|giữ nguyên cos|tắt và bật|bật tắt|cùng một điểm)\b',tail))


def concrete_pain(sentence, quote, lighting):
    """Reject stock-only openings. The blind reviewer still checks meaning and evidence."""
    if not quote or quote not in sentence:
        return False
    text=norm(quote)
    if len(text.split())<4:
        return False
    if not lighting:
        return True
    difficulty=re.search(
        r'\b(?:khó|không rõ|không thấy|không nhìn|không đủ|chưa đủ|chưa rõ|chưa hợp|'
        r'không hợp|không thích|không đáp ứng|hạn chế|bị khuất|thiếu sáng|thiếu ánh sáng|'
        r'mờ|bị tối|còn tối|chói|lóa|loá|mỏi|nhòe|nhoè|kém|bất tiện|phải nheo|phải bật|'
        r'không quen|bị che|lẫn vào|không phân biệt|không nhận ra)\b', text)
    task=re.search(
        r'\b(?:nhìn|thấy|nhận ra|nhận diện|phân biệt|quan sát|canh|ước lượng|xác định|'
        r'vạch|vật cản|chướng ngại|lề|tầm nhìn|hai bên|làn đường|mắt|màu|ánh vàng|'
        r'ánh sáng vàng|ánh sáng trắng|thao tác|công tắc|bật tắt)\b', text)
    if re.search(r'\b(?:giúp|dễ nhìn|dễ quan sát|dễ nhận ra)\b',text) and not re.search(r'\bkhó\b',text):
        return False
    return bool(difficulty and task)


def editorial_errors(packet,report):
    errors=['Thiếu căn cứ: '+x for x in report['unsupported_claims']]
    notes=report['checks']
    rows=packet['sentences']
    if repetitive(notes.values()):
        errors.append('Nhận xét rập khuôn')
    if not cites(notes['technical'],[c['id'] for c in packet['claims']]):
        errors.append('technical thiếu Claim ID')
    for k in ('value','aeo'):
        if not cites(notes[k],[r['id'] for r in rows]):
            errors.append(k+' thiếu mã câu')
    for ch in CHANNELS:
        evaluation=report['experience'][ch]
        ids=[row['id'] for row in rows if row['id'].startswith(ch+'.')]
        if packet['lighting']:
            for row in rows:
                if row['id'].startswith((ch+'.',ch+'_comment.')):
                    _,blocks=lighting_copy_issues(row['text'],ch)
                    errors.extend(row['id']+' '+msg for msg in blocks)
        refs=evaluation['rubric']
        if (refs['need']!=evaluation['opening'] or refs['closing']!=evaluation['ending']
                or any(i not in ids or not report['coverage'][i]['supported']
                       or not report['coverage'][i]['claim_ids'] for i in refs.values())):
            errors.append(ch+': thiếu căn cứ cho 5 mục trải nghiệm')
        if workshop_ending([row['text'] for row in rows if row['id'] in ids]):
            errors.append(ch+': kết bằng kiểm tra tại xưởng, cần trải nghiệm sử dụng')
        opening=evaluation['opening']
        sentence=next((row['text'] for row in rows if row['id']==opening),'')
        if opening not in ids[:2] or not concrete_pain(sentence,evaluation.get('pain','').strip(),packet['lighting']):
            errors.append(ch+': thiếu trích dẫn bất tiện cụ thể trong hai câu đầu')
        cid=evaluation['claim_id']
        source=next((c for c in packet['claims'] if c['id']==cid),None)
        if (opening not in ids[:2] or evaluation['basis']=='missing'
                or not source or cid not in report['coverage'][opening]['claim_ids']
                or not report['coverage'][opening]['supported']
                or (evaluation['basis'] in ('owner','vehicle') and source['kind']!='vehicle')):
            errors.append(ch+': nhu cầu trước nâng cấp thiếu căn cứ — '+evaluation['reason'])
        body=evaluation['body']
        ending=evaluation['ending']
        if (not evaluation['passed'] or not ids or ending!=ids[-1]
                or body not in (ids[:-1] or ids)
                or (opening in ids and ids.index(opening)>ids.index(body))
                or any(not report['coverage'][i]['claim_ids'] or not report['coverage'][i]['supported']
                       for i in (body,ending))):
            errors.append(ch+': trải nghiệm sử dụng chưa đạt — '+evaluation['reason'])
    combo=report['combination']
    if set(combo)!=(set(CHANNELS) if packet['combo'] else set()):
        errors.append('Thiếu hoặc sai phản biện combo từng kênh')
    products={p['product'] for p in packet['products'] if p.get('role','installed')=='installed'}
    for ch,r in combo.items():
        quote=r['quote']
        ids={i for row in rows if row['id'].startswith(ch+'.') and
             (row['text'] in quote or quote in row['text']) for i in row['claim_ids']}
        refs=set(r['claim_ids'])
        supported={c['product'] for c in packet['claims'] if c['id'] in refs}
        if (quote not in packet['copies'][ch] or not refs<=ids or not products<=supported
                or set(r['roles'])!=products or len(set(r['roles'].values()))!=len(products)
                or r['situation'] not in quote or r['benefit'] not in quote
                or r['situation']==r['benefit']):
            errors.append(ch+': cần vai trò, tình huống và lợi ích combo có nguồn')
    return errors


def score_errors(packet,form,report):
    errors=[]
    for ch,item in form['channels'].items():
        scores=item['scores']
        claims={i for r in packet['sentences'] if r['id'].startswith(ch+'.') for i in r['claim_ids']}
        photos={str(a['id']) for a in packet['albums'] if a['channel']==ch}
        if not cites(scores['facts'][1],claims):
            errors.append(ch+': facts thiếu Claim ID')
        if not cites(scores['images'][1],photos):
            errors.append(ch+': images thiếu ID ảnh')
        detail=item.get('depth_detail')
        if (not isinstance(detail,dict) or set(detail)!=set(DEPTH_KEYS)
                or any(type(v) is not int or v not in (1,2) for v in detail.values())
                or sum(detail.values())!=scores['experience'][0]):
            errors.append(ch+': 5 mục depth phải đạt từng mục và cộng đúng điểm experience')
        experience=report['experience'][ch]
        if not all(cites(scores['depth'][1],[experience[k]]) for k in ('opening','body','ending')):
            errors.append(ch+': depth cần dẫn câu mở, thân bài và kết bài về trải nghiệm')
        if repetitive([v[1] for v in scores.values()]):
            errors.append(ch+': căn cứ điểm rập khuôn')
    return errors
