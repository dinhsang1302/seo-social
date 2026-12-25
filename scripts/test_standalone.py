"""Independent review regressions based on synthetic cases, never model calls."""
import unittest
from evidence import digest
from unittest.mock import patch
import test_hardening as fixtures
from demo import save
from social2 import check,export_draft
import zipfile
import json


class Standalone(unittest.TestCase):
    setUp=fixtures.Hardening.setUp
    fixture=fixtures.Hardening.fixture
    change_source=fixtures.Hardening.change_source
    packet=fixtures.Hardening.packet
    synthetic_report=fixtures.Hardening.synthetic_report

    def test_version_forms(self):
        for text in ['V20L bản A','V20 ver B','bản B V20','V20 đời B','V20 phiên bản B','V20 ver. B']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.fixture('V20',shown=text+' 5000K')
                self.packet()

    def test_alias(self):
        self.fixture('F10 Turbo',shown='F10T bản A 5000K')
        self.data['products'][0]['aliases']=['F10T']
        self.change_source('Xe M lắp bi gầm F10 Turbo bản A 5000K. Còn gọi là F10T.')
        self.packet()

    def test_bad_alias(self):
        self.fixture('V20',shown='Nova ver B 5000K')
        self.data['products'][0]['aliases']=['Nova']
        self.change_source('Xe M lắp V20 bản A 5000K. Còn gọi là Nova.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_extra_model(self):
        self.fixture('V20',shown='V20 bản A 5000K và V30 bản B')
        with self.assertRaises(ValueError):
            self.packet()

    def test_opinion(self):
        s='Cứ gặp mưa là đèn tự ngả vàng.'
        self.fixture(extra=' '+s)
        self.data['nonfactual']=[dict(location='page',text=s,kind='opinion')]
        save(self.d,'claims.json',self.data)
        with self.assertRaises(ValueError):
            self.packet()

    def test_warranty(self):
        self.fixture()
        s='Bảo hành trọn đời.'
        save(self.d,'comments.json',[s+' '+self.meta['source'],self.meta['source']])
        self.data['claims'][0]['uses'].append(dict(location='page_comment',excerpt=s))
        save(self.d,'claims.json',self.data)
        with self.assertRaises(ValueError):
            self.packet()

    def test_unrelated_bracket(self):
        self.fixture('V20',second=True)
        self.data['products'][1].update(role='accessory')
        self.change_source('Xe M lắp V20 bản A 5000K và Q bản C. Pát giữ V20 là pát zin.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_denial(self):
        s='Đèn không chuyển màu.'
        self.fixture(extra=' '+s)
        self.data['claims'][0]['uses'].append(dict(location='page',excerpt=s))
        self.change_source('Xe M lắp Z bản A 5000K. '+s)
        self.packet()
        self.change_source('Xe M lắp Z bản A 5000K. Đèn chuyển màu.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_reader_question(self):
        self.fixture()
        s='Anh em thích lắp kiểu nào?'
        with (self.d/'group.md').open('a',encoding='utf8') as f:
            f.write(' '+s)
        self.data['nonfactual']=[dict(location='group',text=s,kind='editorial')]
        save(self.d,'claims.json',self.data)
        self.packet()

    def test_multi_fact(self):
        self.fixture('V20',shown='V20 bản A 5000K, chống chói tuyệt đối và giữ nguyên bảo hành')
        with self.assertRaises(ValueError):
            self.packet()

    def test_standard_relay(self):
        self.fixture()
        r=self.synthetic_report()
        nonce='1'*64
        r['return_commitment']=digest(nonce.encode())
        save(self.d,'independent.json',r)
        reply=' '.join([r['reviewer'],nonce,digest((self.d/'independent.json').read_bytes())])
        for wrong in (None,'',reply.replace(nonce,'0'*64),reply.replace(r['reviewer'],'other')):
            result=check(self.d,'T',host_reply=wrong)
            self.assertEqual(result['assurance'],'DECLARED_ONLY')
            self.assertFalse(result['eligible'])
        strict=check(self.d,'T',policy='strict',host_reply=reply)
        self.assertEqual(strict['status'],'CHƯA XÁC THỰC REVIEWER')
        self.assertFalse((self.d/'review-pass.json').exists())
        result=check(self.d,'T',host_reply=reply)
        self.assertEqual(result['status'],'ĐẠT PHẢN BIỆN')
        self.assertEqual(result['review_status'],'NATIVE_REVIEWED')
        self.assertEqual(result['assurance'],'HOST_OBSERVED')
        self.assertFalse(result['host_attested'])
        self.assertFalse(result['publish'])
        self.assertFalse(check(self.d,'T',True)['eligible'])
        r['checks']['geo']='replacement'
        save(self.d,'independent.json',r)
        self.assertEqual(check(self.d,'T',host_reply=reply)['assurance'],'DECLARED_ONLY')

    @patch('social2.assurance',return_value='SIGNED_HUMAN')
    def test_signed_rubber_stamp(self,trust):
        self.fixture()
        r=self.synthetic_report()
        r.update(mode='human',checks=dict.fromkeys(r['checks'],'unit test'))
        save(self.d,'independent.json',r)
        self.assertEqual(check(self.d,'T',True)['status'],'CẦN SỬA')

    def test_unreviewed_draft(self):
        self.fixture()
        r=export_draft(self.d,'T')
        self.assertFalse(r['eligible'])
        with zipfile.ZipFile(r['draft']) as z:
            self.assertEqual(len(z.namelist()),9)
            self.assertEqual(z.read('page/01.png'),z.read('group/02.png'))
            self.assertEqual(json.loads(z.read('decision.json'))['assurance'],'UNVERIFIED')
            self.assertNotIn('source.txt',z.namelist())
        with self.assertRaises(FileExistsError):
            export_draft(self.d,'T')

    def test_weak_review(self):
        r=self.synthetic_report()
        save(self.d,'independent.json',r)
        self.assertEqual(check(self.d,'T')['status'],'CẦN SỬA')


if __name__=='__main__':
    unittest.main()
