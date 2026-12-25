"""Audit repository Markdown targets with case-sensitive Git paths, offline."""
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

root=Path(__file__).resolve().parents[1]


def targets(text):
    text=re.sub(r'(?ms)^(?:\x60{3}|~~~).*?^(?:\x60{3}|~~~)[ \t]*$', '', text)
    text=re.sub(r'\x60[^\x60\n]*\x60','',text)
    return re.findall(r'''(?i)(?:\]\(|^\[[^\]]+\]:\s*|(?:src|href)=["'])([^"'<>\s)]+)''',text,re.M)


def main():
    names=set(subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0'))-{''}
    docs={p:(root/p).read_text(encoding='utf-8-sig') for p in names if p.lower().endswith(('.md','.mdx','.html'))}
    seen=0
    external=set()
    bad=[]
    for path,text in docs.items():
        for target in targets(text):
            link=urlsplit(target)
            if link.scheme or link.netloc:
                external.add(target)
                continue
            seen+=1
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(link.path))) if link.path else path
            if dest not in names and not any(n.startswith(dest+'/') for n in names):
                bad.append((path,target))
            elif link.fragment and dest in docs:
                src=docs[dest]
                anchors=set(re.findall(r"""(?:name|id)=["']([^"']+)""",src))
                anchors.update(re.sub(r'[^\w -]','',s.lower()).replace(' ','-')
                               for s in re.findall(r'^#+\s+(.+)$',src,re.M))
                if unquote(link.fragment) not in anchors:
                    bad.append((path,target))
    print(f'{len(docs)} documents, {seen} local links, {len(external)} external targets, {len(bad)} broken local links')
    if bad:
        raise SystemExit(str(bad))


if __name__=='__main__':
    main()
