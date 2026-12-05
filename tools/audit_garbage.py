import json, re, collections, sys
import game_text as gt
from config import WORK as BASE
plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]
fin = [json.loads(l) for l in open(f'{BASE}/final_entries.jsonl', encoding='utf-8')]
stats = collections.Counter(); samples = collections.defaultdict(list)
for p, f in zip(plan, fin):
    text = gt.raw_to_text(f['raw'])
    bad = False
    if re.search(r'[\ud800-\udfff]', text):
        bad = True; kind = 'surrogate'
    elif re.search(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]', text) and re.search(r'^[A-Za-z0-9 .,!?\'"()\-]+$', p['en'] or ''):
        bad = True; kind = 'cjk_for_ascii'
    if bad:
        stats[kind] += 1
        key = (p['narc'], p['file'])
        stats[f'{kind}:{key[0]}'] += 1
        if len(samples[key]) < 3:
            samples[key].append((p['entry'], p['en'][:60], text[:80]))
print(dict(stats))
for k, v in samples.items():
    print('===', k)
    for x in v: print('  ', x)
