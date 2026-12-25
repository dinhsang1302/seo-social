"""Private append-only local history. Input and output may contain unpublished copy."""
import argparse
import json
import os
import sqlite3
import sys
from datetime import date, datetime, timezone
from pathlib import Path

from evidence import ROOT, TTL, digest, inside, load, need, validate

FIELDS = ('brand','channel','industry','product','angle')


def connect(home):
    home = home.expanduser().resolve()
    path = home/'history.sqlite3'
    need(ROOT not in (home,*home.parents) and not path.is_symlink(), 'Dữ liệu phải ở ngoài repo')
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, kind TEXT, ts TEXT, data TEXT)')
    return db


def add(db, kind, data):
    with db:
        cur = db.execute('INSERT INTO history(kind,ts,data) VALUES (?,?,?)',
                         (kind,datetime.now(timezone.utc).isoformat(),json.dumps(data,ensure_ascii=False)))
    return cur.lastrowid


def rows(db, kind):
    for i, ts, data in db.execute('SELECT id,ts,data FROM history WHERE kind=? ORDER BY id DESC',(kind,)):
        yield dict(json.loads(data), id=i, recorded=ts)


def record(db, item):
    validate('memory',item)
    if 'supersedes' in item:
        need(any(r['id']==item['supersedes'] and all(r[k]==item[k] for k in (*FIELDS,'kind'))
                 for r in rows(db,'memory')), 'Sai liên kết chỉnh sửa')
    if item['status']=='approved' and item['kind']=='content':
        need(item['edited'].strip(), 'Thiếu bản duyệt cuối')
    return add(db,'memory',item)


def recall(db, q):
    need(all(q.get(k) for k in FIELDS),'Thiếu phạm vi tìm')
    hits, hidden = [], set()
    for r in rows(db,'memory'):
        hidden.add(r.get('supersedes'))
        if r['id'] in hidden or r['status']!='approved':
            continue
        if any(r[k]!=q[k] for k in ('brand','channel','industry')):
            continue
        score = sum(r[k]==q[k] for k in FIELDS)
        if r['kind']!='content' and any(r[k] not in (q[k],'*') for k in ('product','angle')):
            continue
        hits.append(dict(r, relevance=score))
    ranked = sorted(hits,key=lambda r:-r['relevance'])
    return dict(samples=[x for x in ranked if x['kind']=='content'][:5],
                guidance=[x for x in ranked if x['kind'] in ('voice','rule','correction')])


def matching(db, query):
    return [r for r in rows(db,'cache') if all(r[k]==query[k] for k in ('product','version'))]


def cache(db, item, folder):
    validate('cache',item)
    raw = inside(folder,item['file']).read_bytes()
    text = raw.decode('utf-8-sig')
    need(all(v in text for v in item['facts'].values()), 'Trích dẫn không có trong bản nguồn')
    need(0 <= (date.today()-date.fromisoformat(item['captured'])).days <= TTL, 'Cần tải lại nguồn')
    old = matching(db,item)
    conflicts = []
    for r in old:
        if r['url']==item['url'] and r['sha256']!=digest(raw):
            conflicts.append('source_changed')
        if any(r['facts'][k]!=item['facts'][k] for k in r['facts'].keys() & item['facts'].keys()):
            conflicts.append('conflict')
        if r['state']=='verified':
            break
        conflicts.extend(r['alerts'])
    state = 'recheck' if conflicts and not item.get('resolution') else 'verified'
    entry = dict(item,sha256=digest(raw),snapshot=text,state=state,alerts=sorted(set(conflicts)))
    return dict(id=add(db,'cache',entry),state=state,alerts=entry['alerts'])


def lookup(db,q,folder):
    hits = matching(db,q)
    if not hits:
        return dict(state='missing')
    r = hits[0]
    age = (date.today()-date.fromisoformat(r['captured'])).days
    if (not 0 <= age <= TTL or r['state']!='verified' or q.get('url',r['url'])!=r['url']
            or ('file' in q and digest(inside(folder,q['file']).read_bytes())!=r['sha256'])):
        return dict(state='recheck',id=r['id'],alerts=r['alerts'])
    return {k:v for k,v in r.items() if k!='snapshot'}


def run(db,action,path):
    item = load(path)
    if action=='record':
        return record(db,item)
    if action=='recall':
        return recall(db,item)
    if action=='cache':
        return cache(db,item,path.parent)
    if action=='lookup':
        return lookup(db,item,path.parent)
    if action=='history':
        return [r for r in rows(db,'memory') if all(r.get(k)==v for k,v in item.items())]
    from outcomes import handle
    return handle(db,action,item)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['record','recall','history','cache','lookup','profile','voice','post',
                                     'duplicate','performance','outcomes'])
    p.add_argument('input',type=Path)
    p.add_argument('--home',type=Path,default=os.environ.get('SEO_SOCIAL_HOME','~/.seo-social'))
    a = p.parse_args()
    try:
        print(json.dumps(run(connect(a.home),a.action,a.input),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,KeyError,OSError,sqlite3.Error) as exc:
        sys.exit(str(exc))
