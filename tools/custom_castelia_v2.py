#!/usr/bin/env python3
"""Segunda rodada de falas dos pedestres de Castelia (K-pop/memes)."""

import json
import os

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
SRC = os.path.join(BASE, 'final_entries_v5_final.jsonl')
DST = os.path.join(BASE, 'final_entries_v7.jsonl')

LINES = {
    34: 'Ele vai roubar meu botijão...',
    35: "You're under arrest...",
    36: 'Fancy... you',
    37: 'Ddi-ro-ri',
    38: 'NMIXX, CHANGE UP!',
    39: 'Lucas Alves O meme',
    40: 'Eles estão de olho em nós',
    41: 'Candy pink magic hole flip phone',
    42: 'Quero cagar...',
    43: 'Quero goonar...',
    44: 'Unabomber meu herói',
    45: 'Faz o L',
    46: "Flip-flop, party's up",
    47: 'Pop off, pop off, flipsy, baby',
    48: 'KiiiKiii bring you magic',
    49: 'Tenho que jogar LoL',
    50: 'Jogo do Mengão já vai começar',
    51: 'Tô em cima da hora!',
    52: 'Tô na correria!',
    53: 'Perdi a hora!',
    54: 'Ai, meu joelho!',
    55: 'Fome... cadê o café?',
    56: 'Yujuuu, sexta-feira!',
    57: 'Ha, ha, ha... o chefe não viu.',
}


def to_raw(text):
    return [ord(ch) for ch in text] + [0xFFFF]


def main():
    rows = [json.loads(line) for line in open(SRC, encoding='utf-8')]
    changed = 0
    for row in rows:
        if row['narc'] != 'game' or row['file'] != 209:
            continue
        text = LINES.get(row['entry'])
        if text is None:
            continue
        row['raw'] = to_raw(text)
        row['how'] = 'custom'
        changed += 1
    with open(DST, 'w', encoding='utf-8', newline='\n') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    print('changed', changed)
    print('wrote', DST)


if __name__ == '__main__':
    main()
