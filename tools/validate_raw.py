import json, collections, sys
import game_text as gt
from config import WORK as BASE
plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]
fin = [json.loads(l) for l in open(f'{BASE}/final_entries.jsonl', encoding='utf-8')]
stats = collections.Counter(); ex = collections.defaultdict(list)
for p, f in zip(plan, fin):
    raw = f['raw']
    toks = gt.tokenize(raw)
    # embedded terminator before end
    if 0xFFFF in raw[:-1]:
        stats['embedded_ffff'] += 1
        if len(ex['embedded_ffff']) < 10: ex['embedded_ffff'].append((p['narc'],p['file'],p['entry'],raw[-6:]))
    for i, t in enumerate(toks):
        if t[0] == 'x' and t[1] < 0x20:
            stats['stray_ctrl'] += 1
            if len(ex['stray_ctrl']) < 10: ex['stray_ctrl'].append((p['narc'],p['file'],p['entry'],hex(t[1])))
        if t[0] == 'cmd' or t[0] == 'page':
            w = t[1]
            if len(w) < 3 or w[0] != 0xF000:
                stats['bad_cmd'] += 1
                if len(ex['bad_cmd']) < 10: ex['bad_cmd'].append((p['narc'],p['file'],p['entry'],[hex(x) for x in w]))
    # F000 at the very end without args
    if raw and raw[-1] == 0xF000:
        stats['end_f000'] += 1
        if len(ex['end_f000']) < 10: ex['end_f000'].append((p['narc'],p['file'],p['entry']))
print(dict(stats))
for k, v in ex.items():
    print('---', k)
    for x in v: print('  ', x)
