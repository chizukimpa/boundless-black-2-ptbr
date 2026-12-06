#!/usr/bin/env python3
"""Corrige diálogos com BE01 + BE00 (páginas duplicadas/vazias).

Para cada entrada que tem as duas quebras, remove os BE00 e reflowa
cada página para no máximo 2 linhas, preservando os comandos.
"""

import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import game_text as gt

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
SRC = os.path.join(BASE, 'final_entries_v5.jsonl')
DST = os.path.join(BASE, 'final_entries_v5_reflow.jsonl')


def plain(raw):
    out = []
    for t in gt.tokenize(raw):
        out.append(t[1] if t[0] == 't' else ' ')
    return ''.join(out)


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def command_multiset(raw):
    result = Counter()
    for t in gt.tokenize(raw):
        if t[0] == 'cmd':
            words = tuple(t[1])
            if len(words) >= 2 and words[0] == 0xF000 and words[1] == 0xBE00:
                continue
            result[words] += 1
    return result


def reflow_entry(raw):
    toks = gt.tokenize(raw)
    pages = []
    cur = []
    pcmd = None
    for t in toks:
        if t[0] == 'end':
            break
        if t[0] == 'page':
            pages.append((pcmd, cur))
            pcmd = t[1]
            cur = []
        else:
            cur.append(t)
    pages.append((pcmd, cur))

    out = []
    for idx, (cmd, ptoks) in enumerate(pages):
        if idx > 0:
            out.append(('page', cmd or (0xF000, 0xBE01, 0x0000)))
        clean = []
        for t in ptoks:
            if (t[0] == 'cmd' and len(t[1]) >= 2 and
                    t[1][0] == 0xF000 and t[1][1] == 0xBE00):
                clean.append(('t', ' '))
            else:
                clean.append(t)
        if not clean:
            continue
        text, cmds, xs = gt.render_page(clean)
        rt = gt.restore_page(text, cmds, xs)
        flowed = gt.reflow(rt, max_width=185, max_lines=2, allow_pages=True)
        while flowed and (flowed[-1][0] in ('page', 'nl') or
                          (flowed[-1][0] == 't' and flowed[-1][1] == ' ')):
            flowed.pop()
        out.extend(flowed)

    while out and (out[-1][0] in ('page', 'nl') or
                   (out[-1][0] == 't' and out[-1][1] == ' ')):
        out.pop()
    new = gt.tokens_to_raw(out)
    while new and new[-1] == 0xFFFF:
        new.pop()
    new.append(0xFFFF)
    return new


def main():
    rows = [json.loads(line) for line in open(SRC, encoding='utf-8')]
    changed = 0
    skipped_text = []
    skipped_cmd = []
    for row in rows:
        raw = row['raw']
        n1 = sum(1 for i in range(len(raw) - 1)
                 if raw[i] == 0xF000 and raw[i + 1] == 0xBE01)
        n0 = sum(1 for i in range(len(raw) - 1)
                 if raw[i] == 0xF000 and raw[i + 1] == 0xBE00)
        if not (n1 and n0):
            continue
        new = reflow_entry(raw)
        if norm(plain(raw)) != norm(plain(new)):
            skipped_text.append((row['narc'], row['file'], row['entry']))
            continue
        if command_multiset(raw) != command_multiset(new):
            skipped_cmd.append((row['narc'], row['file'], row['entry']))
            continue
        row['raw'] = new
        row['how'] = 'reflow-fix'
        changed += 1

    with open(DST, 'w', encoding='utf-8', newline='\n') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    print('changed', changed)
    print('text mismatch', len(skipped_text), skipped_text[:20])
    print('command mismatch', len(skipped_cmd), skipped_cmd[:20])
    print('wrote', DST)


if __name__ == '__main__':
    main()
