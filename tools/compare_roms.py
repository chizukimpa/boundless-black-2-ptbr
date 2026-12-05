import romfs, ndspy.narc, gen5text as g5
import collections, sys
from config import HACK
from config import FINAL

def load(path):
    r = romfs.Rom(path)
    out = {}
    for label, p in [('sys','a/0/0/2'), ('game','a/0/0/3')]:
        n = ndspy.narc.NARC(r.read(r.root.id_of(p)))
        out[label] = n
    return r, out

rh, h = load(HACK)
rf, f = load(FINAL)
print('header same:', rh.header[:0x160] == rf.header[:0x160])
for label in ('sys','game'):
    print('=====', label, 'files', len(h[label].files), len(f[label].files))
    bad = []
    total = 0
    for i in range(min(len(h[label].files), len(f[label].files))):
        try:
            a = g5.parse_file(bytes(h[label].files[i]))
            b = g5.parse_file(bytes(f[label].files[i]))
        except Exception as e:
            bad.append((i, 'parse', str(e)))
            continue
        total += len(b['entries'])
        if len(a['entries']) != len(b['entries']):
            bad.append((i, len(a['entries']), len(b['entries'])))
    print('entries', total, 'bad', len(bad))
    print(bad[:10])
print('sys file 54 entry 11:')
b = g5.parse_file(bytes(f['sys'].files[54]))
print(' ', repr(g5.decode_text(b['entries'][11])))
print('sys file 442 entry 1:')
b = g5.parse_file(bytes(f['sys'].files[442]))
print(' ', repr(g5.decode_text(b['entries'][1]))[:160])
print('game file 677 entry 0:')
b = g5.parse_file(bytes(f['game'].files[677]))
print(' ', repr(g5.decode_text(b['entries'][0])))
