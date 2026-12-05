import json, re, os, subprocess, collections, sys
from config import WORK as BASE
from config import OUT
from config import XDELTA
from config import HACK
import build_variant
import game_text as gt

plan = [json.loads(l) for l in open(f'{BASE}/plan.jsonl', encoding='utf-8')]
final = [json.loads(l) for l in open(f'{BASE}/final_entries.jsonl', encoding='utf-8')]

# nomes em inglês: golpes, itens/Poké Bolas e habilidades.
# descrições (sys 63, 375, 402, 442 etc.) ficam em português.
REVERT = {('sys', 403), ('sys', 64), ('sys', 481), ('sys', 482), ('sys', 374)}
rows = []
for p, f in zip(plan, final):
    raw = p['raw'] if (p['narc'], p['file']) in REVERT else f['raw']
    rows.append(dict(narc=p['narc'], file=p['file'], entry=p['entry'], raw=raw, how=f['how']))
path = f'{BASE}/final_entries_names_en.jsonl'
with open(path, 'w', encoding='utf-8') as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + '\n')
rom = f'{OUT}\\Boundless Black 2 v1.0.9 PT-BR.nds'
patch = f'{OUT}\\Boundless Black 2 v1.0.9 PT-BR.xdelta'
build_variant.build(path, rom)
subprocess.run([XDELTA, '-e', '-S', 'none', '-f', '-s', HACK, rom, patch], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print('built', os.path.getsize(rom), os.path.getsize(patch))

EN = set('the you your is are was were to of and an it that this with for in on at be have has will can i me my we our they them their but not no yes from as by or if so do does did what how when where who why there here one two all just like get got go going make made know think want need see look come came take took give gave use used help sorry thank thanks please well now then than too very much many some any every never always again still only even also back down up out over after before because while into about around through should would could must may might'.split())
PT = set('o a os as um uma de do da dos das que e é em no na nos nas para por com não se mas como mais muito você eu ele ela eles elas seu sua ao aos à às foi ser está estão tem há isso isto aqui ali então também já só bem tudo nada quando onde quem porque ou sim'.split())
ACC = set('áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ')
EXPECTED = {('sys',403), ('sys',64), ('sys',481), ('sys',482), ('sys',374),
            ('sys',90), ('sys',382), ('sys',486)}
OTHER_LANG = {('sys', f) for f in [445,446,447,448,449,452,453,458,459,460,461,462,463,467,469,490,491,492,493,494]}
sentences = []
identical = collections.Counter()
for p, f in zip(plan, rows):
    text = gt.raw_to_text(f['raw'])
    if text.strip() and text.strip() == p['en'].strip():
        identical[(p['narc'], p['file'])] += 1
    if (p['narc'], p['file']) in EXPECTED or (p['narc'], p['file']) in OTHER_LANG:
        continue
    clean = re.sub(r'\[[^\]]*\]', '', text)
    if clean.strip():
        ws = set(re.findall(r"[A-Za-zÀ-ÿ']+", clean.lower()))
        if sum(1 for w in ws if w in EN) >= 3 and sum(1 for w in ws if w in PT) == 0 and not any(c in ACC for c in clean):
            sentences.append((p['narc'], p['file'], p['entry'], clean[:140]))
lines = ['Relatório do que ainda está em inglês (nomes de golpes, itens e habilidades em inglês).', '',
         'Esperado / por escolha:',
         '  - sys 403: nomes de golpes (mantidos em inglês a pedido)',
         '  - sys 64 / 481 / 482: nomes de itens e Poké Bolas (mantidos em inglês a pedido)',
         '  - sys 374: nomes de habilidades (mantidos em inglês a pedido)',
         '  - sys 90 / 382 / 486: nomes de Pokémon e treinadores (nomes próprios)',
         '  - bancos de outros idiomas (japonês, coreano, francês, alemão etc.)', '',
         'Descrições: todas em português (Pokédex, itens, TM/HM, golpes e habilidades).', '',
         'Bancos ainda iguais ao inglês (>= 20 entradas):']
for (narc, fi), n in identical.most_common():
    if n >= 20:
        lines.append(f'  {narc} {fi}: {n} entradas')
lines.append('')
lines.append(f'Frases ainda em inglês fora do esperado: {len(sentences)}')
for s in sentences[:50]:
    lines.append(f'  {s[0]} {s[1]}/{s[2]}: {s[3]}')
open(f'{OUT}\\RELATORIO-INGLES.txt', 'w', encoding='utf-8').write('\n'.join(lines))
print('remaining sentences', len(sentences))
