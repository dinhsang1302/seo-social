"""Synthetic contract tests. No reviewer invoked and no human labels inferred."""
from copy import deepcopy
import json
import sys
import tempfile
import unittest
from unittest.mock import patch
from datetime import date, timedelta
from pathlib import Path

from PIL import Image
from jsonschema import Draft202012Validator

from evidence import ROOT, digest, load, photos
from social_check import MAX, DEPTH_KEYS, SEO, evaluate, scan_voice
from social2 import prepare, check, MISSING, reconcile
from benchmark import benchmark
from local import cache, connect, lookup, recall, record
from route import route, ROUTES
sys.path.insert(0,str(ROOT/'examples'))
from demo import demo, save


class Gate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)/'test'
        demo(self.d)
        self.data = load(self.d/'claims.json')
        self.meta = load(self.d/'draft-T.json')

    def synthetic_report(self,policy='standard'):
        packet = prepare(self.d,'T',policy=policy)
        checks = load(ROOT/'schemas/review.json')['properties']['checks']['required']
        units=load(self.d/'blind/packet.json')['sentences']
        coverage={s['id']:dict(kind='technical' if s['claim_ids'] else 'opinion',
                   claim_ids=s['claim_ids'],supported=True,reason='synthetic') for s in units}
        notes={k:'fixture '+k for k in checks}
        notes.update(technical='A1 đối chiếu bản A',value='page.1 cấu hình',aeo='group.1 vị trí')
        experience={}
        for ch in ('page','group'):
            ids=[s['id'] for s in units if s['id'].startswith(ch+'.')]
            rubric=dict.fromkeys(('need','fit','benefit','use'),ids[0])
            rubric['closing']=ids[-1]
            experience[ch]=dict(rubric=rubric,opening=ids[0],pain='khó nhìn lề đường',basis='vehicle',claim_id='A1',body=ids[0],ending=ids[-1],reason='synthetic',passed=True)
        grading={}
        for ch, ex in experience.items():
            scores={name:[cap,ch+' '+name] for name,cap in MAX.items()}
            scores['facts'][1]='A1 fixture'
            scores['images'][1]='1 cos, 2 pha'
            scores['depth'][1]=ex['opening']+' '+ex['body']+' '+ex['ending']
            grading[ch]=dict(scores=scores,seo_detail={k:[v,k] for k,v in SEO.items()},
                             depth_detail=dict.fromkeys(DEPTH_KEYS,2))
        return dict(grading=grading,rubric='2.0',experience=experience,unsupported_claims=[],combination={},coverage=coverage,token=packet['token'],mode='native',reviewer='synthetic-only',decision='accept',
                    checks=notes,findings=[],
                    claims=[dict(id='A1',result='confirmed',reason='unit test')],
                    images=[dict(sha256=i['hash'],beam=i['beam'],case_match='yes',
                                 conditions='same',observation='unit test') for i in self.meta['images']])

    def review(self,r,final=False):
        save(self.d,'independent.json',r)
        return check(self.d,'T',final)

    def test_minimum_before_sum(self):
        r=self.synthetic_report()
        form={'channels':deepcopy(r['grading'])}
        form['channels']['group']['scores']['depth'][0]=3
        r['grading']['group']['scores']['images'][0]=5
        result=reconcile(form,r)
        self.assertEqual(result['channels']['page']['total'],100)
        self.assertEqual(result['channels']['group']['total'],94)
        self.assertIn('group: tổng nghiệm thu 94 < 95',result['issues'])
        r['grading']['group']['scores']['images'][0]=6
        self.assertFalse(reconcile(form,r)['issues'])

    def test_reviewer_floor_and_deductions(self):
        r=self.synthetic_report()
        form={'channels':deepcopy(r['grading'])}
        r['grading']['page']['scores']['voice']=[18,'Lặp cụm']
        result=reconcile(form,r)
        self.assertEqual(result['channels']['page']['total'],98)
        self.assertIn('page: voice 18 < 19',result['issues'])
        self.assertEqual(result['channels']['page']['reviewer']['voice'][1],'Lặp cụm')

    def test_reviewer_ballot_required(self):
        original=self.synthetic_report()
        for key in ('grading','rubric'):
            r=deepcopy(original)
            del r[key]
            with self.assertRaises(ValueError):
                self.review(r)
        for value in (True, 13, -1, 8.5):
            r=deepcopy(original)
            r['grading']['page']['scores']['seo'][0]=value
            with self.assertRaises(ValueError):
                self.review(r)
        original['grading']['page']['scores']['seo']=[11,' ']
        with self.assertRaises(ValueError):
            self.review(original)

    def test_reviewer_breakdown_and_old_form(self):
        r=self.synthetic_report()
        r['grading']['group']['seo_detail']['intent'][0]=1
        self.assertIn('group: điểm SEO reviewer không khớp',self.review(r)['issues'])
        evaluate(self.d,'T',True)
        form=load(self.d/'social-review.json')
        form['rubric']='1.4'
        save(self.d,'social-review.json',form)
        with self.assertRaisesRegex(ValueError,'2.0'):
            evaluate(self.d,'T')

    def test_blind(self):
        save(self.d,'social-review.json',dict(score='SECRET'))
        prepare(self.d,'T')
        packet = load(self.d/'blind/packet.json')
        self.assertNotIn('SECRET',str(packet))
        self.assertNotIn('demo-writer',str(packet))
        self.assertNotIn('verified',str(packet))
        self.assertNotIn('beam',str(packet))
        self.assertEqual(len(list((self.d/'blind').glob('*.txt'))),1)
        self.assertEqual(check(self.d,'T',True)['status'],MISSING)
        self.assertEqual([x['id'] for x in packet['albums']],[1,2,2,1])

    def test_illustration_without_exif(self):
        for item in self.meta['images']:
            with Image.open(self.d/item['file']) as im:
                self.assertFalse(im.getexif())
        r=self.synthetic_report()
        baseline=None
        for vote in (None,'unknown','na','same','different'):
            for image in r['images']:
                if vote is None:
                    image.pop('conditions',None)
                else:
                    image['conditions']=vote
            pairs=self.review(r)['beam_pairs']
            self.assertEqual(pairs['page']['status'],'MATCHED')
            self.assertEqual(pairs['page'],pairs['group'])
            baseline=baseline or pairs
            self.assertEqual(pairs,baseline)

    def test_unconfirmed_illustrations(self):
        original=self.synthetic_report()
        for field,value,status in [('case_match','unknown','UNVERIFIED_CASE'),
                                   ('case_match','no','UNVERIFIED_CASE'),
                                   ('beam','unknown','UNVERIFIED_BEAM'),
                                   ('beam','pha','UNVERIFIED_BEAM')]:
            r=deepcopy(original)
            r['images'][0][field]=value
            self.assertEqual(self.review(r)['beam_pairs']['page']['status'],status)

    def test_missing_or_duplicate_review(self):
        original=self.synthetic_report()
        for duplicate in (True,False):
            r=deepcopy(original)
            r['images'].pop()
            if duplicate:
                r['images'].append(dict(r['images'][0],observation='second vote'))
            self.assertEqual(self.review(r)['beam_pairs']['group']['status'],'UNVERIFIED_PAIR')

    def test_group_uses_different_photo(self):
        path=self.d/'3.png'
        Image.new('RGB',(320,180),'blue').save(path)
        self.meta['images'].append(dict(id=3,file='3.png',beam='pha',hash=digest(path.read_bytes())))
        self.meta['order'][1]=[1,3]
        save(self.d,'draft-T.json',self.meta)
        r=self.synthetic_report()
        r['images'][-1]['case_match']='no'
        pairs=self.review(r)['beam_pairs']
        self.assertEqual(pairs['page']['status'],'MATCHED')
        self.assertEqual(pairs['group']['status'],'UNVERIFIED_CASE')

    def test_vision(self):
        r=self.synthetic_report()
        for field,value in [('beam','pha'),('case_match','unknown'),('sha256','0'*64)]:
            a=r['images'][0]
            old=a[field]
            a[field]=value
            self.assertTrue(self.review(r)['issues'])
            a[field]=old
        r['images']=[]
        self.assertTrue(self.review(r)['issues'])

    def test_review(self):
        r=self.synthetic_report()
        with self.assertRaises(ValueError):
            self.review(dict(r,reviewer='demo-writer'))
        with self.assertRaises(ValueError):
            self.review(dict(r,checks={}))
        self.assertTrue(self.review(dict(r,decision='reject'))['issues'])
        r['claims'][0]['result']='uncertain'
        self.assertTrue(self.review(r)['issues'])
        r['findings']=[dict(location='page',quote='invented',severity='block',reason='test')]
        with self.assertRaises(ValueError):
            self.review(r)

    @patch('social2.assurance',return_value='SIGNED_HUMAN')
    def test_pass_and_veto(self,trust):
        # Deliberately simulated acceptance for plumbing tests only.
        page=self.d/'page.md'
        page.write_text(page.read_text(encoding='utf8').split('. ')[0]+'.',encoding='utf8')
        self.data.pop('nonfactual')
        prefix='Vì khó nhìn lề đường, '
        for use in self.data['claims'][0]['uses']:
            path=self.d/(use['location']+'.md')
            use['excerpt']=prefix+use['excerpt']
            path.write_text(prefix+path.read_text(encoding='utf8'),encoding='utf8')
        claim=self.data['claims'][0]
        claim['fact']=claim['quote']=prefix+claim['quote']
        (self.d/'source.txt').write_bytes(claim['quote'].encode())
        self.data['sources'][0]['sha256']=digest(claim['quote'].encode())
        save(self.d,'claims.json',self.data)
        r=self.synthetic_report()
        # Reviewer deductions in a different category must survive final().
        r['grading']['group']['scores']['need']=[7,'synthetic missing context']
        r['mode']='human'
        r['images'][0].pop('conditions')
        r['images'][1]['conditions']='unknown'
        self.assertFalse(self.review(r)['issues'])
        evaluate(self.d,'T',True)
        form=load(self.d/'social-review.json')
        form['reviewer']='demo-writer'
        for k,a in form['channels'].items():
            a.update(samples=[k[0].upper()+n for n in ('01','02','03')],lesson='test',
                     readback='test',warning_review='test')
            a['gates']=dict.fromkeys(a['gates'],True)
            a['seo_plan']=dict(angle='service' if k=='page' else 'community',industry='đèn',
                               need='test',primary='test',secondary='test',tag_reason='test')
            a['voice_checks']=dict.fromkeys(a['voice_checks'],True)
            a['scores']['voice']=[19,'test']
        save(self.d,'social-review.json',form)
        self.assertEqual(evaluate(self.d,'T',voice=True)['status'],'ĐẠT GIỌNG')
        for ch,a in form['channels'].items():
            a['seo_detail']={k:[v,'test'] for k,v in SEO.items()}
            for n,v in zip(a['scores'],[20,19,12,7,7,8,10,5,7]):
                a['scores'][n]=[v,'test' if n=='voice' else k+' '+n]
            a['scores']['facts'][1]='A1 đúng xe '+a['seo_plan']['angle']
            a['depth_detail']=dict.fromkeys(a['depth_detail'],2)
            a['scores']['depth'][1]=ch+'.1 fixture'
            a['scores']['images'][1]='Ảnh 1 cos, 2 pha '+a['seo_plan']['angle']
        save(self.d,'social-review.json',form)
        result=check(self.d,'T',True)
        self.assertEqual(result['self_check']['totals'],dict(page=95,group=95))
        self.assertEqual(result['grading']['channels']['group']['total'],94)
        self.assertFalse(result['eligible'])
        self.assertEqual(result['status'],'CẦN SỬA')
        # A different synthetic writer ballot gives a passing 95 after minima.
        form['channels']['group']['scores']['images'][0]=8
        save(self.d,'social-review.json',form)
        result=check(self.d,'T',True)
        self.assertEqual(result['grading']['channels']['group']['total'],95)
        self.assertEqual(result['status'],'ĐỦ TRÌNH DUYỆT')
        self.assertFalse(result['publish'])
        trust.return_value='DECLARED_ONLY'
        self.assertEqual(self.review(r,True)['status'],'CHƯA XÁC THỰC REVIEWER')
        trust.return_value='SIGNED_HUMAN'
        r['findings']=[dict(location='page',quote='bi gầm',reason='unit test',severity='block')]
        self.assertTrue(self.review(r,True)['issues'])
        r['findings'][0]['severity']='note'
        with self.assertRaises(ValueError):
            self.review(r,True)

    def test_claims(self):
        for k,v in [('kind','measurement'),('scope','wrong'),('version','B'),('quote','fake'),
                    ('status','pending'),('verified_on','2000-01-01'),('uses',[])]:
            item=dict(self.data['claims'][0],**{k:v})
            save(self.d,'claims.json',dict(self.data,claims=[item]))
            with self.subTest(k=k), self.assertRaises(ValueError):
                prepare(self.d,'T')
        save(self.d,'claims.json',self.data)
        (self.d/'source.txt').write_bytes(b'changed')
        with self.assertRaises(ValueError):
            prepare(self.d,'T')

    def test_comment_number(self):
        save(self.d,'comments.json',['Đo 90W '+self.meta['source'],self.meta['source']])
        with self.assertRaisesRegex(ValueError,'90w'):
            prepare(self.d,'T')

    def test_manufacturer(self):
        for a in self.data['sources']+self.data['claims']:
            a['kind']='manufacturer'
        save(self.d,'claims.json',self.data)
        with self.assertRaisesRegex(ValueError,'lời hãng'):
            prepare(self.d,'T')

    def test_reordered(self):
        r=self.synthetic_report()
        self.meta['order'][1].reverse()
        save(self.d,'draft-T.json',self.meta)
        with self.assertRaisesRegex(ValueError,'Gói phản biện'):
            self.review(r)

    def test_provenance(self):
        raw=b'<img src="/1.png"><img data-src="/2.png">'
        (self.d/'source.html').write_bytes(raw)
        self.meta.update(image_source_html='source.html',website_html=digest(raw))
        for i in self.meta['images']:
            i['url']='https://example.org/'+i['file']
        self.assertEqual(photos(self.d,self.meta)[0]['listed_in'],self.meta['source'])
        self.meta['images'][0]['url']='https://example.org/unknown'
        with self.assertRaisesRegex(ValueError,'URL ảnh'):
            photos(self.d,self.meta)

    def test_decode(self):
        p=self.d/'1.png'
        with Image.open(p) as im:
            im.save(self.d/'2.png',compress_level=0)
        with self.assertRaisesRegex(ValueError,'Trùng điểm ảnh'):
            photos(self.d,self.meta)
        self.meta['images'][0]['size']=[1,1]
        with self.assertRaisesRegex(ValueError,'kích thước'):
            photos(self.d,self.meta)
        Image.new('RGB',(320,180)).save(p,'JPEG')
        with self.assertRaisesRegex(ValueError,'định dạng'):
            photos(self.d,self.meta)
        self.meta['images'][1]['hash']=digest((self.d/'2.png').read_bytes())
        p.write_bytes(b'not a picture')
        self.meta['images'][0]['hash']=digest(p.read_bytes())
        save(self.d,'draft-T.json',self.meta)
        with self.assertRaises(OSError):
            prepare(self.d,'T')

    def test_memory(self):
        with self.assertRaises(ValueError):
            connect(ROOT)
        db=connect(self.d)
        self.addCleanup(db.close)
        item=load(ROOT/'examples/memory.json')
        record(db,item)
        record(db,dict(item,status='situational'))
        self.assertFalse(recall(db,item)['guidance'])
        i=record(db,dict(item,status='approved'))
        self.assertEqual(recall(db,item)['guidance'][0]['id'],i)
        record(db,dict(item,status='rejected',supersedes=i))
        self.assertFalse(recall(db,item)['guidance'])
        record(db,dict(item,kind='content',status='approved',edited='sample'))
        self.assertEqual(len(recall(db,item)['samples']),1)
        self.assertFalse(recall(db,dict(item,brand='other'))['samples'])

    def test_cache(self):
        db=connect(self.d)
        self.addCleanup(db.close)
        item=dict(product='Z',version='A',source='test',url=self.meta['source'],
                  captured=date.today().isoformat(),file='source.txt',facts=dict(color='5000K'))
        cache(db,item,self.d)
        self.assertEqual(lookup(db,item,self.d)['state'],'verified')
        self.assertEqual(lookup(db,dict(item,version='B'),self.d)['state'],'missing')
        (self.d/'source.txt').write_bytes(b'4300K')
        self.assertEqual(lookup(db,item,self.d)['state'],'recheck')
        item['facts']['color']='4300K'
        self.assertIn('conflict',cache(db,item,self.d)['alerts'])
        self.assertEqual(cache(db,item,self.d)['state'],'recheck')
        self.assertEqual(cache(db,dict(item,resolution='test'),self.d)['state'],'verified')
        with self.assertRaises(ValueError):
            cache(db,dict(item,captured=str(date.today()-timedelta(days=31))),self.d)

    def test_benchmark(self):
        path=ROOT/'examples/synthetic.json'
        samples=benchmark(path)
        self.assertEqual(len(samples),9)
        self.assertNotIn('label',str(samples))
        save(self.d,'guesses.json',dict.fromkeys(samples,'pass'))
        self.assertEqual(benchmark(path,self.d/'guesses.json')['correct'],1)
        save(self.d,'real.json',load(path))
        with self.assertRaises(ValueError):
            benchmark(self.d/'real.json')

    def test_history(self):
        from local import run
        db=connect(self.d)
        self.addCleanup(db.close)
        def call(action,name):
            return run(db,action,ROOT/'examples'/(name+'.json'))
        call('profile','profile')
        self.assertEqual(call('voice','post')['brand'],'Demo')
        with self.assertRaises(ValueError):
            call('performance','performance')
        call('post','post')
        with self.assertRaises(ValueError):
            call('post','post')
        self.assertEqual(call('duplicate','post')[0]['score'],1)
        call('performance','performance')
        with self.assertRaises(ValueError):
            call('performance','performance')
        self.assertEqual(call('outcomes','post')['snapshots'][0]['metrics']['leads'],2)
        from outcomes import handle
        self.assertIsNone(handle(db,'voice',dict(brand='Demo',channel='group')))
        self.assertFalse(handle(db,'duplicate',dict(brand='Other',case_id='M1',caption='Xe M')))

    def test_schemas(self):
        for path in (ROOT/'schemas').glob('*.json'):
            Draft202012Validator.check_schema(load(path))

    def test_light_colour_wording(self):
        for caption in ('Mặt đường phía trước giờ sáng trắng.',
                        'Bật cos là thấy phần đường ngay trước xe sáng trắng.',
                        'Khi bật bi gầm, mặt đường hai bên sáng vàng.'):
            with self.subTest(caption=caption):
                self.assertTrue(scan_voice(caption)[1])
        for caption in ('Bóng LED cho ánh sáng trắng 6000K.',
                        'Mặt đường được chiếu bằng ánh sáng trắng.',
                        'Đèn gầm 4300K cho ánh sáng vàng nắng.',
                        'Ánh sáng trắng giúp dễ nhận ra vạch kẻ trên mặt đường.'):
            self.assertFalse(scan_voice(caption)[1])

    def test_lighting_voice_examples(self):
        for ch in ('page','group','both'):
            voice='\n'.join(route('write','lighting',ch)['voice'])
            self.assertIn('bi gầm',voice)
            self.assertIn('bi pha',voice)
            examples=[line[2:] for line in voice.splitlines() if line.startswith('> ')]
            self.assertEqual(len(examples),4 if ch=='both' else 2)
            for example in examples:
                self.assertEqual(scan_voice(example),([],[]),example)
            for code,channel in [('P06','page'),('G06','group'),('G07','group')]:
                self.assertEqual('### '+code+' ' in voice, ch in ('both',channel))
        for task,job in [('search','lighting'),('write','film'),('write','other')]:
            self.assertNotIn('Màu đèn và tầm nhìn',str(route(task,job,'both')['voice']))

    def test_routing(self):
        for task in ROUTES:
            for job in ('lighting','film'):
                r=route(task,job,'page')
                self.assertNotIn('## Group',str(r['voice']))
                self.assertNotIn('### 5.' if job=='lighting' else '### 6.',str(r['writer']))


if __name__=='__main__':
    unittest.main()
