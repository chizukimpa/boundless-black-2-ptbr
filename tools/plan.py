import json, collections, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from config import WORK as BASE
rows = [json.loads(l) for l in open(f'{BASE}/todo.jsonl', encoding='utf-8')]
pt_rows = [json.loads(l) for l in open(f'{BASE}/strings_ptbr.jsonl', encoding='utf-8')]
pt_idx = {(r['narc'], r['file'], r['entry']): r for r in pt_rows}

KEEP_BANKS = {('sys', 90), ('sys', 382)}  # species/trainer names stay English
LABEL_BANKS = {('sys', 398), ('sys', 403), ('sys', 374), ('sys', 64), ('sys', 109),
               ('sys', 383), ('sys', 495), ('sys', 481), ('sys', 482), ('sys', 485),
               ('sys', 451), ('sys', 471), ('sys', 464), ('sys', 90), ('sys', 382)}

EN = set('the you your is are was were to of and an it that this with for in on at be have has will can i me my we our they them their but not no yes from as by or if so do does did what how when where who why there here one two all just like get got go going make made know think want need see look come came take took give gave use used help sorry thank thanks please well now then than too very much many some any every never always again still only even also back down up out over after before because while into about around through should would could must may might'.split())
PT = set('o a os as um uma de do da dos das que e é em no na nos nas para por com não se mas como mais muito você eu ele ela eles elas seu sua ao aos à às foi ser está estão tem há isso isto aqui ali então também já só bem tudo nada quando onde quem porque ou sim'.split())
ACC = set('áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ')

def english_like(pt, en):
    if pt is None or pt == en:
        return True
    norm = re.sub(r'\[[0-9A-F]{4}\]|\[N\]', ' ', pt).lower()
    ws = re.findall(r"[a-zà-ÿ']+", norm)
    if not ws:
        return False
    eh = sum(1 for w in ws if w in EN)
    ph = sum(1 for w in ws if w in PT)
    ac = sum(1 for c in pt if c in ACC)
    return eh >= 2 and ph == 0 and ac == 0

plan = []
stats = collections.Counter()
for r in rows:
    key = (r['narc'], r['file'], r['entry'])
    p = pt_idx.get((r['narc'], r['file'], r['orig_entry'])) if r['orig_entry'] is not None else None
    pt_text = p['text'] if p else None
    pt_raw = p['raw'] if p else None
    use_tm = bool(p and pt_text is not None and pt_text != r['en'] and not english_like(pt_text, r['en']))
    if use_tm:
        mode = 'tm'
        out = pt_text
    else:
        bank = (r['narc'], r['file'])
        if bank in KEEP_BANKS:
            mode = 'keep'
            out = r['en']
        elif r['en'].strip() == '':
            mode = 'empty'
            out = r['en']
        else:
            mode = 'translate'
            out = None
    stats[mode] += 1
    stats['chars_' + mode] += len(r['en'])
    plan.append(dict(narc=r['narc'], file=r['file'], entry=r['entry'], mode=mode,
                     en=r['en'], raw=r['raw'], pt=out, pt_raw=pt_raw,
                     orig_entry=r['orig_entry']))

print(dict(stats))
with open(f'{BASE}/plan.jsonl', 'w', encoding='utf-8') as fh:
    for r in plan:
        fh.write(json.dumps(r, ensure_ascii=False) + '\n')
print('wrote plan', len(plan))
