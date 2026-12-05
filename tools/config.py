import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('BB2_ROOT', os.path.abspath(os.path.join(HERE, '..')))
WORK = os.environ.get('BB2_WORK', os.path.join(ROOT, 'work'))
OUT = os.environ.get('BB2_OUT', os.path.join(ROOT, 'out'))
HACK = os.environ.get('BB2_HACK', os.path.join(ROOT, 'Boundless Black 2 v1.0.9.nds'))
ORIGINAL = os.environ.get('BB2_ORIGINAL', os.path.join(ROOT, 'Pokemon Black 2 v1.0.0 Original.nds'))
PTBR = os.environ.get('BB2_PTBR', os.path.join(ROOT, 'b2-zambrakas.nds'))
FINAL = os.environ.get('BB2_FINAL', os.path.join(OUT, 'Boundless Black 2 v1.0.9 PT-BR.nds'))
XDELTA = os.environ.get('BB2_XDELTA', 'xdelta3')
