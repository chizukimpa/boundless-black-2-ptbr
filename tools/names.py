import json, collections, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import game_text as gt
from config import WORK as BASE

orig = [json.loads(l) for l in open(f'{BASE}/strings_orig.jsonl', encoding='utf-8')]
ptbr = [json.loads(l) for l in open(f'{BASE}/strings_ptbr.jsonl', encoding='utf-8')]
o = collections.defaultdict(list); p = collections.defaultdict(list)
for r in orig: o[(r['narc'], r['file'])].append(r)
for r in ptbr: p[(r['narc'], r['file'])].append(r)

BANKS = {
    'type': ('sys', 398),
    'move': ('sys', 403),
    'ability': ('sys', 374),
    'item': ('sys', 64),
    'location': ('sys', 109),
    'class': ('sys', 383),
    'category': ('sys', 464),
    'species': ('sys', 90),
    'trainer': ('sys', 382),
    'nature': ('sys', 495),
}

def key_of(raw):
    toks = gt.tokenize(raw)
    text, cmds, xs = gt.render_page(toks)
    if cmds or xs:
        return None
    return text.strip()

out = {}
for name, k in BANKS.items():
    oe = o.get(k, []); pe = p.get(k, [])
    d = {}
    for i in range(min(len(oe), len(pe))):
        a = key_of(oe[i]['raw']); b = key_of(pe[i]['raw'])
        if not a or not b:
            continue
        if a == b and name not in ('species', 'trainer', 'nature'):
            continue
        d[a] = b
    out[name] = d
    print(name, len(d), list(d.items())[:5])

json.dump(out, open(f'{BASE}/name_dicts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved name_dicts.json')
