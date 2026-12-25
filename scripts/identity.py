"""Conservative catalogue matching. Never infer compatible models from a shared number."""
import re
import unicodedata
from social_check import need

MODIFIER = re.compile(r'^(?:turbo|ultra|max|pro|plus|mini|lite|v\d+\w*)$')
MODEL = re.compile(r'^[a-z]+\d+(?:\.\d+)?[a-z]*$')


def norm(text):
    text = unicodedata.normalize('NFKC',text).casefold()
    return ' '.join(re.findall(r'\w+(?:\.\d+)*',text))


def labels(product):
    name = norm(product['product'])
    # The manufacturer prefix may be omitted; never strip a variant suffix.
    names = {name, *(norm(x) for x in product.get('aliases',[]))}
    if name.startswith('x light '):
        names.add(name[8:])
    need(all(names) and norm(product['version']), 'Tên hoặc phiên bản không hợp lệ')
    return names


def positions(text, names):
    words = norm(text).split()
    for name in names:
        seq = name.split()
        for i in range(len(words)-len(seq)+1):
            if words[i:i+len(seq)] == seq:
                yield words[i+len(seq):]


def match(text, p, require_version=False):
    version = norm(p['version'])
    for tail in positions(text,labels(p)):
        if tail and MODIFIER.fullmatch(tail[0]) and tail[:len(version.split())]!=version.split():
            continue
        if not require_version or (' '+version+' ') in (' '+norm(p['product'])+' '):
            return True
        suffix=' '.join(tail)
        if any((suffix+' ').startswith(prefix+version+' ') for prefix in ('','bản ','phiên bản ','version ')):
            return True
    return False


def check_model(text,p):
    names=labels(p)
    version=norm(p['version'])
    tokens=norm(text).split()
    for name in names:
        seq=name.split()
        for i,word in enumerate(seq):
            if not MODEL.fullmatch(word) or (re.fullmatch(r'v\d+',word) and i and any(MODEL.fullmatch(x) for x in seq[:i])):
                continue
            root=re.match(r'[a-z]+\d+',word)[0]
            for j,t in enumerate(tokens):
                if re.fullmatch(root+r'(?:\.\d+)?[a-z]*',t):
                    end=j+len(seq)-i
                    need(tokens[j:end]==seq[i:] and (end>=len(tokens) or
                         not MODIFIER.fullmatch(tokens[end]) or tokens[end:end+len(version.split())]==version.split()),
                         'Model hoặc biến thể không khớp '+p['product'])
    for tail in positions(text,names):
        if tail and MODIFIER.fullmatch(tail[0]):
            need(tail[:len(version.split())]==version.split(),'Hậu tố khác phiên bản '+p['product'])
        if tail and re.fullmatch(r'\d{3,5}k',tail[0]) and re.fullmatch(r'\d{3,5}k',version):
            need(tail[0]==version, 'Sai nhiệt màu của model')
        if tail[:1] in (['bản'],['version']) or tail[:2]==['phiên','bản']:
            start=2 if tail[0]=='phiên' else 1
            need(' '.join(tail[start:start+len(version.split())])==version,
                 'Sai phiên bản '+p['product'])


def catalogue(data,proof,meta,copies):
    installed=[]
    names=set()
    for p in data['products']:
        role=p.get('role','installed')
        keys=labels(p)
        need(not names.intersection(keys),'Tên hoặc alias trùng')
        names.update(keys)
        records=[c for c in proof if (c['product'],c['version'])==(p['product'],p['version'])]
        sources=[c['quote'] for c in records if c['kind']==('product' if role=='comparison' else 'vehicle')]
        need(any(match(q,dict(product=p['product'],version=p['version']),True) for q in sources),
             'Thiếu định danh model và phiên bản trong nguồn '+p['product'])
        if role=='accessory':
            need(any(re.search(r'\b(phụ kiện|đi kèm|pát|mặt dưỡng|giắc|dây nối)\b',q,re.I)
                     for q in sources),'Cần nguồn xác nhận phụ kiện')
        for alias in p.get('aliases',[]):
            need(any(list(positions(q,{norm(alias)})) and list(positions(q,{norm(p['product'])}))
                     and re.search(r'\b(còn gọi|viết tắt|tên khác|alias)\b',q,re.I)
                     for q in sources),'Alias chưa có nguồn')
        for loc,text in copies.items():
            text=re.sub(r'https?://\S+','',text)
            check_model(text,p)
            if role=='comparison' and match(text,p):
                need(re.search(r'(?i)\b(so với|so sánh|đối chiếu)\b',text),'Chưa rõ vai trò so sánh')
        for c in records:
            check_model(c['fact'],p)
        if role=='installed':
            installed.append(p)
            for ch in ('page','group'):
                must_show=all(MODIFIER.fullmatch(x) for x in norm(p['version']).split())
                need(match(copies[ch],p,must_show),ch+': thiếu model '+p['product'])
                need(any(u['location']==ch and match(u['excerpt'],p) for c in records
                         if c['kind']=='vehicle' for u in c['uses']),ch+': thiếu liên kết ca với model')
    need(installed,'Thiếu sản phẩm chính')
    declared=meta.get('combo_products',[])
    need(isinstance(declared,list) and all(isinstance(x,str) for x in declared),'Sai combo_products')
    if len(installed)>1:
        need(len(declared)==len(installed) and all(sum(norm(s) in labels(p) |
             {norm(p['product']+' '+p['version'])} for s in declared)==1 for p in installed),
             'Nhiều sản phẩm lắp trên xe, cần xác minh combo_products')
    else:
        need(not declared,'Combo không khớp cấu hình lắp')
    return len(installed)>1
