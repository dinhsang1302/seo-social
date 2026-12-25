"""Blind packet, independent review and final offline gate."""
import argparse
import json
import sys
from pathlib import Path

from assurance import assurance, NOT_REVIEWED, DECLARED_ONLY
from coverage_map import verify_scan
from evidence import ROOT, digest, fingerprint, inspect_case, inside, load, validate
from social_check import CHANNELS, album_assets, evaluate, need

MISSING = 'CHƯA PHẢN BIỆN ĐỘC LẬP'


def write_new(path, data):
    with path.open('x', encoding='utf8') as out:
        json.dump(data, out, ensure_ascii=False, indent=2)


def prepare(folder, revision):
    packet, meta, _ = inspect_case(folder, revision)
    out = folder/'blind'
    out.mkdir(exist_ok=False)
    assets = album_assets(meta)
    for img in packet['albums']:
        a = assets[img['id']]
        p = inside(folder, a.get('file', str(a['id'])+'.webp'))
        target = out/(img['sha256']+'.'+img['format'].lower())
        if not target.exists():
            target.write_bytes(p.read_bytes())
    for source in load(folder/'claims.json')['sources']:
        raw = inside(folder, source['file']).read_bytes()
        need(digest(raw)==source['sha256'], 'Nguồn đã đổi')
        (out/(source['sha256']+'.txt')).write_bytes(raw)
    for name in ('references/blind.md','schemas/review.json'):
        (out/Path(name).name).write_bytes((ROOT/name).read_bytes())
    write_new(out/'packet.json', packet)
    return dict(status=MISSING, assurance=NOT_REVIEWED, token=packet['token'], folder=str(out), publish=False)


def review_errors(packet, meta, writer, report):
    validate('review', report)
    need(report['token']==packet['token'], 'Phản biện khác revision hoặc nguồn đã đổi')
    need(report['reviewer'].strip().casefold()!=writer.strip().casefold(), 'Writer tự phản biện')
    errors = verify_scan(packet, report)
    for f in report['findings']:
        need(f['quote'] in packet['copies'][f['location']], 'Trích câu không khớp')
        if f['severity']=='block':
            errors.append(f['quote']+' — '+f['reason'])
    expected = {c['id'] for c in packet['claims']}
    need(len(report['claims'])==len(expected) and {c['id'] for c in report['claims']}==expected,
         'Chưa đối chiếu đủ từng claim')
    for c in report['claims']:
        if c['result']!='confirmed':
            errors.append(c['id']+' '+c['reason'])
    images = {i['sha256']:i for i in report['images']}
    hashes = {a['sha256'] for a in packet['albums']}
    if len(images)!=len(report['images']) or set(images)!=hashes:
        errors.append('CHƯA XÁC MINH ĐỦ ẢNH')
    else:
        for i in images.values():
            if i['case_match']!='yes' or i['beam']=='unknown':
                errors.append('Ảnh chưa khớp ca: '+i['observation'])
        assets = album_assets(meta)
        for ch, ids in zip(CHANNELS, meta['order']):
            verified = set()
            for key in ids:
                a = assets[key]
                i = images[a['hash']]
                if a.get('beam') and a['beam']!=i['beam']:
                    errors.append(f'{ch}: sai nhãn ảnh {key}')
                if i['conditions']=='same':
                    verified.add(i['beam'])
            if packet['lighting'] and not {'cos','pha'} <= verified:
                errors.append(ch+': chưa xác minh cặp cos/pha cùng điều kiện')
    if report['decision']=='reject':
        errors.append('Reviewer từ chối')
    return errors


def check(folder, revision, final=False):
    packet, meta, writer = inspect_case(folder, revision)
    result = dict(status=MISSING, assurance=NOT_REVIEWED, publish=False, vision='CHƯA XÁC MINH', issues=[])
    if not (folder/'independent.json').exists():
        return result
    need(load(inside(folder,'blind/packet.json'))==packet, 'Gói phản biện sai hoặc đã đổi')
    for item in packet['albums'] + packet['sources']:
        suffix = item.get('format','txt').lower()
        path = inside(folder,'blind/'+item['sha256']+'.'+suffix)
        need(digest(path.read_bytes())==item['sha256'], 'Gói ảnh hoặc nguồn đã đổi')
    report = load(folder/'independent.json')
    errors = review_errors(packet, meta, writer, report)
    level = assurance(folder,report)
    result.update(assurance=level, issues=errors, reviewer=report['reviewer'], mode=report['mode'],
                  findings=report['findings'], status='CẦN SỬA')
    if errors:
        return result
    result['vision']='Đã có nhận xét từng ảnh'
    if level==DECLARED_ONLY:
        return dict(result,status='CHƯA XÁC THỰC REVIEWER',
                    issues=['Có phiếu nhưng chưa xác thực độc lập. Không trình duyệt.'])
    seal = folder/'review-pass.json'
    record = dict(assurance=level,token=packet['token'], report=fingerprint(report))
    if not final:
        if not seal.exists():
            write_new(seal, record)
        need(load(seal)==record, 'Phản biện đã đổi, cần revision mới')
        return dict(result, status='ĐẠT PHẢN BIỆN')
    need(load(seal)==record, 'Phản biện đã đổi')
    form = load(folder/'social-review.json')
    need(form['reviewer'].strip().casefold()!=report['reviewer'].strip().casefold(),
         'Không dùng người tự chấm làm reviewer')
    legacy = evaluate(folder, revision)
    return dict(result, status=legacy['status'], issues=legacy['issues'], self_check=legacy)


def main():
    sys.stdout.reconfigure(encoding='utf8')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['prepare','review','final'])
    p.add_argument('folder',type=Path)
    p.add_argument('revision')
    args = p.parse_args()
    try:
        need(ROOT not in (args.folder.resolve(), *args.folder.resolve().parents), 'Lưu hồ sơ ngoài repo')
        if args.action=='prepare':
            result = prepare(args.folder,args.revision)
        else:
            result = check(args.folder,args.revision,args.action=='final')
    except (OSError,KeyError,TypeError,ValueError,IndexError,AttributeError) as e:
        result = dict(status='CHƯA ĐỦ HỒ SƠ',error=str(e),publish=False)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status'] in ('ĐẠT PHẢN BIỆN','ĐỦ TRÌNH DUYỆT') else 2


if __name__=='__main__':
    sys.exit(main())
