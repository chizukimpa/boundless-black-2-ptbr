import json, collections, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import game_text as gt
from config import WORK as BASE
plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]

HANDLED = {('sys', 64), ('sys', 403), ('sys', 374), ('sys', 109), ('sys', 383),
           ('sys', 464), ('sys', 495), ('sys', 90), ('sys', 382), ('sys', 451),
           ('sys', 471), ('sys', 481), ('sys', 482), ('sys', 485), ('sys', 483)}

uniq = {}
pages_total = 0
for r in plan:
    if r['mode'] != 'translate':
        continue
    if (r['narc'], r['file']) in HANDLED:
        continue
    toks = gt.tokenize(r['raw'])
    for pcmd, ptoks in gt.split_pages(toks):
        text, cmds, xs = gt.render_page(ptoks)
        pages_total += 1
        if not re.search(r'[A-Za-zÀ-ÿ]', text):
            continue
        key = text
        uniq[key] = uniq.get(key, 0) + 1

print('pages', pages_total, 'unique', len(uniq), 'chars', sum(len(k) for k in uniq))
with open(f'{BASE}/generic_todo.jsonl', 'w', encoding='utf-8') as fh:
    for k, n in uniq.items():
        fh.write(json.dumps({'text': k, 'count': n}, ensure_ascii=False) + '\n')
print('wrote generic_todo.jsonl')
