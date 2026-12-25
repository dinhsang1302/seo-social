"""Compact offline drafts. No reviewer reports, grades or handoff data."""
import argparse
from base64 import b64encode
from html import escape
from pathlib import Path

from evidence import ROOT, digest, inside, inspect_case
from social_check import CHANNELS, album_assets, need


def card(folder, packet, meta, ch, ids):
    def block(key, title, label):
        return (f'<div class="row"><strong>{escape(title)}</strong>'
                f'<button onclick="copyText(this)">{label}</button></div>'
                f'<div class="copy">{escape(packet["copies"][key])}</div>')

    parts = [f'<article><small>{ch.upper()}　 /　{escape(packet["revision"])}</small>',
             block(ch, meta[ch], 'Sao chép bài'),
             '<div class="comment">', block(ch+'_comment', 'Bình luận đầu', 'Sao chép'),
             '</div><div class="album">']
    assets = album_assets(meta)
    for pos, key in enumerate(ids, 1):
        a = assets[key]
        path = inside(folder, a.get('file', str(key)+'.webp'))
        raw = path.read_bytes()
        need(digest(raw)==a['hash'], 'Ảnh thay đổi khi xuất')
        fmt = path.suffix[1:].lower()
        fmt = 'jpeg' if fmt=='jpg' else fmt
        need(fmt in ('jpeg','png','webp'), 'Định dạng chưa hỗ trợ')
        label = escape(a.get('role') or a.get('beam') or str(key))
        parts.append(f'<figure><img alt="{label}" onclick="zoom(this)" '
                     f'src="data:image/{fmt};base64,{b64encode(raw).decode()}">'
                     f'<figcaption>{pos}. {label}</figcaption></figure>')
    return ''.join(parts)+'</div></article>'


def render(target, cases):
    need(ROOT not in target.resolve().parents and target.suffix.lower()=='.html',
         'Xuất HTML ngoài repo')
    sections = []
    for folder, revision, title in cases:
        folder = Path(folder)
        packet, meta, _ = inspect_case(folder, revision)
        cards = ''.join(card(folder,packet,meta,ch,ids)
                        for ch,ids in zip(CHANNELS,meta['order']))
        sections.append(f'<section><h2>{escape(title)}</h2><div class="grid">{cards}</div></section>')
    template = Path(__file__).with_name('preview.html').read_text(encoding='utf8')
    with target.open('x',encoding='utf8') as stream:
        stream.write(template.replace('<!--cases-->',''.join(sections)))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',type=Path)
    parser.add_argument('--case',nargs=3,action='append',required=True,metavar=('FOLDER','REV','TITLE'))
    args=parser.parse_args()
    render(args.target,args.case)
