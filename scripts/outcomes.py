"""Brand profiles, duplicate candidates and time-stamped post outcomes."""
import re
from datetime import datetime, timezone
from difflib import SequenceMatcher

from evidence import need, validate


def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z','+00:00'))
    need(dt.tzinfo and dt<=datetime.now(timezone.utc),'Cần thời điểm đã qua, có múi giờ')
    return dt


def normalize(text):
    return ' '.join(re.findall(r'\w+', re.sub(r'https?://\S+', '',text).casefold()))


def similarity(a,b):
    return round(SequenceMatcher(None,normalize(a),normalize(b),autojunk=False).ratio(),4)


def handle(db,action,q):
    from local import add, rows
    if action in ('profile','post','performance'):
        validate(action,q)
    if action=='profile':
        return add(db,action,q)
    if action=='voice':
        return next((r for r in rows(db,'profile') if
                     (r['brand'],r['channel'])==(q['brand'],q['channel'])),None)
    if action=='duplicate':
        candidates=[]
        for r in rows(db,'post'):
            if r['brand']!=q['brand']:
                continue
            score=similarity(q['caption'],r['caption'])
            same=q['case_id']==r['case_id']
            if same or score>=0.85:
                candidates.append(dict(score=score,post_id=r['post_id'],channel=r['channel'],
                                       same_case=same,url=r['url']))
        return sorted(candidates,key=lambda r:-r['score'])
    post=next((r for r in rows(db,'post') if r['post_id']==q['post_id']),None)
    if action=='post':
        timestamp(q['published_at'])
        need(not post and not any(r['url']==q['url'] for r in rows(db,'post')), 'Bài đã ghi')
        return add(db,action,q)
    need(post,'Chưa có bài đã đăng tương ứng')
    events=[r for r in rows(db,'performance') if r['post_id']==post['post_id']]
    if action=='performance':
        dt=timestamp(q['as_of'])
        need(dt>=timestamp(post['published_at']), 'Chỉ số trước ngày đăng')
        need(not any(timestamp(e['as_of'])==dt and e['source']==q['source'] for e in events),
             'Trùng kỳ và nguồn')
        return add(db,action,q)
    if action=='outcomes':
        return dict(post=post,snapshots=sorted(events,key=lambda e:timestamp(e['as_of'])))
    raise ValueError('Unknown action')
