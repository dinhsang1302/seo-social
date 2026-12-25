"""Blind packet, independent review and final offline gate."""
import argparse
import json
import sys
import zipfile
from pathlib import Path

from assurance import (assurance, host_handoff, NOT_REVIEWED, DECLARED_ONLY,
                       UNVERIFIED, HOST_OBSERVED, SIGNED_HUMAN, VERIFIED_NATIVE)
from coverage_map import verify_scan
from beam_review import beam_pairs, MESSAGES
from editorial import editorial_errors, score_errors
from evidence import ROOT, digest, fingerprint, inspect_case, inside, load, validate
from social_check import MAX, SEO, RUBRIC, MINIMUM, PASS, MAX_REWRITES, CHANNELS, album_assets, evaluate, need

MISSING = 'CHƯA PHẢN BIỆN ĐỘC LẬP'


def write_new(path, data):
    with path.open('x', encoding='utf8') as out:
        json.dump(data, out, ensure_ascii=False, indent=2)


def bind_policy(packet,policy):
    need(policy in ('standard','strict'),'Sai chế độ')
    packet['requested_policy']=policy
    packet['rubric']=RUBRIC
    packet['token']=fingerprint([packet['token'],policy,RUBRIC])
    return packet


def initial_policy(meta,requested):
    policy=meta.get('requested_policy',requested or 'standard')
    need(policy in ('standard','strict'),'Sai requested_policy')
    need(requested is None or requested==policy,
         f'Xung đột policy: manifest {policy}, yêu cầu {requested}')
    return policy


def revision_policy(folder,meta,requested):
    path=folder/'blind/packet.json'
    if not path.exists():
        need(not (folder/'independent.json').exists() and not (folder/'review-pass.json').exists(),
             'Thiếu gói phản biện, tạo revision mới')
        return initial_policy(meta,requested)
    policy=load(inside(folder,'blind/packet.json')).get('requested_policy')
    need(policy in ('standard','strict'),'Hồ sơ cũ thiếu requested_policy, tạo revision mới và prepare lại')
    return initial_policy(meta,policy)


def prepare(folder, revision, *, policy=None):
    packet, meta, _ = inspect_case(folder, revision)
    policy=initial_policy(meta,policy)
    bind_policy(packet,policy)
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
    return dict(policy=policy,status=MISSING, review_status=NOT_REVIEWED, assurance=UNVERIFIED, token=packet['token'], folder=str(out), publish=False)


def review_errors(packet, meta, writer, report):
    validate('review', report)
    need(report['token']==packet['token'], 'Phản biện khác revision hoặc nguồn đã đổi')
    need(report['reviewer'].strip().casefold()!=writer.strip().casefold(), 'Writer tự phản biện')
    errors = verify_scan(packet, report) + editorial_errors(packet,report)
    checks={v.strip().casefold() for v in report['checks'].values()}
    if len(checks)<len(report['checks'])//2:
        errors.append('Nhận xét lặp lại thay cho đối chiếu từng tiêu chí')
    for ch in CHANNELS:
        if 'nâng tầm mọi hành trình' in packet['copies'][ch].casefold():
            errors.append(ch+': kết sáo rỗng, cần nêu lợi ích theo ca')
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
            for key in ids:
                a = assets[key]
                i = images[a['hash']]
                if a.get('beam') and a['beam']!=i['beam']:
                    errors.append(f'{ch}: sai nhãn ảnh {key}')
    for ch, grade in report['grading'].items():
        if sum(x[0] for x in grade['seo_detail'].values())!=grade['scores']['seo'][0]:
            errors.append(ch+': điểm SEO reviewer không khớp')
        for group in ('scores','seo_detail'):
            for key,(value,reason) in grade[group].items():
                if type(value) is not int or not reason.strip():
                    errors.append(ch+': điểm hoặc lý do không hợp lệ '+key)
    errors.extend(score_errors(packet,{'channels':report['grading']},report))
    if report['decision']=='reject':
        errors.append('Reviewer từ chối')
    return errors


def reconcile(form, report):
    """Take minima before summing. Neither ballot can compensate for the other."""
    channels, issues = {}, []
    for ch in CHANNELS:
        left = form['channels'][ch]['scores']
        right = report['grading'][ch]['scores']
        accepted = {key: min(left[key][0], right[key][0]) for key in MAX}
        total = sum(accepted.values())
        channels[ch] = dict(writer=left, reviewer=right, accepted=accepted, total=total,
                            reviewer_seo=report['grading'][ch]['seo_detail'])
        for key, value in accepted.items():
            floor = MINIMUM.get(key, 1)
            if value < floor:
                issues.append(f'{ch}: {key} {value} < {floor}')
        if total < PASS:
            issues.append(f'{ch}: tổng nghiệm thu {total} < {PASS}')
    return dict(rubric=RUBRIC, method='minimum_per_criterion', channels=channels, issues=issues)


def check(folder, revision, final=False, *, policy=None, host_reply=None):
    requested=policy
    packet, meta, writer = inspect_case(folder, revision)
    policy=revision_policy(folder,meta,requested)
    result = dict(rubric=RUBRIC, policy=policy, eligible=False, status=MISSING, review_status=NOT_REVIEWED, assurance=UNVERIFIED, publish=False, vision='CHƯA XÁC MINH', issues=[])
    if requested is not None and requested!=policy:
        return dict(result,status='CHƯA XÁC THỰC REVIEWER',
                    issues=[f'Xung đột policy: revision {policy}, yêu cầu {requested}. Tạo revision mới.'])
    if (folder/'blind/packet.json').exists():
        bind_policy(packet,policy)
        need(load(inside(folder,'blind/packet.json'))==packet, 'Gói phản biện sai hoặc đã đổi')
    if (folder/'social-review.json').exists():
        result['review_status']='SELF_REVIEWED'
    if not (folder/'independent.json').exists():
        return result
    for item in packet['albums'] + packet['sources']:
        suffix = item.get('format','txt').lower()
        path = inside(folder,'blind/'+item['sha256']+'.'+suffix)
        need(digest(path.read_bytes())==item['sha256'], 'Gói ảnh hoặc nguồn đã đổi')
    raw = inside(folder,'independent.json').read_bytes()
    report = json.loads(raw.decode('utf-8-sig'))
    errors = review_errors(packet, meta, writer, report)
    level = assurance(folder,report)
    if level==DECLARED_ONLY and host_handoff(report,raw,host_reply):
        level=HOST_OBSERVED
    if level in (HOST_OBSERVED,VERIFIED_NATIVE):
        result.update(review_status='NATIVE_REVIEWED',host_attested=level==VERIFIED_NATIVE)
    elif level==SIGNED_HUMAN:
        result['review_status']='HUMAN_REVIEWED'
    pairs=beam_pairs(packet,meta,report)
    if pairs:
        result['beam_pairs']=pairs
        for ch,pair in pairs.items():
            if pair['status']!='MATCHED':
                errors.append(ch+': '+MESSAGES[pair['status']])
        result['vision']=' · '.join(ch+': '+MESSAGES[p['status']] for ch,p in pairs.items())
    result.update(assurance=level, issues=errors, reviewer=report['reviewer'], mode=report['mode'],
                  findings=report['findings'], status='CẦN SỬA')
    if errors:
        return result
    if not pairs:
        result['vision']='Đã có nhận xét từng ảnh'
    if level==DECLARED_ONLY or (policy=='strict' and level==HOST_OBSERVED):
        return dict(result,status='CHƯA XÁC THỰC REVIEWER',
                    issues=['Có phiếu nhưng chưa xác thực độc lập. Không trình duyệt.'])
    seal = folder/'review-pass.json'
    record = dict(policy=policy,assurance=level,token=packet['token'], report=fingerprint(report))
    if not final:
        if not seal.exists():
            write_new(seal, record)
        need(load(seal)==record, 'Phản biện đã đổi, cần revision mới')
        return dict(result, status='ĐẠT PHẢN BIỆN')
    need(load(seal)==record, 'Phản biện đã đổi')
    form = load(folder/'social-review.json')
    need(form['reviewer'].strip().casefold()!=report['reviewer'].strip().casefold(),
         'Không dùng người tự chấm làm reviewer')
    writer_check = evaluate(folder, revision)
    reasons=[v[1].strip().casefold() for a in form['channels'].values() for v in a['scores'].values()]
    if len(set(reasons))<len(reasons)//2:
        return dict(result,issues=['Căn cứ điểm lặp lại, cần giải thích riêng từng tiêu chí'])
    issues=score_errors(packet,form,report)
    if issues:
        return dict(result,issues=issues)
    grading = reconcile(form, report)
    issues = list(dict.fromkeys(writer_check['issues'] + grading['issues']))
    ready = writer_check['status']=='ĐỦ TRÌNH DUYỆT' and not issues
    status = 'ĐỦ TRÌNH DUYỆT' if ready else (
        'DỪNG TỰ SỬA' if len(form['rewrites'])>=MAX_REWRITES else 'CẦN SỬA')
    return dict(result, status=status, eligible=ready, issues=issues,
                self_check=writer_check, grading=grading)


def review_summary(folder,packet,meta,result):
    lines=['# Bản nháp '+packet['revision'],'**Cần chủ tài khoản duyệt trước khi đăng.**',
           result['status']+' · '+result['policy']+' · '+result['assurance'],
           'Đủ trình duyệt' if result['eligible'] else 'CHƯA đủ trình duyệt']
    if 'reviewer' in result:
        report=load(folder/'independent.json')
        lines.extend(['','## Phản biện', report['decision'],report['checks']['value'],
                      report['checks']['distinct'],report['checks']['combo']])
        lines.extend('- '+f['quote']+' — '+f['reason'] for f in report['findings'])
    lines.extend('- '+x for x in result['issues'])
    if result.get('beam_pairs'):
        lines.append(result['vision'])
    form=load(folder/'social-review.json') if 'self_check' in result else {}
    assets=album_assets(meta)
    for ch,order in zip(CHANNELS,meta['order']):
        lines.extend(['','## '+ch.title(),'',
                      packet['copies'][ch],'','### Bình luận','',packet['copies'][ch+'_comment'],
                      '','### Album',''])
        for i,key in enumerate(order,1):
            a=assets[key]
            lines.append(f"{i}. ID {key} — "+(a.get('role') or a.get('beam') or 'Chưa ghi vai trò'))
        if form:
            grade = result['grading']['channels'][ch]
            lines.extend(['',f"### Social {RUBRIC} · Nghiệm thu {grade['total']}/100",'',
                          '| Mục | Writer | Reviewer | Chốt | Căn cứ Reviewer |','|---|---:|---:|---:|---|'])
            for key, value in grade['accepted'].items():
                points, reason = grade['reviewer'][key]
                lines.append(f"| {key} | {grade['writer'][key][0]} | {points} | {value} | {reason} |")
            item=form['channels'][ch]
            lines.extend(['','### Tự chấm '+str(result['self_check']['totals'][ch])+'/100','',
                          '| Mục | Điểm | Căn cứ |','|---|---:|---|'])
            for name,cap in [('scores',MAX),('seo_detail',SEO)]:
                for key,limit in cap.items():
                    pts,note=item[name][key]
                    label=('SEO · ' if name=='seo_detail' else '')+key
                    lines.append(f'| {label} | {pts}/{limit} | '+note.replace('|','/').replace('\n',' ')+' |')
        else:
            lines.append('Chưa chốt điểm.')
    lines.extend(['','## Đã sửa',*(form.get('rewrites') or ['Chưa ghi nhận']),
                  '','## Chờ xác minh'])
    pending=[c['id']+' — '+c['fact'] for c in load(folder/'claims.json')['claims'] if c['status']!='verified']
    lines.extend('- '+x for x in (pending+form.get('pending',[]) or ['Không có mục ghi nhận']))
    return '\n'.join(lines)+'\n'


def export_draft(folder, revision, *, policy=None, host_reply=None):
    """Package only selected assets, public copy and a private decision summary."""
    packet,meta,_=inspect_case(folder,revision)
    locked=revision_policy(folder,meta,policy)
    need(policy is None or policy==locked,f'Xung đột policy: revision {locked}, yêu cầu {policy}')
    policy=locked
    result=check(folder,revision,True,policy=policy,host_reply=host_reply)
    need(inspect_case(folder,revision)[0]==packet,'Revision đã đổi khi xuất')
    target=folder/('draft-'+revision+'-'+policy+'.zip')
    assets=album_assets(meta)
    with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for ch,ids in zip(CHANNELS,meta['order']):
            for name,key in [('caption',ch),('comment',ch+'_comment')]:
                z.writestr(f'{ch}/{name}.txt',packet['copies'][key])
            for index,key in enumerate(ids,1):
                a=assets[key]
                path=inside(folder,a.get('file',str(key)+'.webp'))
                data=path.read_bytes()
                need(digest(data)==a['hash'],'Ảnh đổi trong khi xuất')
                z.writestr(f'{ch}/{index:02}'+path.suffix.lower(),data)
        summary=dict(result,revision=revision,destinations=packet['destinations'],
                     notice='Chỉ là bản nháp, cần chủ tài khoản duyệt trước khi đăng')
        if (folder/'blind/packet.json').exists():
            z.writestr('review-summary.md',review_summary(folder,packet,meta,result))
        z.writestr('decision.json',json.dumps(summary,ensure_ascii=False,indent=2))
    return dict(result,draft=str(target))


def main():
    sys.stdout.reconfigure(encoding='utf8')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['prepare','review','final','export'])
    p.add_argument('folder',type=Path)
    p.add_argument('revision')
    p.add_argument('--policy',choices=['standard','strict'])
    p.add_argument('--host-stdin',action='store_true',help='Live host relay only, never read this from the case')
    args = p.parse_args()
    try:
        need(ROOT not in (args.folder.resolve(), *args.folder.resolve().parents), 'Lưu hồ sơ ngoài repo')
        if args.action=='prepare':
            result = prepare(args.folder,args.revision,policy=args.policy)
        else:
            reply=sys.stdin.readline(512) if args.host_stdin else None
            if args.action=='export':
                result=export_draft(args.folder,args.revision,policy=args.policy,host_reply=reply)
            else:
                result = check(args.folder,args.revision,args.action=='final',policy=args.policy,host_reply=reply)
    except (OSError,KeyError,TypeError,ValueError,IndexError,AttributeError) as e:
        result = dict(status='CHƯA ĐỦ HỒ SƠ',error=str(e),publish=False)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status'] in ('ĐẠT PHẢN BIỆN','ĐỦ TRÌNH DUYỆT') else 2


if __name__=='__main__':
    sys.exit(main())
