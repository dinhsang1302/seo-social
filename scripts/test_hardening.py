"""Regression cases first reproduced on 897fdc8. No model or human labels here."""
import unittest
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
        quote = 'Xe M lắp bi gầm '+a+tail+'.'
        raw = quote.encode()
        (self.d/'source.txt').write_bytes(raw)
        self.data['sources'][0]['sha256']=digest(raw)
        group='Bi gầm '+a+tail+' lắp trên xe M.'
        page='Xe M lắp bi gầm '+b+tail+'.'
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
        self.assertEqual(check(self.d,'T').get('assurance'),'NOT_REVIEWED')
        r=self.synthetic_report()
        self.assertEqual(self.review(r).get('assurance'),'DECLARED_ONLY')
        self.assertEqual(self.review(dict(r,mode='human')).get('assurance'),'DECLARED_ONLY')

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
