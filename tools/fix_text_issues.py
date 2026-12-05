#!/usr/bin/env python3
"""Corrige dois problemas de texto da v1.0.2.

1. Rotulos de UI que viraram "ARTIGO"/"Artigo" no menu/resumo do Pokemon.
2. Mensagens de batalha "usou [golpe]" que ficaram com o nome do golpe em
   portugues; usa o nome em ingles do texto original (plan.jsonl).

Uso:
  python tools/fix_text_issues.py --plan work/plan.jsonl \\
      --final work/final_entries.jsonl --out work/final_entries_fixed.jsonl

O arquivo de saida deve ser usado no lugar de final_entries.jsonl no
make_all_names_en.py (ou o resultado deve passar por ele).
"""

from __future__ import annotations

import argparse
import json
import sys

ITEM_KEYS = {
    ('sys', 13, 102): 'ITEM',
    ('sys', 121, 39): 'ITEM',
    ('sys', 165, 67): 'ITEM',
    ('sys', 178, 120): 'ITEM',
    ('sys', 415, 79): 'ITEM',
    ('sys', 179, 4): 'Item',
}

BATTLE_BANK = ('sys', 16)


def _load_jsonl(path: str) -> list[dict]:
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f]


def _write_jsonl(path: str, rows: list[dict]) -> None:
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')


def fix_ui(final: list[dict]) -> int:
    count = 0
    for row in final:
        key = (row['narc'], row['file'], row['entry'])
        text = ITEM_KEYS.get(key)
        if text is None:
            continue
        row['raw'] = [ord(ch) for ch in text] + [0xFFFF]
        count += 1
    return count


def fix_battle(plan: list[dict], final: list[dict]) -> tuple[int, list[tuple[int, str]]]:
    plan_by_key = {(p['narc'], p['file'], p['entry']): p for p in plan}
    count = 0
    skipped: list[tuple[int, str]] = []

    for row in final:
        if (row['narc'], row['file']) != BATTLE_BANK:
            continue
        entry = row['entry']
        if entry < 3:
            continue
        original = plan_by_key.get((row['narc'], row['file'], entry))
        if original is None:
            skipped.append((entry, 'sem plan'))
            continue

        en = list(original['raw'])
        pt = list(row['raw'])
        try:
            en_break = en.index(0xFFFE)
            pt_break = pt.index(0xFFFE)
            en_end = en.index(0x21, en_break)
            pt_end = pt.index(0x21, pt_break)
        except ValueError:
            skipped.append((entry, 'sem quebra/!'))
            continue

        new_raw = pt[:pt_break + 1] + en[en_break + 1:en_end] + pt[pt_end:]
        if new_raw != pt:
            row['raw'] = new_raw
            count += 1

    return count, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True, help='work/plan.jsonl')
    parser.add_argument('--final', required=True, help='work/final_entries.jsonl')
    parser.add_argument('--out', required=True, help='arquivo de saida')
    args = parser.parse_args(argv)

    plan = _load_jsonl(args.plan)
    final = _load_jsonl(args.final)
    if len(plan) != len(final):
        print(f'ERRO: plan tem {len(plan)} linhas e final tem {len(final)}', file=sys.stderr)
        return 2

    ui = fix_ui(final)
    battle, skipped = fix_battle(plan, final)
    _write_jsonl(args.out, final)
    print(f'UI corrigidos: {ui}')
    print(f'Batalhas corrigidas: {battle}')
    print(f'Pulados: {len(skipped)}')
    print(f'escrito: {args.out}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
