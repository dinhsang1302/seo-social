"""Export blind samples or evaluate separately supplied predictions. No model calls."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from evidence import ROOT, fingerprint, load, need, validate


def benchmark(path, predictions=None):
    synthetic = ROOT/'examples/synthetic.json'
    human = path.resolve()!=synthetic
    need(not human or ROOT not in path.resolve().parents, 'Dữ liệu thật phải ngoài repo')
    samples = load(path)
    validate('benchmark', samples)
    origin = 'human' if human else 'synthetic'
    need(all(x['origin']==origin for x in samples), 'Không trộn nguồn nhãn')
    blind = {fingerprint([x['id'],x['text'],x['context']]):x for x in samples}
    need(len({x['id'] for x in samples})==len(samples), 'Trùng ID')
    if predictions is None:
        return {k:dict(text=v['text'],context=v['context']) for k,v in blind.items()}
    guesses = load(predictions)
    need(isinstance(guesses,dict) and guesses.keys()==blind.keys(),'Thiếu hoặc sai dự đoán')
    labels = load(ROOT/'schemas/benchmark.json')['items']['properties']['label']['enum']
    need(all(v in labels for v in guesses.values()), 'Nhãn không hợp lệ')
    errors = [v['id'] for k,v in blind.items() if guesses[k]!=v['label']]
    matrix = Counter(v['label']+' -> '+guesses[k] for k,v in blind.items())
    counts=Counter(v['label'] for v in blind.values())
    by_label={label:dict(samples=counts[label],correct=matrix[label+' -> '+label] if counts[label] else None)
              for label in labels}
    return dict(origin=origin, by_label=by_label, total=len(samples), correct=len(samples)-len(errors),
                errors=errors, confusion=dict(matrix))


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path,default=ROOT/'examples/synthetic.json')
    p.add_argument('--predictions',type=Path)
    args=p.parse_args()
    print(json.dumps(benchmark(args.data,args.predictions),ensure_ascii=False,indent=2))
