"""Offline smoke tests, no customer data required."""
import sys, tempfile, json
from pathlib import Path
sys.dont_write_bytecode=True
from social_check import evaluate, scan_voice, hq_name_issue

def test():
    assert scan_voice('Đèn chính. Đèn chính! Đèn chính, đèn chính.')[1]
    assert scan_voice('Lắp gì? Giá bao nhiêu?')[1]
    assert scan_voice('Trả lời nhanh: Xe A')[1]
    assert scan_voice('Xe này màu đỏ. Xe này đi phố.')[0]
    assert not scan_voice('Bi gầm lắp ở đâu?')[1]
    for page in ('Auto365.vn - Trụ Sở Chính', 'Auto365 Trụ Sở Chính'):
        for bad in ('Cùng Auto365 ngắm xe', '#Auto365', 'Auto365 gửi ảnh', 'Auto365.vn'):
            assert hq_name_issue(page,bad)
        assert not hq_name_issue(page,'Auto365 Trụ Sở Chính #Auto365TruSoChinh https://auto365.vn/xe')
    assert not hq_name_issue('Auto365.vn','#Auto365')
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/'page.md').write_text('Xe A thay den',encoding='utf8')
        (d/'group.md').write_text('Why a projector?',encoding='utf8')
        (d/'comments.json').write_text(json.dumps(['https://example.org/a']*2))
        meta=dict(source='https://example.org/a',revision='T',page='P',group='G',order=[[],[]],images=[])
        (d/'draft-T.json').write_text(json.dumps(meta))
        evaluate(d,'T',True)
        p=d/'social-review.json'
        form=json.loads(p.read_text(encoding='utf8'))
        form['reviewer']='test'
        for k,a in form['channels'].items():
            a.update(samples=[k[0].upper()+n for n in ('01','02','03')],lesson='test',readback='test')
            a['gates']=dict.fromkeys(a['gates'],True)
            a['voice_checks']=dict.fromkeys(a['voice_checks'],True)
            a['scores']['voice']=[19,'test']
        def check_voice():
            p.write_text(json.dumps(form),encoding='utf8')
            return evaluate(d,'T',voice=True)
        for key in a['voice_checks']:
            a['voice_checks'][key]=False
            assert check_voice()['issues']
            a['voice_checks'][key]=True
        assert check_voice()['status']=='ĐẠT GIỌNG'
        for a in form['channels'].values():
            for n,v in zip(a['scores'],[20,19,15,8,9,10,5,9]):
                a['scores'][n]=[v,'test']
        def run():
            p.write_text(json.dumps(form),encoding='utf8')
            return evaluate(d,'T')
        assert run()['totals']==dict(page=95,group=95) and not run()['issues']
        for ch in ('page','group'):
            a=form['channels'][ch]
            a['scores']['images'][0]=8
            assert run()['issues']==[f'{ch}: tổng 94 < 95']
            a['scores']['images'][0]=9
            base=a['scores']
            for key, minimum in dict(facts=20,voice=19,seo=13,aeo=8,geo=8).items():
                a['scores']={k:[v,'test'] for k,v in zip(base,[20,20,15,10,10,10,5,10])}
                a['scores']['voice'][0]=19
                a['scores'][key][0]=minimum
                assert not run()['issues']
                a['scores'][key][0]-=1
                assert any(key in x for x in run()['issues'])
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
    print('Social 1.3 OK')

if __name__=='__main__':
    test()
