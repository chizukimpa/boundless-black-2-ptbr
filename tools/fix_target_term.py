#!/usr/bin/env python3
"""Troca 'objetivo' por 'alvo' nas descricoes de golpes/habilidades.

Bancos:
  sys 402 - descricoes de golpes
  sys 63  - descricoes de golpes/itens
  sys 375 - descricoes de habilidades
  sys 442 e15 - Pokedex que fala de alvo

Uso:
  python tools/fix_target_term.py
"""

import json
import os

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
SRC = os.path.join(BASE, 'final_entries_v3.jsonl')
DST = os.path.join(BASE, 'final_entries_v4.jsonl')

BANKS = {('sys', 402), ('sys', 63), ('sys', 375)}
EXTRA = {('sys', 442, 15)}

REPL = [
    ('objetivos', 'alvos'),
    ('Objetivos', 'Alvos'),
    ('objetivo', 'alvo'),
    ('Objetivo', 'Alvo'),
]


def fix_raw(raw):
    out = []
    segment = []

    def flush():
        if segment:
            text = ''.join(segment)
            for old, new in REPL:
                text = text.replace(old, new)
            out.extend(ord(ch) for ch in text)
            segment.clear()

    for c in raw:
        if c >= 0xF000 or c in (0xFFFE, 0xFFFF):
            flush()
            out.append(c)
        else:
            segment.append(chr(c))
    flush()
    return out


def main():
    rows = [json.loads(line) for line in open(SRC, encoding='utf-8')]
    changed = 0
    by_file = {}
    for row in rows:
        key = (row['narc'], row['file'], row['entry'])
        bank = (row['narc'], row['file'])
        if bank not in BANKS and key not in EXTRA:
            continue
        new_raw = fix_raw(row['raw'])
        if new_raw != row['raw']:
            row['raw'] = new_raw
            changed += 1
            by_file[bank] = by_file.get(bank, 0) + 1
    with open(DST, 'w', encoding='utf-8', newline='\n') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    print('changed', changed)
    for k, v in sorted(by_file.items(), key=lambda kv: -kv[1]):
        print(' ', k, v)
    print('wrote', DST)


if __name__ == '__main__':
    main()
