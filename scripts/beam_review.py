"""Match illustrative beam photos to the independent review by file hash."""
from social_check import album_assets, CHANNELS

MESSAGES = {
    'UNVERIFIED_PAIR': 'Thiếu ảnh cos và pha riêng biệt hoặc phiếu không khớp bộ ảnh',
    'UNVERIFIED_CASE': 'Chưa xác nhận đúng xe và ca lắp',
    'UNVERIFIED_BEAM': 'Chưa xác nhận đúng chế độ cos hoặc pha',
    'MATCHED': 'Đúng xe, đúng ca, đủ ảnh minh họa cos và pha',
}


def beam_pairs(packet, meta, report):
    if not packet['lighting']:
        return {}
    assets=album_assets(meta)
    votes={i['sha256']:i for i in report['images']}
    expected={a['sha256'] for a in packet['albums']}
    complete=len(votes)==len(report['images']) and votes.keys()==expected
    results={}
    for ch,ids in zip(CHANNELS,meta['order']):
        grouped={'cos':[], 'pha':[]}
        for key in ids:
            asset=assets[key]
            beam=asset.get('beam')
            if beam in grouped:
                grouped[beam].append(asset['hash'])
        hashes=grouped['cos']+grouped['pha']
        if (not complete or not all(grouped.values()) or len(set(hashes))!=len(hashes)
                or not expected.issuperset(hashes)):
            results[ch]=dict(status='UNVERIFIED_PAIR')
        elif any(votes[h]['case_match']!='yes' for h in hashes):
            results[ch]=dict(status='UNVERIFIED_CASE')
        elif any(votes[h]['beam']!=b for b in grouped for h in grouped[b]):
            results[ch]=dict(status='UNVERIFIED_BEAM')
        else:
            # Validate every beam photo, report one stable representative per mode.
            results[ch]=dict(status='MATCHED',basis='illustration',
                             cos=min(grouped['cos']),pha=min(grouped['pha']))
    return results
