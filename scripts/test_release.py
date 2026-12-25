"""Release regressions. Synthetic inputs only, no platform sessions."""
import unittest
import zipfile
import test_hardening as fixtures
from demo import save
from identity import check_model, unknown_models, accessory_evidence, match
from evidence import digest, load
from coverage_map import verify_facets
from social2 import prepare, check, export_draft

MODEL = dict(product='V20', version='A', aliases=['Nova'])


class Release(unittest.TestCase):
    setUp = fixtures.Hardening.setUp
    fixture = fixtures.Hardening.fixture
    packet = fixtures.Hardening.packet
    change_source = fixtures.Hardening.change_source
    synthetic_report = fixtures.Hardening.synthetic_report

    def test_wrong_version(self):
        for t in ('Phiên bản B của V20', 'V20 (B)', 'Nova (bản B)', 'bản B cho Nova',
                  'V20 phiên bản là B', 'V20 (C) và Q bản C', '(B) V20'):
            with self.subTest(t=t), self.assertRaises(ValueError):
                check_model(t+' 5000K', MODEL)

    def test_boundaries(self):
        for t in ('Q bản C. V20 bản A','Q bản C, V20 bản A','Q bản C và V20 bản A',
                  'Q bản C; Nova (A)', 'So với Q bản C, V20 bản A', 'V20 (5000K)',
                  'Q bản C\nV20 bản A', 'V20 (ánh sáng trắng)'):
            with self.subTest(t=t):
                check_model(t, MODEL)
        for t in ('phiên bản A của V20', 'Nova (A)', 'bản A V20'):
            with self.subTest(t=t):
                self.assertTrue(match(t, MODEL, True))
        self.assertFalse(match('V20. A', MODEL, True))

    def test_standards(self):
        data=dict(vehicle='VF7',products=[MODEL])
        for t in ('IP67','IP68','IP69K','IPX8','IP6X','IP65','IP54','IP6K9K'):
            with self.subTest(t=t):
                unknown_models(data,dict(page='VF7 dùng V20 đạt chuẩn '+t))
        for t in ('IP88','IP680','IP69Max','V21','V20L','Q bản C'):
            with self.subTest(t=t), self.assertRaises(ValueError):
                unknown_models(data,dict(group='V20 bản A và '+t))

    def test_accessory(self):
        items=[dict(product=x,version='A') for x in ('Z','X')]
        q=dict(product='Q',version='C',role='accessory')
        for quote in ('Z bản A và X bản A dùng pát Q bản C cho X.',
                      'Z và X dùng pát Q bản C dành cho X.'):
            self.assertTrue(accessory_evidence(dict(q,accessory_of='X'),items,[quote]))
            self.assertFalse(accessory_evidence(dict(q,accessory_of='Z'),items,[quote]))
        self.assertFalse(accessory_evidence(dict(q,accessory_of='X'),items,['Z và X dùng pát Q.']))

    def test_polarity(self):
        for yes,no in [('Giữ nguyên bảo hành','Không giữ nguyên bảo hành'),
                       ('Có bảo hành','Không có bảo hành'),
                       ('Được bảo hành','Không được bảo hành'),
                       ('Có thể đổi màu','Không thể đổi màu'),
                       ('Ảnh hưởng hệ thống điện','Không ảnh hưởng hệ thống điện'),
                       ('Hỗ trợ sạc','Không hỗ trợ sạc'),
                       ('Tương thích với xe','Không tương thích với xe'),
                       ('Đã xác nhận','Chưa được xác minh'),
                       ('Có cảm biến','Không có cảm biến')]:
            for a,b in [(yes,no),(no,yes)]:
                with self.subTest(a=a):
                    verify_facets(a,{'C':dict(quote=a)},'page')
                    with self.assertRaises(ValueError):
                        verify_facets(a,{'C':dict(quote=b)},'page')
        verify_facets('Giữ nguyên bảo hành.',{'C':dict(quote='Không đổi màu nhưng giữ nguyên bảo hành.')},'page')
        with self.assertRaises(ValueError):
            verify_facets('Có thể đổi màu',{'C':dict(quote='Không thể đổi màu, có bảo hành.')},'page')

    def test_risk(self):
        for t in ('Không gây chói cho xe đối diện.', 'Không ảnh hưởng hệ thống điện nguyên bản.',
                  'Không phát sinh lỗi trên xe.', 'Tăng sáng gấp đôi.', 'Chiếu xa hơn dù không có số đo.',
                  'Đèn đổi sắc khi trời đổ mưa.', 'Anh em thích lắp kiểu nào để xe sáng gấp đôi?',
                  'Chiếu xa hơn.', 'Độ sáng tăng gấp ba.'):
            for kind in ('opinion','editorial'):
                with self.subTest(t=t,kind=kind), self.assertRaises(ValueError):
                    self.nonfact(t,kind)

    def nonfact(self,t,kind):
        self.fixture(extra=' '+t)
        self.data['nonfactual']=[dict(location='page',text=t,kind=kind)]
        save(self.d,'claims.json',self.data)
        self.packet()

    def test_chat(self):
        for t in ('Anh em hay lắp gì cho xe này?', 'Anh em thích đèn nào?',
                  'Anh em muốn lắp loại nào?', 'Anh em chọn xe điện hay xe xăng?'):
            with self.subTest(t=t):
                self.nonfact(t,'editorial')

    def source_case(self,text,kind='product',quote='V20 bản A. Theo hãng, đèn sáng gấp đôi.',**fields):
        self.data['sources']=self.data['sources'][:1]
        self.data['claims']=self.data['claims'][:1]
        self.fixture('V20',extra=' '+text)
        url='https://example.org/other'
        raw=quote.encode()
        (self.d/'other.txt').write_bytes(raw)
        self.data['sources'].append(dict(self.data['sources'][0],url=url,kind=kind,
                                         sha256=digest(raw),file='other.txt',**fields))
        self.data['claims'].append(dict(self.data['claims'][0],id='C2',kind=kind,url=url,
            fact=quote,quote=quote,uses=[dict(location='page',excerpt=text)]))
        save(self.d,'claims.json',self.data)
        return self.packet()

    def test_measurement(self):
        for t in ('Trên chiếc xe này, đèn đã đo được độ sáng gấp đôi.',
                  'Theo hãng, kết quả đo tại xe này cho thấy sáng gấp đôi.',
                  'Đo tại xe cho thấy sáng gấp đôi.', 'Sáng gấp đôi.'):
            with self.subTest(t=t), self.assertRaises(ValueError):
                self.source_case(t)
        self.source_case('Theo hãng, đèn sáng gấp đôi.')
        text='Đo tại xe ở 10 m cho thấy sáng gấp đôi.'
        self.source_case(text,'measurement',text,case_id='M1',conditions='ở 10 m')
        for fields in ({},dict(case_id='M2',conditions='ở 10 m'),dict(case_id='M1',conditions='ở 20 m')):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                self.source_case(text,'measurement',text,**fields)

    def test_policy(self):
        self.fixture()
        prepare(self.d,'T',policy='strict')
        self.assertEqual(check(self.d,'T')['policy'],'strict')
        self.assertEqual(load(self.d/'blind/packet.json')['requested_policy'],'strict')
        for final in (True,False):
            result=check(self.d,'T',final,policy='standard')
            self.assertFalse(result['eligible'])
            self.assertIn('strict',str(result['issues']))
        with self.assertRaises(ValueError):
            export_draft(self.d,'T',policy='standard')
        self.assertIn('strict.zip',export_draft(self.d,'T')['draft'])

    def test_template(self):
        self.fixture()
        r=self.synthetic_report()
        r['checks']={k:'Đã kiểm tra và thấy ổn '+k for k in r['checks']}
        save(self.d,'independent.json',r)
        self.assertEqual(check(self.d,'T')['status'],'CẦN SỬA')

    def test_open_claim(self):
        self.fixture()
        r=self.synthetic_report()
        r['unsupported_claims']=['page.1, thiếu bằng chứng']
        save(self.d,'independent.json',r)
        self.assertIn('Thiếu căn cứ',str(check(self.d,'T')['issues']))

    def test_combo_grounding(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        packet['combo']=True
        packet['products'].append(dict(product='Q',version='C'))
        packet['claims'].append(dict(id='A2',product='Q'))
        self.assertTrue(editorial_errors(packet,r))
        for ch in ('page','group'):
            quote='Khi vào cua, Z rọi trước và Q soi lề giúp nhìn sát mép.'
            packet['copies'][ch]=quote
            packet['sentences'].append(dict(id=ch+'.2',text=quote,claim_ids=['A1','A2']))
            r['experience'][ch]['ending']=ch+'.2'
            r['experience'][ch]['rubric']['closing']=ch+'.2'
            r['coverage'][ch+'.2']=dict(claim_ids=['A1','A2'],supported=True)
            r['combination'][ch]=dict(quote=quote,situation='Khi vào cua',benefit='giúp nhìn sát mép',
                roles={'Z':'rọi trước','Q':'soi lề'},claim_ids=['A1','A2'])
        self.assertFalse(editorial_errors(packet,r))
        r['combination']['page']['claim_ids'].pop()
        self.assertTrue(editorial_errors(packet,r))

    def test_policy_mutation(self):
        self.fixture()
        prepare(self.d,'T',policy='strict')
        path=self.d/'blind/packet.json'
        packet=load(path)
        packet['requested_policy']='standard'
        save(path.parent,path.name,packet)
        with self.assertRaises(ValueError):
            check(self.d,'T')
        del packet['requested_policy']
        save(path.parent,path.name,packet)
        with self.assertRaisesRegex(ValueError,'revision mới'):
            check(self.d,'T')

    def test_reversed_suffix(self):
        for sentence in ('Bảo hành không được giữ nguyên.', 'Không còn giữ nguyên bảo hành.'):
            with self.subTest(sentence=sentence), self.assertRaises(ValueError):
                verify_facets('Giữ nguyên bảo hành.',{'C':dict(quote=sentence)},'page')

    def test_ip_claim(self):
        self.fixture('V20',shown='V20 bản A 5000K đạt chuẩn IP68')
        self.change_source('Xe M lắp V20 bản A 5000K. Đèn đạt chuẩn IP68.')
        self.packet()
        self.change_source('Xe M lắp V20 bản A 5000K. Đèn đạt chuẩn IP67.')
        with self.assertRaises(ValueError):
            self.packet()

    def test_strict_without_signature(self):
        self.fixture()
        r=self.synthetic_report(policy='strict')
        nonce='7'*64
        r['return_commitment']=digest(nonce.encode())
        save(self.d,'independent.json',r)
        reply=' '.join([r['reviewer'],nonce,digest((self.d/'independent.json').read_bytes())])
        result=check(self.d,'T',host_reply=reply)
        self.assertEqual(result['policy'],'strict')
        self.assertEqual(result['assurance'],'HOST_OBSERVED')
        self.assertEqual(result['status'],'CHƯA XÁC THỰC REVIEWER')
        self.assertFalse((self.d/'review-pass.json').exists())

    def test_policy_from_manifest(self):
        self.fixture()
        save(self.d,'draft-T.json',dict(self.meta,requested_policy='strict'))
        with self.assertRaises(ValueError):
            prepare(self.d,'T',policy='standard')
        prepare(self.d,'T')
        self.assertEqual(check(self.d,'T')['policy'],'strict')

    def test_measurement_opinion(self):
        for t in ('Kết quả đo tại xe rất tốt.', 'Trên xe này đo được ánh sáng mạnh hơn.'):
            with self.subTest(t=t), self.assertRaises(ValueError):
                self.nonfact(t,'opinion')

    def test_experience_veto(self):
        self.fixture()
        r=self.synthetic_report()
        for field,value in [('passed',False),('ending','page.1'),('body','group_comment.1')]:
            with self.subTest(field=field):
                entry=r['experience']['group']
                old=entry[field]
                entry[field]=value
                save(self.d,'independent.json',r)
                self.assertIn('trải nghiệm',str(check(self.d,'T')['issues']))
                entry[field]=old

    def test_pain_cannot_be_a_spec_or_an_upgrade(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        row=next(s for s in packet['sentences'] if s['id']=='page.1')
        for text in ('Chiếc VF 7 này chưa có đèn gầm.',
                     'Chủ xe muốn thay đổi vùng sáng phía trước.',
                     'Lắp bi gầm giúp dễ quan sát cả hai bên đường.',
                     'Xe chưa có đèn gầm nên cần nâng cấp.',
                     'Đi đường tối, bật đèn giúp dễ nhìn hai bên.',
                     'Đèn giúp nhìn rõ vạch kẻ ở đoạn thiếu sáng.',
                     'Đi đêm rất khó chịu.'):
            with self.subTest(text=text):
                row['text']=text
                r['experience']['page']['pain']=text
                self.assertIn('bất tiện',str(editorial_errors(packet,r)))

    def test_pain_requires_an_exact_supported_excerpt(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        row=next(s for s in packet['sentences'] if s['id']=='group.1')
        row['text']='Khi hai bên đường thiếu sáng, rất khó nhận ra vật cản.'
        entry=r['experience']['group']
        entry.update(basis='use',pain='khó nhận ra vật cản')
        self.assertFalse(editorial_errors(packet,r))
        for quote in ('', 'khó nhìn lề đường','hai bên đường'):
            entry['pain']=quote
            self.assertIn('bất tiện',str(editorial_errors(packet,r)))

    def test_equipment_is_not_the_reason_to_upgrade(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        row=next(s for s in packet['sentences'] if s['id']=='page.1')
        pain='Đi đêm khó nhìn sát lề'
        r['experience']['page']['pain']=pain
        for tail in ['xe chưa có đèn gầm nên Auto365 Trụ Sở Chính lắp thêm bi.',
                     'xe chưa có đèn gầm vì vậy xưởng bổ sung đèn.',
                     'mỗi bi dùng 6 chip LED kết hợp với chóa phản xạ để trải sáng sang hai bên.']:
            row['text']=pain+', '+tail
            with self.subTest(tail=tail):
                self.assertTrue(editorial_errors(packet,r))
        row['text']=pain+', chủ xe chọn lắp bi gầm 5500K để dễ nhận ra vật cản.'
        self.assertFalse(editorial_errors(packet,r))

    def test_useful_detail_vs_parts_list(self):
        from social_check import scan_voice
        note,block=scan_voice('Mỗi bi dùng 6 chip LED.', 'group')
        self.assertTrue(note)
        self.assertFalse(block)
        self.assertTrue(scan_voice('Mỗi bi dùng 6 chip LED và chóa phản xạ.', 'group')[1])
        for caption in ['Mỗi bi dùng 6 chip LED kết hợp với chóa phản xạ.',
                        'Đèn dùng ba mắt trợ pha tạo hình elip.',
                        'Xe chưa có đèn gầm nên xưởng lắp thêm bi.']:
            self.assertTrue(scan_voice(caption)[1])
        for caption in ['Cặp F10 Turbo V2 bản 5500K cho ánh sáng trắng.',
                        'Tâm pha 5000K, cos 5500K.',
                        'Chủ xe chọn lắp thêm bi gầm để dễ quan sát hai bên đường.',
                        'Chuyển sang pha, đèn gầm lên pha cùng đèn nguyên bản.']:
            self.assertFalse(scan_voice(caption)[1])

    def test_need_gate(self):
        self.fixture()
        r=self.synthetic_report()
        for field,value in [('opening','page.1'),('opening','group_comment.1'),
                            ('basis','missing'),('claim_id','unknown')]:
            with self.subTest(field=field):
                entry=r['experience']['group']
                old=entry[field]
                entry[field]=value
                save(self.d,'independent.json',r)
                self.assertIn('nhu cầu',str(check(self.d,'T')['issues']))
                entry[field]=old

    def test_need_source_type(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        packet['claims'][0]['kind']='product'
        for entry in r['experience'].values():
            entry['basis']='use'
        self.assertFalse(editorial_errors(packet,r))
        r['experience']['page']['basis']='owner'
        self.assertTrue(editorial_errors(packet,r))

    def test_beam_scope(self):
        source={'A':dict(quote='Cos 5500K, pha 4300K, tâm pha 5000K.')}
        for text in ('Cos 4300K.', 'Pha 5000K.', 'Tâm pha 5500K.',
                     'Cos/Pha 4300K/5500K.', 'Trợ pha 5000K.', 'Pha và cos 5500K.'):
            with self.subTest(text=text),self.assertRaises(ValueError):
                verify_facets(text,source,'group_comment.1')

    def test_beam_pairs(self):
        for src,caption,count in [
            ('Cos/Pha 5500K và tâm Pha 5000K.', 'Cos 5500K, pha 5500K, tâm pha 5000K.',3),
            ('Cos/Pha 5500K/3000K', 'Chiếu gần 5500K, chiếu xa 3000K.',2),
            ('Chiếu gần (Cos) có nhiệt màu 5500K, tâm chiếu xa (Pha) là 5000K.',
             'Bật cos, ánh sáng trắng 5500K. Tâm pha 5000K.',2),
            ('Cos 5500K, pha 4300K, tâm pha 5000K.', 'Cos/Pha 5500K/4300K, tâm pha 5000K.',3)]:
            with self.subTest(src=src):
                self.assertEqual(len(verify_facets(caption,{'X':dict(quote=src)},'page.1')),count)

    def test_beam_unknown(self):
        for src in ('Tâm pha 5000K.', 'Viền trang trí 5000K.', 'Phiên bản 5000K.'):
            with self.subTest(src=src),self.assertRaises(ValueError):
                verify_facets('Pha 5000K.',{'C':dict(quote=src)},'group.1')

    def test_workshop_veto(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        packet['sentences'][0]['text']='Khi xe đỗ tại xưởng, giữ nguyên cos rồi tắt và bật đèn gầm.'
        self.assertTrue(editorial_errors(packet,r))

    def test_rubric_evidence(self):
        from editorial import editorial_errors
        self.fixture()
        r=self.synthetic_report()
        packet=load(self.d/'blind/packet.json')
        self.assertFalse(editorial_errors(packet,r))
        for name in ('need','fit','benefit','use','closing'):
            with self.subTest(name=name):
                r['experience']['group']['rubric'][name]='page.1'
                self.assertTrue(editorial_errors(packet,r))
                r['experience']['group']['rubric'][name]='group.1'

    def test_preview(self):
        from preview import render
        self.fixture()
        path=self.d/'preview.html'
        render(path,[(self.d,'T','Xe <script>'),(self.d,'T','Combo')])
        page=path.read_text(encoding='utf8')
        self.assertEqual(page.count('<article>'),4)
        self.assertEqual(page.count('data:image/png;base64,'),8)
        self.assertIn('Xe &lt;script&gt;',page)
        self.assertNotIn('independent.json',page)
        with self.assertRaises(FileExistsError):
            render(path,[(self.d,'T','Xe')])

    def test_summary(self):
        self.fixture()
        prepare(self.d,'T')
        with zipfile.ZipFile(export_draft(self.d,'T')['draft']) as z:
            self.assertIn('CHƯA',z.read('review-summary.md').decode())


if __name__=='__main__':
    unittest.main()
