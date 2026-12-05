import json, collections, difflib, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from config import WORK as BASE

def load(name):
    rows = [json.loads(l) for l in open(f'{BASE}/strings_{name}.jsonl', encoding='utf-8')]
    d = collections.defaultdict(list)
    for r in rows:
        d[(r['narc'], r['file'])].append(r)
    return d

patch = load('patch'); orig = load('orig'); ptbr = load('ptbr')

def texts(rows):
    return [r['text'] for r in rows]

todo = []
stats = collections.Counter()
for key in sorted(patch):
    narc, f = key
    he = patch[key]
    oe = orig.get(key, [])
    pe = ptbr.get(key, [])
    ht = texts(he); ot = texts(oe)
    # hack -> orig alignment
    mapping = {}
    sm = difflib.SequenceMatcher(None, ot, ht, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1):
                mapping[j1 + k] = i1 + k
        elif tag == 'replace':
            n = min(i2 - i1, j2 - j1)
            for k in range(n):
                mapping[j1 + k] = i1 + k
    for j, h in enumerate(he):
        htext = h['text']
        oi = mapping.get(j)
        status = 'new'
        ptext = None
        if oi is not None and oi < len(oe):
            if oi < len(pe):
                ptext = pe[oi]['text']
                status = 'tm' if htext == ot[oi] else 'adapt'
            else:
                status = 'adapt'
        todo.append(dict(narc=narc, file=f, entry=j, status=status,
                         en=htext, pt=ptext, raw=h['raw'],
                         orig_entry=oi))
        stats[status] += 1
        stats['chars_' + status] += len(htext)

print(dict(stats))
# per-file new/adapt report
per = collections.Counter()
charper = collections.Counter()
for r in todo:
    if r['status'] != 'tm':
        per[(r['narc'], r['file'], r['status'])] += 1
        charper[(r['narc'], r['file'], r['status'])] += len(r['en'])
print('\nTop files by untranslated count:')
for (narc, f, st), n in per.most_common(80):
    print(f'  {narc} file {f} {st}: {n} strings, {charper[(narc,f,st)]} chars')
with open(f'{BASE}/todo.jsonl', 'w', encoding='utf-8') as fh:
    for r in todo:
        fh.write(json.dumps(r, ensure_ascii=False) + '\n')
print('wrote todo.jsonl', len(todo))
