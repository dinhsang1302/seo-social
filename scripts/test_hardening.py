"""Regression cases first reproduced on 897fdc8. No model or human labels here."""
import unittest
from unittest.mock import patch
from pathlib import Path
import shutil
import subprocess
from evidence import digest, inspect_case, load
from social2 import check
import test_social2 as base
from demo import save


class Hardening(unittest.TestCase):
    setUp=base.Gate.setUp
    synthetic_report=base.Gate.synthetic_report
    review=base.Gate.review
    def fixture(self, model='Z', version='A', shown=None, extra='', second=False):
        self.data.pop('nonfactual',None)
        a = f'{model} bản {version} 5000K'
        b = shown or a
        tail = ' và Q bản C' if second else ''
        need='Vì khó nhìn lề đường, '
        quote = need+'xe M lắp bi gầm '+a+tail+'.'
        raw = quote.encode()
        (self.d/'source.txt').write_bytes(raw)
        self.data['sources'][0]['sha256']=digest(raw)
        group=need+'bi gầm '+a+tail+' lắp trên xe M.'
        page=need+'xe M lắp bi gầm '+b+tail+'.'
        (self.d/'page.md').write_text(page+extra,encoding='utf8')
        (self.d/'group.md').write_text(group,encoding='utf8')
        product=dict(product=model,version=version)
        self.data['products']=[product]
        claim=self.data['claims'][0]
        claim.update(**product,fact=quote,quote=quote,uses=[
            dict(location='page',excerpt=page),dict(location='group',excerpt=group)])
        if second:
            self.data['products'].append(dict(product='Q',version='C'))
            self.data['claims'].append(dict(claim,id='A2',product='Q',version='C'))
        save(self.d,'claims.json',self.data)

    def packet(self):
        return inspect_case(self.d,'T')[0]

    def test_identity(self):
        for model,version,bad in [('Z','A','Z bản B 5000K'),('F10','A','F10 Turbo V2 bản A 5000K'),
                                  ('V20','A','V20L bản A 5000K'),
                                  ('SV3.0 Pro','A','SV3.0 Max bản A 5000K'),
                                  ('M40 Ultra','A','M40 Ultra V2 bản A 5000K'),
                                  ('M40 Ultra V2','A','M40 Ultra bản A 5000K'),
                                  ('F10 Turbo V2','A','F10 bản A 5000K')]:
            with self.subTest(model=model):
                self.fixture(model,version,bad)
                with self.assertRaises(ValueError):
                    self.packet()

    def test_undeclared(self):
        self.fixture(extra=' Tự động chuyển màu theo thời tiết.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_comment_feature(self):
        self.fixture()
        save(self.d,'comments.json',['Tự đổi màu khi trời mưa. '+self.meta['source'],self.meta['source']])
        with self.assertRaises(ValueError):
            self.packet()

    def test_missing_combo(self):
        self.fixture(second=True)
        with self.assertRaises(ValueError):
            self.packet()

    def test_matching_variants(self):
        for model in ['Z','F10 Turbo V2','V20L','SV3.0 Pro','M40 Ultra V2']:
            self.fixture(model)
            self.assertFalse(self.packet()['combo'])

    def test_trust(self):
        self.fixture()
        self.assertEqual(check(self.d,'T').get('assurance'),'UNVERIFIED')
        r=self.synthetic_report()
        self.assertEqual(self.review(r).get('assurance'),'DECLARED_ONLY')
        self.assertEqual(self.review(dict(r,mode='human')).get('assurance'),'DECLARED_ONLY')

    def test_combo_and_accessory(self):
        self.fixture(second=True)
        save(self.d,'draft-T.json',dict(self.meta,combo_products=['Z','Q']))
        self.assertTrue(self.packet()['combo'])
        save(self.d,'draft-T.json',self.meta)
        self.data['products'][1]['role']='accessory'
        save(self.d,'claims.json',self.data)
        with self.assertRaisesRegex(ValueError,'phụ kiện'):
            self.packet()
        self.change_source('Xe M lắp bi gầm Z bản A 5000K và phụ kiện đi kèm Q bản C.')
        self.assertFalse(self.packet()['combo'])

    def change_source(self,quote):
        raw=quote.encode()
        (self.d/'source.txt').write_bytes(raw)
        self.data['sources'][0]['sha256']=digest(raw)
        for c in self.data['claims']:
            c.update(quote=quote,fact=quote)
        save(self.d,'claims.json',self.data)

    def test_alias(self):
        self.fixture(shown='Zen bản A 5000K')
        self.data['products'][0]['aliases']=['Zen']
        save(self.d,'claims.json',self.data)
        with self.assertRaisesRegex(ValueError,'Alias'):
            self.packet()
        self.change_source('Xe M lắp Z bản A 5000K, còn gọi là Zen.')
        self.assertTrue(self.packet()['claims'])

    def test_comparison(self):
        self.fixture(extra=' So với Q bản C, xe dùng Z.')
        self.data['products'].append(dict(product='Q',version='C',role='comparison'))
        url='https://example.org/q'
        text='Q bản C.'
        (self.d/'q.txt').write_bytes(text.encode())
        self.data['sources'].append(dict(self.data['sources'][0],kind='product',url=url,
                                        file='q.txt',sha256=digest(text.encode())))
        self.data['claims'].append(dict(self.data['claims'][0],id='A2',product='Q',version='C',
                                        kind='product',url=url,quote=text,fact=text,scope='Q',
                                        uses=[dict(location='page',excerpt='So với Q bản C, xe dùng Z.')]))
        save(self.d,'claims.json',self.data)
        self.assertFalse(self.packet()['combo'])

    def test_source_identity(self):
        self.fixture()
        self.change_source('Xe M lắp Z bản B 5000K.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_mislinked(self):
        self.fixture(extra=' Tự động chuyển màu theo thời tiết.')
        self.data['claims'][0]['uses'][0]['excerpt']=(self.d/'page.md').read_text(encoding='utf8')
        save(self.d,'claims.json',self.data)
        with self.assertRaisesRegex(ValueError,'chuyển màu'):
            self.packet()

    def test_editorial(self):
        self.fixture(extra=' Màu trắng trông khá đẹp.')
        self.data['nonfactual']=[dict(location='page',text='Màu trắng trông khá đẹp.',kind='opinion')]
        save(self.d,'claims.json',self.data)
        self.assertEqual(self.packet()['sentences'][1]['claim_ids'],[])

    def test_review_veto(self):
        self.fixture()
        report=self.synthetic_report()
        report['coverage']['page.1']['supported']=False
        self.assertEqual(self.review(report)['status'],'CẦN SỬA')

    @unittest.skipUnless(shutil.which('ssh-keygen'), 'OpenSSH unavailable')
    def test_signed_human(self):
        self.signed_case('standard')

    @unittest.skipUnless(shutil.which('ssh-keygen'), 'OpenSSH unavailable')
    def test_signed_strict(self):
        self.signed_case('strict')

    def signed_case(self,requested):
        self.fixture()
        report=dict(self.synthetic_report(policy=requested),mode='human')
        home=self.d.parent
        policy=home/'.seo-social'
        policy.mkdir()
        key=home/'testkey'
        subprocess.run(['ssh-keygen','-q','-t','ed25519','-N','','-f',str(key)],check=True)
        (policy/'allowed_signers').write_text('synthetic-only '+key.with_suffix('.pub').read_text())
        path=self.d/'independent.json'
        save(self.d,path.name,report)
        subprocess.run(['ssh-keygen','-Y','sign','-f',str(key),'-n','seo-social-review',str(path)],check=True)
        with patch.object(Path,'home',return_value=home):
            self.assertEqual(check(self.d,'T')['assurance'],'SIGNED_HUMAN')
            result=check(self.d,'T')
            self.assertEqual(result['status'],'ĐẠT PHẢN BIỆN')
            self.assertEqual(result['policy'],requested)
            report['checks']['geo']='new note'
            self.assertEqual(self.review(report)['assurance'],'DECLARED_ONLY')

    def test_unsigned_final(self):
        self.fixture()
        report=self.synthetic_report()
        self.assertEqual(self.review(report,True)['status'],'CHƯA XÁC THỰC REVIEWER')
        self.assertFalse((self.d/'review-pass.json').exists())

    def test_missing_scan(self):
        self.fixture()
        r=self.synthetic_report()
        r.pop('coverage',None)
        with self.assertRaises(ValueError):
            self.review(r)


if __name__=='__main__':
    unittest.main()
