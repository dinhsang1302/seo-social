"""Return focused excerpts; verify full file hashes locally without sending full guides."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ROUTES={
    'select': ('content-strategy','Searchable vs Shareable',['C1']),
    'write': ('copywriting','Writing Style Rules',['C1','G1']),
    'images': ('seo-images','Checks',['IMG01']),
    'search': ('seo-geo','GEO Analysis Criteria',['G1','G2','G3']),
    'html': ('seo-technical','Categories',['U1','N4']),
    'measure': ('analytics','Core Principles',[]),
}
SECTIONS={
    'lighting':{'write':['6.2.','6.3.','6.4.','6.5.'],'select':['6.9.'],'images':['6.6.'],
                'search':['6.8.'],'html':['6.10.']},
    'film':{'write':['5.2.','5.3.','5.5.'],'select':['5.1.','5.4.'],'images':['5.6.'],
            'search':['5.7.'],'html':['5.8.']}
}


def excerpts(path, heads, level='## '):
    sections=re.split('(?m)(?=^'+level+')',path.read_text(encoding='utf-8-sig'))
    return [next(s.strip() for s in sections if s.startswith(level+h)) for h in heads]


def run(tool,*args):
    return subprocess.check_output([sys.executable,str(ROOT/'scripts'/tool),*args],encoding='utf8')


def route(task,industry,channel,extra=()):
    module, heading, codes=ROUTES[task]
    run('modules.py')
    codes=list(dict.fromkeys([*codes,*extra]))
    rules=json.loads(run('review.py','--rules',*codes)) if codes else []
    refs=ROOT/'references'
    guide=excerpts(refs/'modules'/module/'guide.md',[heading])
    parts=SECTIONS.get(industry,{}).get(task,[])
    writer=excerpts(refs/'writer/references/Auto365_V2.3_2026-11-14.md',parts,'### ') if parts else []
    # Keep the scoring contract, deduplicate integrated text already returned by section.
    common = {}
    for rule in rules:
        sections = rule.pop('integrated_sections',[])
        rule['description'] = rule['description'].split('[V2.3')[0].strip()
        rule['section_index'] = [s['title'] for s in sections]
        for s in sections:
            if s['title'].startswith('Tiêu chí chung'):
                common[s['title']] = s['text']
        for key in ('base_description','source_references','pass_example','fail_example'):
            rule.pop(key,None)
    voice=[]
    if task in ('write','search'):
        heads=['Kiểm SEO'] if task=='search' else ['Trước khi viết','Viết và nghe lại']
        heads+= [c.title() for c in ('page','group') if channel in (c,'both')]
        voice=excerpts(refs/'social-voice.md',heads)
        if task=='write' and industry=='lighting':
            samples=['Màu đèn và tầm nhìn']
            samples += ['Mẫu đèn cho '+c.title() for c in ('page','group') if channel in (c,'both')]
            voice.extend(excerpts(refs/'voice-library.md',samples))
    return dict(common=common,module=module,guide=guide,rules=rules,writer=writer,voice=voice)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('task',choices=ROUTES)
    p.add_argument('industry',choices=['lighting','film','other'])
    p.add_argument('channel',choices=['page','group','both'])
    p.add_argument('--rules',nargs='+',default=[])
    a=p.parse_args()
    print(json.dumps(route(a.task,a.industry,a.channel,a.rules),ensure_ascii=False,indent=2))
