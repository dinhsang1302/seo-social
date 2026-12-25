"""Offline smoke tests, no customer data required."""
import base64, hashlib, sys, tempfile, json
from pathlib import Path
sys.dont_write_bytecode=True
from cases import Cases, parse_case_date
from social_check import snapshot, lighting_content, evaluate, handover_ending, scan_voice, hq_name_issue, SEO, lighting_issues, combo_ok, mentions_cost

def test():
    assert parse_case_date('25/12/2026')=='2026-12-25'
    assert parse_case_date('25/12/2026 08:15')=='2026-12-25T08:15'
    assert parse_case_date('2026-12-25')=='2026-12-25'
    parser=Cases()
    for i,raw in enumerate(['31/02/2026','', '25/12/2026','26/12/2026 10:30']):
        parser.feed(f'<a class="nr-case" href="/xe-{i}"><time>{raw}</time></a>')
    assert len(parser.skipped)==2 and len(parser.rows)==2
    assert lighting_content('VF 7 lắp bi gầm') and lighting_content('#LapBiGamVF7')
    assert not lighting_content('Dán phim, không có đèn báo lỗi trên màn hình.')
    assert not lighting_content('https://example.org/#DoDen')

    assert scan_voice('Khi thử tại xưởng, đèn gầm lên pha cùng đèn chính.')[0]
    assert not scan_voice('Bật pha, đèn gầm cũng lên pha cùng đèn chính.')[0]
    assert not scan_voice('Ảnh trên bảng căn đèn tại xưởng.')[1]
    assert handover_ending('Đây là phần anh em nên kiểm tra kỹ khi nhận xe.\n\n#VF7')
    assert not handover_ending('Khi bàn giao, kỹ thuật viên kiểm tra góc chiếu.')
    assert not handover_ending('Cặp bi gầm cũng lên pha cùng đèn theo xe.')
    for phrase in ('Giá từng bộ','Chi phí hoàn thiện','chưa gồm VAT','6.000.000đ','Xem bảng giá','6 triệu đồng'):
        assert mentions_cost(phrase)
    assert not mentions_cost('Giá đỡ. Đánh giá ánh sáng 5500K, 45W/đèn https://example.org/chi-phí')
    proof=dict(quote='một đoạn', evidence='nguồn', verified=True)
    assert combo_ok(proof,'Có một đoạn trong bài')
    assert not combo_ok(proof,'Nội dung khác')
    assert not combo_ok(None,'')
    for key in proof:
        assert not combo_ok({k:v for k,v in proof.items() if k!=key},proof['quote'])
    assert scan_voice('Đèn chính. Đèn chính! Đèn chính, đèn chính.')[1]
    assert scan_voice('Lắp gì? Giá bao nhiêu?')[1]
    assert scan_voice('Trả lời nhanh: Xe A')[1]
    assert scan_voice('Xe này màu đỏ. Xe này đi phố.')[0]
    assert not scan_voice('Bi gầm lắp ở đâu?')[1]
    for caption in ('Hai tấm cuối chụp ngoài đường.', 'Ảnh thứ hai là xe cũ.', 'Hình số 4'):
        assert scan_voice(caption)[1]
    assert scan_voice('Để ý tấm ảnh lúc xe về')[0]
    assert not scan_voice('Ảnh hưởng đến vùng sáng gần đầu xe.')[1]
    for page in ('Auto365.vn - Trụ Sở Chính', 'Auto365 Trụ Sở Chính'):
        for bad in ('Cùng Auto365 ngắm xe', '#Auto365', 'Auto365 gửi ảnh', 'Auto365.vn'):
            assert hq_name_issue(page,bad)
        assert not hq_name_issue(page,'Auto365 Trụ Sở Chính #Auto365TruSoChinh https://auto365.vn/xe')
    assert not hq_name_issue('Auto365.vn','#Auto365')
    pair=[dict(hash='a',beam='cos'),dict(hash='b',beam='pha')]
    assert not lighting_issues(pair,'4300K',[4300])
    assert lighting_issues(pair,'4300K và 5500 K',[4300])
    assert lighting_issues(pair[:1],'',[]) and lighting_issues(pair[1:],'',[])
    assert lighting_issues([pair[0],dict(hash='a',beam='pha')],'',[])
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/'page.md').write_text('Xe A dán phim',encoding='utf8')
        (d/'group.md').write_text('Chọn phim cho kính lái',encoding='utf8')
        (d/'comments.json').write_text(json.dumps(['https://example.org/a']*2))
        # One tiny PNG shared across channels, never twice in a single album.
        png=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=')
        (d/'a.png').write_bytes(png)
        photo=dict(id=1,file='a.png',hash=hashlib.sha256(png).hexdigest())
        meta=dict(source='https://example.org/a',revision='T',page='P',group='G',order=[[1],[1]],images=[photo])
        manifest=d/'draft-T.json'
        def invalid_album(reason, **fields):
            manifest.write_text(json.dumps(dict(meta,**fields)))
            try:
                evaluate(d,'T',True)
            except ValueError as exc:
                assert reason in str(exc), exc
            else:
                raise AssertionError(reason)
            assert not (d/'social-review.json').exists()
        invalid_album('page: album',order=[[],[]],images=[])
        invalid_album('page: album',order=[[],[1]])
        invalid_album('group: album',order=[[1],[]])
        invalid_album('danh sách ảnh',images=[])
        invalid_album('hai album',order=[[1]])
        invalid_album('thiếu ID',order=[[1],[2]])
        invalid_album('bị trùng',images=[photo,photo])
        invalid_album('bị trùng',order=[[1,1],[1]])
        invalid_album('không hợp lệ',order=[[True],[1]])
        invalid_album('trùng nội dung',order=[[1,2],[1]],images=[photo,dict(photo,id=2)])
        invalid_album('ngoài thư mục',images=[dict(photo,file='../a.png')])
        invalid_album('thiếu tệp',images=[dict(photo,file='missing.png')])
        invalid_album('Sai ảnh',images=[dict(photo,hash='wrong')])
        (d/'empty.png').write_bytes(b'')
        invalid_album('tệp ảnh rỗng',images=[dict(photo,file='empty.png',hash=hashlib.sha256(b'').hexdigest())])
        manifest.write_text(json.dumps(meta))
        evaluate(d,'T',True)
        p=d/'social-review.json'
        form=json.loads(p.read_text(encoding='utf8'))
        form['reviewer']='test'
        for k,a in form['channels'].items():
            a.update(samples=[k[0].upper()+n for n in ('01','02','03')],lesson='test',readback='test')
            a['gates']=dict.fromkeys(a['gates'],True)
            a['seo_plan']=dict(angle='service' if k=='page' else 'community',industry='phim',
                               need='lắp gì',primary='phim xe A',secondary='kính lái',tag_reason='không cần thẻ')
            a['voice_checks']=dict.fromkeys(a['voice_checks'],True)
            a['scores']['voice']=[19,'test']
        def check_voice():
            p.write_text(json.dumps(form),encoding='utf8')
            return evaluate(d,'T',voice=True)
        def reject(fn,reason):
            try:fn()
            except ValueError as exc:
                assert reason in str(exc), exc
                return
            raise AssertionError(reason)
        a['seo_plan']['primary']=''
        reject(check_voice,'kế hoạch SEO')
        a['seo_plan']['primary']='phim xe A'
        a['seo_detail']['intent']=[3,'test']
        reject(check_voice,'trước điểm SEO')
        a['seo_detail']['intent']=[None,'']
        for key in a['voice_checks']:
            a['voice_checks'][key]=False
            assert check_voice()['issues']
            a['voice_checks'][key]=True
        # Wrong industry and no lighting flag must not skip either album.
        caption=d/'page.md'
        original=caption.read_text(encoding='utf8')
        caption.write_text('Xe A lắp bi gầm 5500K',encoding='utf8')
        original_sig=form['fingerprint']
        form['fingerprint']=snapshot(d,'T')[0]
        errors=check_voice()['issues']
        for channel in ('page','group'):
            assert any(e.startswith(channel+': Album đèn') for e in errors)
        assert not (d/'voice-pass.json').exists()
        caption.write_text(original,encoding='utf8')
        form['fingerprint']=original_sig
        assert check_voice()['status']=='ĐẠT GIỌNG'
        for a in form['channels'].values():
            a['seo_detail']={k:[v,'test'] for k,v in SEO.items()}
            for n,v in zip(a['scores'],[20,19,12,7,7,8,10,5,7]):
                a['scores'][n]=[v,'test']
        def run():
            p.write_text(json.dumps(form),encoding='utf8')
            return evaluate(d,'T')
        a['seo_plan']['angle']='product'
        reject(run,'--voice')
        a['seo_plan']['angle']='community'
        for key,v in SEO.items():
            a['seo_detail'][key]=[v+1,'test']
            reject(run,'SEO '+key)
            a['seo_detail'][key]=[v,'']
            reject(run,'SEO '+key)
            a['seo_detail'][key]=[v,'test']
        a['seo_detail']['intent'][0]=1
        reject(run,'tổng 6 mục')
        a['seo_detail']['intent'][0]=2
        assert run()['totals']==dict(page=95,group=95) and not run()['issues']
        manifest.write_text(json.dumps(dict(meta,order=[[1],[]])))
        reject(check_voice,'group: album')
        reject(run,'group: album')
        manifest.write_text(json.dumps(meta))
        for ch in ('page','group'):
            a=form['channels'][ch]
            a['scores']['images'][0]=6
            assert run()['issues']==[f'{ch}: tổng 94 < 95']
            a['scores']['images'][0]=7
            base=a['scores']
            for key, minimum in dict(facts=20,voice=19,seo=11,aeo=7,geo=7).items():
                a['scores']={k:[v,'test'] for k,v in zip(base,[20,20,12,8,8,8,10,6,8])}
                a['scores']['voice'][0]=19
                a['scores'][key][0]=minimum
                if key=='seo': a['seo_detail']['vehicle_service'][0]=1
                assert not run()['issues']
                a['scores'][key][0]-=1
                if key=='seo': a['seo_detail']['vehicle_service'][0]=0
                assert any(key in x for x in run()['issues'])
                a['seo_detail']['vehicle_service'][0]=2
            a['scores']=base
        a['gates']['claims']=False
        form['rewrites']=['a','b','c']
        assert run()['status']=='DỪNG TỰ SỬA'
        a['gates']['claims']=True
        assert run()['status']=='ĐỦ TRÌNH DUYỆT'
        form['rewrites'].append('d')
        for action in ('four','dup','channel','changed'):
            if action=='dup':
                form['rewrites']=[]
                a['samples']=['G01']*3
            if action=='channel':a['samples']=['G01','G02','P03']
            if action=='changed':
                a['samples']=['G01','G02','G03']
                (d/'page.md').write_text('changed')
            try:run()
            except ValueError:continue
            raise AssertionError(action)
    print('Social 2.0 OK')

if __name__=='__main__':
    test()
