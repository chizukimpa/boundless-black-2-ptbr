import json, re, ahocorasick
from config import WORK as BASE

def build_names():
    nd = json.load(open(f'{BASE}/name_dicts.json', encoding='utf-8'))
    names = set()
    names.update(nd.get('species', {}).keys())
    names.update(nd.get('trainer', {}).keys())
    # all current species and trainer entries (including new hack entries)
    for line in open(f'{BASE}/plan.jsonl', encoding='utf-8'):
        r = json.loads(line)
        if (r['narc'], r['file']) in (('sys', 90), ('sys', 382)):
            t = r['en'].replace('[0020]', ' ').strip()
            if t and not re.search(r'\[', t):
                names.add(t)
    manual = [
        'Cheren','Bianca','Juniper','Alder','Hilda','Hilbert','Nate','Rosa','Colress',
        'Ghetsis','Iris','Drayden','Elesa','Skyla','Clay','Erika','Brock','Misty',
        'Cynthia','Steven','Wallace','Diantha','Leon','Kukui','Lillie','Hau','Gladion',
        'Mallow','Lana','Kiawe','Sophocles','Olivia','Hapu','Nanu','Hala','Molayne',
        'Ilima','Acerola','Mina','Ryuki','Plumeria','Guzma','Professor Oak','Oak',
        'Professor Elm','Elm','Professor Birch','Birch','Professor Rowan','Rowan',
        'Professor Juniper','Juniper','Professor Sycamore','Sycamore','Professor Kukui',
        'Professor Magnolia','Magnolia','Sonia','Hop','Bede','Marnie','Raihan','Piers',
        'Nessa','Milo','Kabu','Gordie','Melony','Opal','Allister','Bea','Alister',
        'Nemona','Arven','Penny','Clavell','Geeta','Larry','Katy','Brassius','Iono',
        'Kofu','Grusha','Ryme','Tulip','Dendra','Miriam','Sada','Turo','Jacq','Raifort',
        'Professor Sada','Professor Turo','Professor Friede','Friede','Liko','Roy',
    ]
    names.update(manual)
    # drop names with control markers or too long
    names = {n.strip() for n in names if n.strip() and len(n.strip()) <= 40 and '[' not in n and ']' not in n}
    return sorted(names, key=len, reverse=True)

def build_automaton(names):
    A = ahocorasick.Automaton()
    for i, n in enumerate(names):
        A.add_word(n, (i, n))
    A.make_automaton()
    return A

WORD = re.compile(r'[0-9A-Za-zÀ-ÿ_]')

def protect(text, A):
    matches = []
    for end, (idx, name) in A.iter(text):
        start = end - len(name) + 1
        if start > 0 and WORD.match(text[start-1]):
            continue
        if end + 1 < len(text) and WORD.match(text[end+1]):
            continue
        matches.append((start, end + 1, name))
    if not matches:
        return text, {}
    # keep longest at each start, remove overlaps
    matches.sort(key=lambda x: (x[0], -(x[1]-x[0])))
    chosen = []
    last_end = -1
    for s, e, n in matches:
        if s >= last_end:
            chosen.append((s, e, n)); last_end = e
    out = []
    pos = 0
    cmap = {}
    for s, e, n in chosen:
        out.append(text[pos:s])
        tok = f'__N{len(cmap)}__'
        cmap[tok] = n
        out.append(tok)
        pos = e
    out.append(text[pos:])
    return ''.join(out), cmap

NAME_RE = re.compile(r'_{0,3}\s*N\s*(\d+)\s*_{0,3}', re.IGNORECASE)

def restore(text, cmap):
    def sub(m):
        return cmap.get(f'__N{m.group(1)}__', m.group(0))
    return NAME_RE.sub(sub, text)

if __name__ == '__main__':
    names = build_names()
    A = build_automaton(names)
    for t in ['Rosa', 'Nate and Rosa went to Olivine City.', 'N is watching. Blue is a color.']:
        p, c = protect(t, A)
        print(repr(t), '->', repr(p), c)
        print('  restore:', repr(restore(p, c)))
