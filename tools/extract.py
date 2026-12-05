import os
import ndspy.rom, ndspy.narc
import gen5text as g
import json, sys, io, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from config import HACK as PATCHED
from config import ORIGINAL
from config import WORK


def extract(path, label):
    rom = ndspy.rom.NintendoDSRom.fromFile(path)
    out = []
    stats = collections.Counter()
    for fid, narc_label in [(349, 'sys'), (350, 'game')]:
        narc = ndspy.narc.NARC(rom.files[fid])
        stats[narc_label + '_files'] = len(narc.files)
        for i, f in enumerate(narc.files):
            info = g.parse_file(bytes(f))
            for j, e in enumerate(info['entries']):
                txt = g.decode_text(e)
                out.append(dict(narc=narc_label, file=i, entry=j, text=txt,
                                raw=[c for c in e], unk=info['unknowns'][j],
                                sections=info['num_sections']))
                stats['strings'] += 1
                stats['chars'] += len(txt)
                stats['pages'] += txt.count('[F000]BE01') + 1
    with open(os.path.join(WORK, f'strings_{label}.jsonl'), 'w', encoding='utf-8') as fh:
        for row in out:
            fh.write(json.dumps(row, ensure_ascii=False) + '\n')
    print(label, dict(stats))
    return out


if __name__ == '__main__':
    a = extract(PATCHED, 'patch')
    b = extract(ORIGINAL, 'orig')
    # compare files by (narc,file,entry)
    ka = {(r['narc'], r['file'], r['entry']): r['text'] for r in a}
    kb = {(r['narc'], r['file'], r['entry']): r['text'] for r in b}
    only_a = [k for k in ka if k not in kb]
    only_b = [k for k in kb if k not in ka]
    diff = [k for k in ka if k in kb and ka[k] != kb[k]]
    print('patch strings:', len(ka), 'orig strings:', len(kb))
    print('only patch:', len(only_a), 'only orig:', len(only_b), 'changed:', len(diff))
    print('sample new:', [(k, ka[k][:80]) for k in only_a[:5]])
    print('sample changed:', [(k, kb[k][:60], '=>', ka[k][:60]) for k in diff[:5]])
