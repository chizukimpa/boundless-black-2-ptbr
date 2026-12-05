import json, collections, os, sys
import romfs, ndspy.narc
import gen5text as g5
from config import WORK as BASE
from config import HACK

def build(final_path, out_rom):
    plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]
    final = [json.loads(l) for l in open(final_path, encoding='utf-8')]
    assert len(plan) == len(final)
    by_key = {(p['narc'], p['file'], p['entry']): f['raw'] for p, f in zip(plan, final)}
    order = collections.defaultdict(list)
    for p in plan:
        order[(p['narc'], p['file'])].append((p['entry'], by_key[(p['narc'], p['file'], p['entry'])]))
    rom = romfs.Rom(HACK)
    replacements = {}
    for path, label in [('a/0/0/2', 'sys'), ('a/0/0/3', 'game')]:
        fid = rom.root.id_of(path)
        narc = ndspy.narc.NARC(rom.read(fid))
        new_files = list(narc.files)
        for fi in range(len(narc.files)):
            info = g5.parse_file(bytes(narc.files[fi]))
            n = len(info['entries'])
            entries = [None] * n
            for e, raw in order.get((label, fi), []):
                if 0 <= e < n:
                    entries[e] = list(raw)
            for i in range(n):
                if entries[i] is None:
                    entries[i] = list(info['entries'][i])
            new_files[fi] = g5.build_file(info, entries, unknowns=info['unknowns'])
        narc.files = new_files
        replacements[fid] = narc.save()
    size, _ = rom.write_patched(out_rom, replacements)
    return size

if __name__ == '__main__':
    print(build(sys.argv[1], sys.argv[2]))
