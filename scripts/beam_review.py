"""Pair by reviewed file hashes per album. No pixel brightness or exposure inference."""
from math import isfinite
from PIL import Image
from evidence import inside
from social_check import album_assets, CHANNELS
from assurance import SIGNED_HUMAN

TAGS = {33434:'shutter',33437:'aperture',34855:'iso',37386:'focal_length'}
FIELDS = ('camera', *TAGS.values())
MESSAGES = {
    'UNVERIFIED_PAIR':'thiếu một cặp cos/pha riêng biệt đã được xem và xác nhận đúng ca',
    'AMBIGUOUS_PAIR':'nhiều ảnh cos hoặc pha, cần chọn rõ một cặp để kiểm tra',
    'UNVERIFIED_CAPTURE':'chưa đủ dữ liệu chụp để xác nhận cùng điều kiện',
    'DIFFERENT_CAPTURE':'thông số chụp cos và pha khác nhau',
    'UNVERIFIED_SCENE':'chưa xác nhận cùng cảnh và góc chụp',
    'MATCHED':'khớp thông tin chụp và cảnh, chỉ minh họa vùng sáng, không đo độ rọi',
}


def capture(path):
    # Do not put EXIF, timestamps, serial numbers or location in reports.
    with Image.open(path) as im:
        exif=im.getexif()
        fields=exif.get_ifd(34665) if 34665 in exif else {}
        result={}
        model=exif.get(272)
        if isinstance(model,str) and model.strip():
            result['camera']=model.strip().casefold()
        for tag,key in TAGS.items():
            try:
                value=float(fields.get(tag,exif.get(tag)))
            except (TypeError,ValueError,OverflowError,ZeroDivisionError):
                continue
            if isfinite(value) and value>0:
                result[key]=value
        return result


def assess_pair(pair, votes, settings, signed=False):
    a,b=(settings[h] for h in pair)
    conflict=[k for k in FIELDS if k in a and k in b and a[k]!=b[k]]
    missing=[k for k in FIELDS if k not in a or k not in b]
    result=dict(cos=pair[0],pha=pair[1],missing=missing,conflict=conflict)
    # A signed human may attest to a capture log for stripped copies.
    records=[votes[h].get('capture_evidence','').strip() for h in pair]
    manual=signed and len(records[0])>=24 and records[0]==records[1]
    if conflict:
        return dict(result,status='DIFFERENT_CAPTURE')
    if missing and not manual:
        return dict(result,status='UNVERIFIED_CAPTURE')
    if any(votes[h]['conditions']!='same' for h in pair):
        return dict(result,status='UNVERIFIED_SCENE')
    return dict(result,status='MATCHED',basis='signed_record' if missing else 'exif')


def beam_pairs(folder, packet, meta, report, level):
    if not packet['lighting']:
        return {}
    assets=album_assets(meta)
    votes={i['sha256']:i for i in report['images']}
    results,settings={},{}
    formats={a['sha256']:a['format'].lower() for a in packet['albums']}
    for ch,ids in zip(CHANNELS,meta['order']):
        grouped={'cos':[], 'pha':[]}
        for key in ids:
            asset=assets[key]
            h=asset['hash']
            beam=asset.get('beam')
            if beam in grouped:
                grouped[beam].append(h)
        if not all(grouped.values()) or len(votes)!=len(report['images']):
            results[ch]=dict(status='UNVERIFIED_PAIR')
            continue
        if any(len(v)!=1 for v in grouped.values()):
            results[ch]=dict(status='AMBIGUOUS_PAIR')
            continue
        pair=(grouped['cos'][0],grouped['pha'][0])
        if any(h not in votes or votes[h]['beam']!=beam or votes[h]['case_match']!='yes'
               or votes[h]['conditions']=='na' for h,beam in zip(pair,('cos','pha'))):
            results[ch]=dict(status='UNVERIFIED_PAIR')
            continue
        for h in pair:
            if h not in settings:
                settings[h]=capture(inside(folder,'blind/'+h+'.'+formats[h]))
        results[ch]=assess_pair(pair,votes,settings,level==SIGNED_HUMAN)
    return results
