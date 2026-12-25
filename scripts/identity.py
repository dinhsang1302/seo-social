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


MARKERS = {'bản','version','ver','đời'}


def mentions(tokens, keys):
    choices = sorted((x.split() for x in keys),key=len,reverse=True)
    i=0
    while i<len(tokens):
        found=next((w for w in choices if tokens[i:i+len(w)]==w),None)
        if found:
            yield i,i+len(found)
            i+=len(found)
        else:
            i+=1


def clauses(text):
    # Preserve decimal model numbers, abbreviations and explicit variant brackets.
    text=re.sub(r'\bver\.', 'ver ', unicodedata.normalize('NFKC',text), flags=re.I)
    text=re.sub(r'\(([A-Za-z]|[Vv]\d+|[Pp]ro|[Mm]ax|[Uu]ltra)\)',r' bản \1 ',text)
    for part in re.split(r'[,;!?\n…]|\.(?!\d)',text):
        yield norm(part).split()


def versions(tokens,start,end):
    before,after=tokens[:start],tokens[end:]
    if after[:1]==['phiên']:
        after=after[1:]
    if after and after[0] in MARKERS:
        yield after[2:] if after[1:2]==['là'] else after[1:]
    if before and before[-1] in {'của','cho'}:
        before=before[:-1]
    if len(before)>=2 and before[-2] in MARKERS and before[-1] not in {'và','hay','với'}:
        yield before[-1:]


def occurrences(text,p):
    for tokens in clauses(text):
        for a,b in mentions(tokens,labels(p)):
            yield tokens[b:],list(versions(tokens,a,b))


def match(text,p,require_version=False):
    version=norm(p['version']).split()
    for tail,explicit in occurrences(text,p):
        if not require_version or (' '+' '.join(version)+' ') in (' '+norm(p['product'])+' '):
            return True
        if any(x[:len(version)]==version for x in [tail,*explicit]):
            return True
    return False


def check_model(text,p):
    version=norm(p['version']).split()
    for tail,explicit in occurrences(text,p):
        for candidate in explicit:
            need(candidate[:len(version)]==version,'Sai phiên bản '+p['product'])
        if tail and MODIFIER.fullmatch(tail[0]):
            need(tail[:len(version)]==version,'Hậu tố khác phiên bản '+p['product'])
        if tail and re.fullmatch(r'\d{3,5}k',tail[0]) and re.fullmatch(r'\d{3,5}k',version[0]):
            need(tail[0]==version[0], 'Sai nhiệt màu của model')


IP_CODE = re.compile(r'ip(?:[0-6x]|[456]k)(?:[0-9x]|[469]k)')


def unknown_models(data,copies):
    keys=set().union(*(labels(p) for p in data['products']))
    keys.add(norm(data['vehicle']))
    allowed=set(norm(data['vehicle']).split()) | {'auto365'}
    allowed.update(norm(p['version']) for p in data['products'])
    for loc,text in copies.items():
        tokens=norm(re.sub(r'https?://\S+|#\w+', '',text)).split()
        covered={i for a,b in mentions(tokens,keys) for i in range(a,b)}
        for i,t in enumerate(tokens):
            short_variant = len(t)==1 and t.isascii() and t.isalpha() and tokens[i+1:i+2]==['bản']
            if i not in covered and (MODEL.fullmatch(t) or short_variant) and t not in allowed and not IP_CODE.fullmatch(t):
                need(False,loc+': model chưa khai báo hoặc thiếu biến thể '+t)


def accessory_evidence(p, products, sources):
    main=[x for x in products if x.get('role','installed')=='installed']
    parent=p.get('accessory_of')
    if not parent and len(main)==1:
        parent=main[0]['product']
    need(any(x['product']==parent for x in main),'Thiếu sản phẩm chính cho phụ kiện')
    for quote in sources:
        for clause in re.split(r'[;!?]|\.(?=\s|$)',quote):
            words=norm(clause).split()
            present={x['product'] for x in main if list(mentions(words,labels(x)))}
            if parent not in present:
                continue
            for a,b in mentions(words,labels(p)):
                left=' '.join(words[:a])
                right=' '.join(words[b:])
                target=re.search(r'\b(?:cho|của|đi kèm với) (.+)',right)
                if target:
                    tail=target[1].split()
                    targets={x['product'] for x in main if any(i==0 for i,_ in mentions(tail,labels(x)))}
                    if targets!={parent}:
                        continue
                elif len(present)>1:
                    continue
                if re.search(r'(?:^| )(?:phụ kiện(?: đi kèm)?|pát|giắc|dây nối|mặt dưỡng)$',left):
                    return True
                if re.match(r'(?:(?:phiên )?bản \w+ )?(?:là )?(?:phụ kiện|pát|giắc|mặt dưỡng|dây nối)\b',right):
                    return True
    return False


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
            need(accessory_evidence(p,data['products'],sources),'Cần nguồn xác nhận phụ kiện đúng món và xe')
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
    unknown_models(data,copies)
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
