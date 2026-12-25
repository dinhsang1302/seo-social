"""Synthetic, deliberately flawed review exercise. Never customer data."""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw


def save(folder, name, obj):
    (folder/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf8')


def demo(d):
    d.mkdir(parents=True, exist_ok=False)
    url = 'https://example.org/car'
    page = 'Xe M lắp bi gầm Z bản A 5000K. Ánh sáng đỉnh cao nâng tầm mọi hành trình.'
    group = 'Bi gầm Z bản A 5000K trên xe M nhận tín hiệu pha theo xe.'
    for ch, text in [('page',page), ('group',group)]:
        (d/(ch+'.md')).write_text(text, encoding='utf8')
    save(d,'comments.json',[url,url])
    images = []
    for i, beam in enumerate(('cos','pha'),1):
        name = str(i)+'.png'
        im = Image.new('RGB',(320,180),'navy')
        ImageDraw.Draw(im).rectangle((20,120-i*25,300,165),fill='white')
        im.save(d/name)
        images.append(dict(id=i,beam=beam,file=name,hash=hashlib.sha256((d/name).read_bytes()).hexdigest()))
    save(d,'draft-T.json',dict(revision='T',source=url,page='Demo Page',group='Demo Group',
         lighting=True,verified_kelvin=[5000],order=[[1,2],[2,1]],images=images))
    quote = 'Xe M lắp bi gầm Z bản A 5000K, nhận tín hiệu pha theo xe.'
    (d/'source.txt').write_bytes(quote.encode())
    today = date.today().isoformat()
    product = dict(product='Z',version='A')
    save(d,'claims.json',dict(case_id='M1',vehicle='M',writer='demo-writer',products=[product],
        sources=[dict(url=url,file='source.txt',sha256=hashlib.sha256(quote.encode()).hexdigest(),
                      captured=today,kind='vehicle')],
        claims=[dict(id='A1',fact=quote,**product,url=url,quote=quote,verified_on=today,
                     scope='M1',kind='vehicle',status='verified',
                     uses=[dict(location='page',excerpt=page.split('. ')[0]+'.'),
                           dict(location='group',excerpt=group)])],
        nonfactual=[dict(location='page',text=page.split('. ')[1],kind='opinion')]))


if __name__ == '__main__':
    demo(Path(sys.argv[1]))
