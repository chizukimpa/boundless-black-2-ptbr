import json, re, collections, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from config import WORK as BASE
cache = json.load(open(f'{BASE}/generic_cache.json', encoding='utf-8'))
EN = set('the you your is are was were to of and an it that this with for in on at be have has will can i me my we our they them their but not no yes from as by or if so do does did what how when where who why there here one two all just like get got go going make made know think want need see look come came take took give gave use used help sorry thank thanks please well now then than too very much many some any every never always again still only even also back down up out over after before because while into about around through should would could must may might'.split())
PT = set('o a os as um uma de do da dos das que e é em no na nos nas para por com não se mas como mais muito você eu ele ela eles elas seu sua ao aos à às foi ser está estão tem há isso isto aqui ali então também já só bem tudo nada quando onde quem porque ou sim'.split())
ACC = set('áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ')

def ph(s): return collections.Counter(re.findall(r'_{0,3}\s*[CXN]\s*\d+\s*_{0,3}', s, re.IGNORECASE))
stats = collections.Counter(); examples = collections.defaultdict(list)
for en, pt in cache.items():
    if not pt or not pt.strip():
        stats['empty'] += 1; continue
    if '[###]' in pt or '###' in pt:
        stats['delim'] += 1; examples['delim'].append((en, pt))
    if ph(en) != ph(pt):
        stats['ph_mismatch'] += 1; examples['ph'].append((en, pt))
    if '__N' in pt or '__C' in pt or '__X' in pt:
        stats['ph_left'] += 1; examples['left'].append((en, pt))
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]', pt):
        stats['cjk'] += 1; examples['cjk'].append((en, pt))
    words = set(re.findall(r"[A-Za-zÀ-ÿ']+", pt.lower()))
    if len(words & EN) >= 3 and len(words & PT) == 0 and not any(c in ACC for c in pt):
        stats['english'] += 1
        if len(examples['english']) < 20: examples['english'].append((en, pt))
    if len(pt) > max(20, len(en) * 2.2):
        stats['too_long'] += 1
        if len(examples['long']) < 10: examples['long'].append((en, pt))
print('total', len(cache), dict(stats))
for k in ['ph', 'left', 'delim', 'cjk', 'english', 'long']:
    print('---', k)
    for en, pt in examples[k][:6]:
        print('EN:', en[:120]); print('PT:', pt[:150]); print()
