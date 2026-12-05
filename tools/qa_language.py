#!/usr/bin/env python3
"""Lista resquicios de espanhol e de portugues europeu no texto final.

Uso:
  python tools/qa_language.py > work/qa_language.txt
"""

import json
import re
from collections import Counter

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
FINAL = BASE + r'\final_entries.jsonl'
ORIG = BASE + r'\strings_orig.jsonl'
OUT = BASE + r'\qa_language.txt'

OTHER_LANG = {('sys', f) for f in [445, 446, 447, 448, 449, 452, 453,
                                    458, 459, 460, 461, 462, 463, 467, 469,
                                    490, 491, 492, 493, 494]}

# Termos que praticamente só aparecem em espanhol.
SPANISH = [
    'puede', 'pueden', 'puedes', 'puedo', 'podr\u00eda', 'podr\u00edan',
    'tiene', 'tienen', 'tienes', 'hacer', 'hace', 'hacen', 'ahora',
    'trabajo', 'rango', 'nuevo', 'nueva', 'nuevos', 'nuevas',
    'm\u00e1s', 'del', 'los', 'las', 'es', 'son', 'muy', 'pero',
    'tambi\u00e9n', 'usted', 'ustedes', 'encargarte', 'sondeos', 'sondeo',
    'establecer', 'uni\u00f3n', 'apartir', 'enquente', '\u00a1', '\u00bf',
    '\u00f1',
]

# Termos/construcoes claramente de portugues europeu.
PT_PT = [
    'ecr\u00e3', 'equipa', 'comboio', 'autocarro', 'telem\u00f3vel',
    'ficheiro', 'utilizador', 'pequeno-almo\u00e7o', 'casa de banho',
    'montra', 'talho', 'peixaria', 'malta', 'champ\u00f4', 'pastelaria',
    'podes', 'poder\u00e1', 'poder\u00e3o', 'convosco', 'v\u00f3s',
    'ao passo que', 'de modo que', 'encontra-se a ', 'encontrava-se a ',
    'est\u00e1 a ', 'est\u00e3o a ', 'estou a ', 'estava a ', 'estavam a ',
]

SUFFIX = [r'\b\w+ci\u00f3n\b', r'\b\w+ciones\b']


def clean(raw):
    out = []
    for c in raw:
        if c == 0xFFFE:
            out.append(' ')
        elif 0x20 <= c <= 0x7E or 0xA0 <= c <= 0x24F:
            out.append(chr(c))
    return re.sub(r'\s+', ' ', ''.join(out)).strip()


def matches(text, terms):
    hits = []
    for term in terms:
        if term in ('\u00a1', '\u00bf', '\u00f1'):
            if term in text:
                hits.append(term)
        elif term.endswith(' '):
            if term in text.lower():
                hits.append(term.strip())
        elif re.search(r'(?<!\w)' + re.escape(term) + r'(?!\w)', text,
                       re.I | re.UNICODE):
            hits.append(term)
    for pattern in SUFFIX:
        m = re.search(pattern, text, re.I | re.UNICODE)
        if m:
            hits.append(m.group(0))
    return sorted(set(hits))


def main():
    orig = {}
    for line in open(ORIG, encoding='utf-8'):
        o = json.loads(line)
        orig[(o['narc'], o['file'], o['entry'])] = o.get('text', '')

    rows = []
    for line in open(FINAL, encoding='utf-8'):
        o = json.loads(line)
        text = clean(o['raw'])
        if not text or text.strip('? ') == '':
            continue
        es = matches(text, SPANISH)
        pt = matches(text, PT_PT)
        if es or pt:
            rows.append((o['narc'], o['file'], o['entry'], o.get('how'),
                         es, pt, text,
                         orig.get((o['narc'], o['file'], o['entry']), '')))

    print('total:', len(rows))
    print('por arquivo:', Counter((r[0], r[1]) for r in rows).most_common(30))
    print('termos ES:', Counter(x for r in rows for x in r[4]).most_common(30))
    print('termos PT-PT:', Counter(x for r in rows for x in r[5]).most_common(30))
    print()

    for r in rows:
        if not r[4]:
            continue
        tag = 'OTHER' if (r[0], r[1]) in OTHER_LANG else ''
        print(f'[ES {r[0]} f{r[1]} e{r[2]} {r[3]} {tag}] {r[4]} :: {r[6][:300]!r}')
        if r[7]:
            print(f'    EN: {r[7][:240]!r}')

    print('\n=== PT-PT ===')
    for r in rows:
        if not r[5]:
            continue
        tag = 'OTHER' if (r[0], r[1]) in OTHER_LANG else ''
        print(f'[PT {r[0]} f{r[1]} e{r[2]} {r[3]} {tag}] {r[5]} :: {r[6][:300]!r}')
        if r[7]:
            print(f'    EN: {r[7][:240]!r}')


if __name__ == '__main__':
    main()
