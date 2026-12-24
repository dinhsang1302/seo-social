"""Offline smoke tests, no customer data required."""
import sys, tempfile, json
from pathlib import Path
sys.dont_write_bytecode=True
from social_check import evaluate

def test():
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
            for n,v in zip(a['scores'],[20,17,13,8,8,10,5,9]):
                a['scores'][n]=[v,'test']
        def run():
            p.write_text(json.dumps(form),encoding='utf8')
            return evaluate(d,'T')
        assert run()['totals']==dict(page=90,group=90) and not run()['issues']
        for ch in ('page','group'):
            a=form['channels'][ch]
            for key in ('facts','voice','seo','aeo','geo','images'):
                a['scores'][key][0]-=1
                if key!='images':a['scores']['images'][0]+=1
                assert any(key in x if key!='images' else '89' in x for x in run()['issues'])
                if key!='images':a['scores']['images'][0]-=1
                a['scores'][key][0]+=1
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
    print('Social 1.1 OK')

if __name__=='__main__':
    test()
