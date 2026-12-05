import json, re, os, sys, io, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import game_text as gt
import gen5text as g5
from config import WORK as BASE

# ---- load mappings ----
plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]
nd = json.load(open(f'{BASE}/name_dicts.json', encoding='utf-8'))
manual = {}
for name in ['moves','abilities','items','locations','classes','ui']:
    manual[name] = json.load(open(f'{BASE}/manual_{name}.json', encoding='utf-8'))
cats = json.load(open(f'{BASE}/categories_cache.json', encoding='utf-8'))
cache = {}
if os.path.exists(f'{BASE}/generic_cache.json'):
    cache = json.load(open(f'{BASE}/generic_cache.json', encoding='utf-8'))
if os.path.exists(f'{BASE}/generic_fixed.json'):
    cache.update(json.load(open(f'{BASE}/generic_fixed.json', encoding='utf-8')))
print('cache', len(cache))

def clean(t):
    return re.sub(r'\s+', ' ', t.replace('[0020]', ' ')).strip()

def text_tokens(s):
    return [('t', ch) for ch in s]

DIALOG_REPL = None

def build_dialog_repl():
    global DIALOG_REPL
    repl = {}
    for d in (nd.get('location', {}), manual['locations']):
        for en, pt in d.items():
            if en == pt or len(en) < 4 or '[' in en or '－' in en:
                continue
            repl[en] = pt
    special = {'BlackGlasses', 'SquirtBottle', 'Dowsing MCHN', 'Colress MCHN',
               'Up-Grade', 'Casteliacone', 'Elixir'}
    for d in (nd.get('item', {}), manual['items']):
        for en, pt in d.items():
            if len(en) < 4 or '[' in en or en == pt:
                continue
            if ' ' in en or en in special:
                repl[en] = pt
    types = dict(nd.get('type', {})); types['Fairy'] = 'Fada'
    for en, pt in types.items():
        if en == pt:
            continue
        repl[f'tipo {en}'] = f'tipo {pt}'
        repl[f'{en}-type'] = f'tipo {pt}'
    DIALOG_REPL = sorted(repl.items(), key=lambda kv: -len(kv[0]))

def postprocess_pt(s):
    global DIALOG_REPL
    if DIALOG_REPL is None:
        build_dialog_repl()
    for en, pt in DIALOG_REPL:
        if en in s:
            s = s.replace(en, pt)
    s = s.replace('Pokemon', 'Pokémon').replace('pokemon', 'pokémon')
    s = s.replace('POKEMON', 'POKÉMON')
    repl = {
        'ecrã': 'tela', 'Ecrã': 'Tela', 'ecrãs': 'telas',
        'equipa': 'equipe', 'Equipa': 'Equipe', 'equipas': 'equipes',
        'comboio': 'trem', 'Comboio': 'Trem', 'comboios': 'trens',
        'autocarro': 'ônibus', 'Autocarro': 'Ônibus',
        'telemóvel': 'celular', 'Telemóvel': 'Celular',
        'ficheiro': 'arquivo', 'Ficheiro': 'Arquivo',
    }
    for a, b in repl.items():
        s = s.replace(a, b)
    for a, b in {'Future': 'Futuro', 'Huh': 'Hã', 'Wow': 'Uau', 'Hey': 'Ei',
                 'Thanks': 'Obrigado', 'Please': 'Por favor'}.items():
        s = re.sub(r'\b' + a + r'\b', b, s)
    s = re.sub(r'[ \t]{2,}', ' ', s)
    return s.strip()

def map_name(kind, name):
    name = clean(name)
    # priority: manual, base dict, english
    if name in manual[kind]:
        return manual[kind][name]
    d = nd.get({'moves':'move','abilities':'ability','items':'item','locations':'location','classes':'class'}.get(kind,''), {})
    if name in d:
        return d[name]
    return None

def translate_pages(raw, mode, allow_pages, max_lines_override=None):
    toks = gt.tokenize(raw)
    pages = gt.split_pages(toks)
    out = []
    for pi, (pcmd, ptoks) in enumerate(pages):
        text, cmds, xs = gt.render_page(ptoks)
        pt = cache.get(text)
        if pt is None:
            # try without trailing/leading spaces
            pt = cache.get(text.strip())
        if pi > 0:
            out.append(('page', pcmd or (0xF000, 0xBE01, 0)))
            out.append(('nl',))
        if pt is None or not re.search(r'[A-Za-zÀ-ÿ]', text):
            out.extend(ptoks)
            continue
        pt = postprocess_pt(pt)
        rt = gt.restore_page(pt, cmds, xs)
        orig_lines = 1 + sum(1 for t in ptoks if t[0] == 'nl')
        if max_lines_override is not None:
            ml = max_lines_override
        else:
            ml = max(2, orig_lines) if mode == 'dialogue' else max(2, orig_lines)
        flowed = gt.reflow(rt, max_width=185, max_lines=ml, allow_pages=allow_pages)
        # strip trailing page commands
        while flowed and (flowed[-1][0] in ('page', 'nl') or
                          (flowed[-1][0] == 't' and flowed[-1][1] == ' ')):
            flowed.pop()
        out.extend(flowed)
    while out and (out[-1][0] in ('page', 'nl') or
                   (out[-1][0] == 't' and out[-1][1] == ' ')):
        out.pop()
    return gt.tokens_to_raw(out)

def is_blank_or_symbol(text):
    return not re.search(r'[A-Za-zÀ-ÿ]', clean(text))

# ---- name tables (index-aligned banks) ----
NAME_TABLES = {'item': {}, 'class': {}, 'species': {}}

def _raw_text(raw):
    return clean(g5.decode_text(list(raw)))

def build_name_tables():
    for r in plan:
        if r['narc'] != 'sys':
            continue
        if r['file'] == 64:
            if r['mode'] == 'tm' and r['pt']:
                t = clean(r['pt'])
            elif r['mode'] == 'translate':
                t = _raw_text(h_item_name(r))
            else:
                continue
            NAME_TABLES['item'][r['entry']] = t
        elif r['file'] == 383:
            if r['mode'] == 'tm' and r['pt']:
                t = clean(r['pt'])
            elif r['mode'] == 'translate':
                t = _raw_text(h_class(r))
            else:
                continue
            NAME_TABLES['class'][r['entry']] = t
        elif r['file'] == 90:
            t = clean(r['en'])
            NAME_TABLES['species'][r['entry']] = t

# ---- handlers ----
def h_item_name(r):
    t = clean(r['en'])
    if t in ('???', '--', '-----') or re.fullmatch(r'(TM|HM)\d+', t) or not re.search(r'[A-Za-z]', t):
        return r['raw']
    pt = map_name('items', t)
    if pt is None:
        pt = t
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def h_move_name(r):
    t = clean(r['en'])
    if t in ('???', '--', '-----'):
        return r['raw']
    pt = map_name('moves', t)
    return gt.tokens_to_raw(gt.restore_page(pt or t, [], []))

def h_ability_name(r):
    t = clean(r['en'])
    if t in ('???', '--', '-----'):
        return r['raw']
    pt = map_name('abilities', t)
    return gt.tokens_to_raw(gt.restore_page(pt or t, [], []))

def h_location(r):
    t = clean(r['en'])
    if t.startswith('－'):
        return r['raw']
    pt = map_name('locations', t)
    if pt is None:
        # route pattern
        m = re.fullmatch(r'Route (\d+)( Gate)?', t)
        if m:
            pt = f'Rota {m.group(1)}' + (' Portão' if m.group(2) else '')
        else:
            pt = t
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def h_class(r):
    t = clean(r['en'])
    pt = map_name('classes', t)
    if pt is None:
        # keep proper names
        return r['raw']
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def h_category(r):
    t = clean(r['en'])
    if not t.endswith(' Pokémon'):
        return r['raw']
    pre = t[:-len(' Pokémon')].strip()
    if not pre or set(pre) <= {'?', '？'}:
        pt = 'Pokémon ?????'
    else:
        c = cats.get(pre, pre).strip()
        c = c[:1].upper() + c[1:] if c else c
        pt = ('Pokémon ' + c).strip()
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def build_ui_segments():
    seg = {}
    for k, v in manual['ui'].items():
        if '[F000]' in k:
            # map the text before the first command
            pre = k.split('[F000]')[0]
            if pre.strip():
                seg[pre.strip()] = v.split('[F000]')[0].strip()
            continue
        kp = k.split('[N]'); vp = v.split('[N]')
        if len(kp) == len(vp):
            for a, b in zip(kp, vp):
                if a.strip():
                    seg[a.strip()] = b.strip()
        else:
            seg[k.strip()] = v.strip()
    seg.update({
        'Received:': 'Recebida em: ',
        'Zephyr Badge': 'Insígnia Zephyr', 'Hive Badge': 'Insígnia Hive',
        'Plain Badge': 'Insígnia Simples', 'Fog Badge': 'Insígnia Névoa',
        'Storm Badge': 'Insígnia Tempestade', 'Mineral Badge': 'Insígnia Mineral',
        'Glacier Badge': 'Insígnia Geleira', 'Rising Badge': 'Insígnia Ascendente',
    })
    return seg

UI_SEG = build_ui_segments()

def h_ui(r):
    toks = gt.tokenize(r['raw'])
    out = []
    run = []
    def flush():
        nonlocal run
        if run:
            text = ''.join(run)
            key = re.sub(r'\s+', ' ', text).strip()
            pt = UI_SEG.get(key, text.strip())
            if text.startswith(' ') and not pt.startswith(' '):
                pt = ' ' + pt
            if text.endswith(' ') and not pt.endswith(' '):
                pt = pt + ' '
            out.extend(text_tokens(pt))
            run = []
    for t in toks:
        if t[0] == 't':
            run.append(t[1])
        else:
            flush()
            if t[0] != 'end':
                out.append(t)
    flush()
    return gt.tokens_to_raw(out)

def h_height(r):
    t = clean(r['en'])
    if t.startswith('???'):
        return gt.tokens_to_raw(gt.restore_page('???,? m', [], []))
    m = re.fullmatch(r"(\d+)'(\d+)\"", t)
    if not m:
        return r['raw']
    inches = int(m.group(1)) * 12 + int(m.group(2))
    meters = inches * 0.0254
    s = f'{meters:.1f}'.replace('.', ',') + ' m'
    return gt.tokens_to_raw(gt.restore_page(s, [], []))

def h_weight(r):
    t = clean(r['en'])
    if t.startswith('???'):
        return gt.tokens_to_raw(gt.restore_page('???,? kg', [], []))
    m = re.fullmatch(r'([\d.]+) lbs\.', t)
    if not m:
        return r['raw']
    kg = float(m.group(1)) * 0.45359237
    s = f'{kg:.1f}'.replace('.', ',') + ' kg'
    return gt.tokens_to_raw(gt.restore_page(s, [], []))

def last_text_run(toks):
    runs = []
    cur = []
    for t in toks:
        if t[0] == 't':
            cur.append(t[1])
        else:
            if cur: runs.append(''.join(cur)); cur = []
    if cur: runs.append(''.join(cur))
    return runs

def h_item_article(r):
    raw = list(r['raw'])
    # locate color/item command F000 FF00 0001 00XX
    idx = None
    for i in range(len(raw) - 4):
        if raw[i] == 0xF000 and raw[i+1] == 0xFF00 and raw[i+2] == 0x0001:
            idx = i
            break
    if idx is None:
        return r['raw']
    name = ''.join(chr(c) for c in raw[idx+4:] if c != 0xFFFF).strip()
    if not name or name in ('???', '--', '-----'):
        return r['raw']
    pt = map_name('items', name) or name
    prefix = raw[:idx]
    # drop the article text after F000 BD01 0000 (a, an, spaces) up to the next command
    for j in range(len(prefix) - 3):
        if prefix[j] == 0xF000 and prefix[j+1] in (0xBD01, 0xBD02, 0xBD03) and prefix[j+2] == 0x0000:
            prefix = raw[:j+3]
            break
    return prefix + raw[idx:idx+4] + [ord(c) for c in pt] + [0xFFFF]

PLURAL_MAP = None

def build_plural_map():
    global PLURAL_MAP
    names = set(nd.get('item', {}).keys()) | set(manual['items'].keys())
    for r in plan:
        if r['narc'] == 'sys' and r['file'] == 64:
            t = clean(r['en'])
            if t and t not in ('???', '--', '-----') and not re.fullmatch(r'(TM|HM)\d+', t):
                names.add(t)
    m = {}
    for n in names:
        m[n] = n
        m[n + 's'] = n
        m[n + 'es'] = n
        if n.endswith('y'):
            m[n[:-1] + 'ies'] = n
        if n.endswith('f'):
            m[n[:-1] + 'ves'] = n
        if n.endswith('fe'):
            m[n[:-2] + 'ves'] = n
    PLURAL_MAP = m

def h_item_plural(r):
    global PLURAL_MAP
    if PLURAL_MAP is None:
        build_plural_map()
    t = clean(r['en'])
    if t in ('???', '--', '-----'):
        return r['raw']
    singular = PLURAL_MAP.get(t, t)
    pt = map_name('items', singular) or map_name('items', t) or t
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def _article_name(raw):
    idx = None
    for i in range(len(raw) - 4):
        if raw[i] == 0xF000 and raw[i+1] == 0xFF00 and raw[i+2] == 0x0001:
            idx = i
            break
    if idx is None:
        return None, raw
    name = ''.join(chr(c) for c in raw[idx+4:] if c != 0xFFFF).strip()
    prefix = raw[:idx]
    for j in range(len(prefix) - 3):
        if prefix[j] == 0xF000 and prefix[j+1] in (0xBD01, 0xBD02, 0xBD03) and prefix[j+2] == 0x0000:
            prefix = raw[:j+3]
            break
    return name, prefix + raw[idx:idx+4]

def h_class_article(r):
    t = clean(r['en'])
    t2 = re.sub(r'^(a|an) ', '', t)
    pt = map_name('classes', t2)
    if pt is None:
        return r['raw']
    return gt.tokens_to_raw(gt.restore_page(pt, [], []))

def h_species_article(r):
    raw = list(r['raw'])
    name, prefix = _article_name(raw)
    if not name:
        return r['raw']
    return prefix + [ord(c) for c in name] + [0xFFFF]

HANDLERS = {
    ('sys', 64): h_item_name, ('sys', 403): h_move_name, ('sys', 374): h_ability_name,
    ('sys', 109): h_location, ('sys', 383): h_class, ('sys', 464): h_category,
    ('sys', 495): h_ui, ('sys', 451): h_height, ('sys', 471): h_weight,
    ('sys', 481): h_item_article, ('sys', 482): h_item_plural, ('sys', 485): h_class_article,
    ('sys', 483): h_species_article,
}

MODE = {}
# battle
for f in [16, 17, 18, 19]:
    MODE[('sys', f)] = ('battle', False, 3)
# descriptions
for f in [63, 375, 402]:
    MODE[('sys', f)] = ('description', False, 3)
# dex
for f in [442]:
    MODE[('sys', f)] = ('dex', False, 4)
# dialogue banks
for f in [50, 51, 53, 366, 376, 381, 407, 454, 455, 456, 457, 472, 473, 474, 475, 476, 477]:
    MODE[('sys', f)] = ('dialogue', True, 2)


def _make_override(text):
    cmds = [(0xF000, 0x0100, 0x0001, 0x0001)]
    toks = gt.restore_page(text, cmds, [])
    toks = gt.reflow(toks, max_width=185, max_lines=2, allow_pages=True)
    return gt.tokens_to_raw(toks)

MANUAL_RAWS = {
    ('sys', 296, 0): _make_override('Um monstro humanoide atacou-o, mas de alguma forma __C0__ conseguiu escapar da sala.'),
    ('sys', 296, 10): _make_override('Um monstro humanoide atacou-a, mas de alguma forma __C0__ conseguiu escapar da sala.'),
}

def resolve(r):
    key = (r['narc'], r['file'], r['entry'])
    if key in MANUAL_RAWS:
        return MANUAL_RAWS[key], 'manual'
    bank = (r['narc'], r['file'])
    if r['mode'] == 'tm':
        return r['pt_raw'], 'tm'
    if r['mode'] in ('keep', 'empty', 'skip'):
        return r['raw'], r['mode']
    if bank in HANDLERS:
        return HANDLERS[bank](r), 'handler'
    mode, allow_pages, ml = MODE.get(bank, ('dialogue' if r['narc'] == 'game' else 'description', True, 2))
    return translate_pages(r['raw'], mode, allow_pages, ml), 'cache'


def main():
    out = []
    stats = collections.Counter()
    for r in plan:
        raw, how = resolve(r)
        stats[how] += 1
        out.append(dict(narc=r['narc'], file=r['file'], entry=r['entry'], raw=raw, how=how))
    print(dict(stats))
    with open(f'{BASE}/final_entries.jsonl', 'w', encoding='utf-8') as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('wrote final_entries.jsonl', len(out))

if __name__ == '__main__':
    main()
