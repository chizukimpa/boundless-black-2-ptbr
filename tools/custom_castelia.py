#!/usr/bin/env python3
"""Troca as falas curtas dos pedestres de Castelia por frases customizadas."""

import json
import os

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
SRC = os.path.join(BASE, 'final_entries_v5_final.jsonl')
DST = os.path.join(BASE, 'final_entries_v6.jsonl')

LINES = {
    34: 'Tenho que jogar LoL',
    35: 'Jogo do Mengão já vai começar',
    36: 'Lucas Alves',
    37: 'O meme)',
    38: 'Tô em cima da hora!',
    39: 'Como assim, já são 9h?!',
    40: 'Opa, tudo bem? Tô na correria!',
    41: 'Perdi a hora!',
    42: 'Ai, meu joelho!',
    43: 'Oi! Tô na correria,[N]depois converso!',
    44: 'Ai, meu pé!',
    45: 'Fome... cadê o café?',
    46: 'Um, dois, três... corre!',
    47: 'O que é isso, meu Deus?',
    48: 'Como vai? Tô indo pro trampo!',
    49: 'Lalala... não quero trabalhar.',
    50: 'Yujuuu, sexta-feira!',
    51: 'Agora não, tô correndo!',
    52: 'Sai da frente, tô correndo!',
    53: 'Mmm... café.',
    54: 'Espere! Meu café!',
    55: 'Fiiiuuu! Chegando!',
    56: 'Mais rápido, pessoal!',
    57: 'Ha, ha, ha... o chefe não viu.',
}


def to_raw(text):
    raw = []
    i = 0
    while i < len(text):
        if text.startswith('[N]', i):
            raw.append(0xFFFE)
            i += 3
            continue
        raw.append(ord(text[i]))
        i += 1
    raw.append(0xFFFF)
    return raw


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
