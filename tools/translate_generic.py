import json, re, os, sys, io, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from gtrans import Translator
import noun_protect as np
from config import WORK as BASE
DELIM = '[###]'

def split_parts(out, expected):
    parts = [p.strip() for p in re.split(r'\[\s*#+\s*\]', out)]
    if len(parts) == expected:
        return parts
    merged = [p for p in parts if p != '']
    if len(merged) == expected:
        return merged
    return None

def placeholders(s):
    return sorted(re.findall(r'_{0,3}\s*[CXN]\s*\d+\s*_{0,3}', s, re.IGNORECASE))

def main(limit=None):
    rows = [json.loads(l) for l in open(f'{BASE}/generic_todo.jsonl', encoding='utf-8')]
    if limit:
        rows = rows[:limit]
    todo = [r['text'] for r in rows]
    cache_path = f'{BASE}/generic_cache.json'
    cache = {}
    if os.path.exists(cache_path):
        cache = json.load(open(cache_path, encoding='utf-8'))
    names = np.build_names()
    A = np.build_automaton(names)
    print('names', len(names))
    pending = [t for t in todo if t not in cache]
    print('todo', len(todo), 'cached', len(cache), 'pending', len(pending))
    eng = Translator()
    # protected source per pending
    prot = {}
    for t in pending:
        p, cmap = np.protect(t, A)
        prot[t] = (p, cmap)
    chunks = []
    cur = []; size = 0
    for t in pending:
        p = prot[t][0]
        add = len(p) + len(DELIM) + 2
        if cur and size + add > 3000:
            chunks.append(cur); cur = []; size = 0
        cur.append(t); size += add
    if cur: chunks.append(cur)
    print('chunks', len(chunks))
    for ci, chunk in enumerate(chunks, 1):
        payload = ('\n' + DELIM + '\n').join(prot[t][0] for t in chunk)
        try:
            out = eng.translate(payload)
            parts = split_parts(out, len(chunk))
            if parts is None:
                print(f'  chunk {ci}: delimiter miss, per-line')
                parts = []
                for t in chunk:
                    try: parts.append(eng.translate(prot[t][0]))
                    except Exception: parts.append(prot[t][0])
        except Exception as e:
            print(f'  chunk {ci} failed: {e}')
            parts = []
            for t in chunk:
                try: parts.append(eng.translate(prot[t][0]))
                except Exception: parts.append(prot[t][0])
        for src, dst in zip(chunk, parts):
            psrc = prot[src][0]
            if placeholders(psrc) != placeholders(dst):
                try:
                    d2 = eng.translate(psrc)
                    if placeholders(psrc) == placeholders(d2):
                        dst = d2
                except Exception:
                    pass
            dst = np.restore(dst, prot[src][1])
            cache[src] = dst
        if ci % 5 == 0 or ci == len(chunks):
            json.dump(cache, open(cache_path, 'w', encoding='utf-8'), ensure_ascii=False)
            print(f'  {ci}/{len(chunks)} saved ({len(cache)} total)')
        time.sleep(0.12)
    json.dump(cache, open(cache_path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('done', len(cache))

if __name__ == '__main__':
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    main(limit)
