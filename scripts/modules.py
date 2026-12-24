"""Resolve portable guidance without executing third-party code."""
import sys
import json
import hashlib
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parents[1]
library = root / 'references/modules'
manifest = json.loads((library/'manifest.json').read_text(encoding='utf-8-sig'))
for name, digest in manifest.items():
    f = root / name
    if not f.is_file() or hashlib.sha256(f.read_bytes().replace(b'\r\n',b'\n')).hexdigest() != digest:
        raise SystemExit('Thiếu hoặc sai bản: ' + name)
guides = {f.parent.name:f for f in library.glob('*/guide.md') if f.relative_to(root).as_posix() in manifest}
if not sys.argv[1:]:
    print(len(manifest), 'files OK:', ', '.join(sorted(guides)))
for key in sys.argv[1:]:
    if key not in guides:
        raise SystemExit('Không có hướng dẫn: ' + key)
    print(guides[key].read_text(encoding='utf-8-sig'))
