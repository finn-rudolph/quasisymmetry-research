# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Stage labels and sizes of M60's three-parameter stage-11 core (core3_65521.pkl)."""
import pickle
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parents[2]
D = pickle.load(open(root / 'M88/scratch/gen3/core3_65521.pkl', 'rb'))
print('names', D['names'], 'params', D['params'], 'guards', D.get('guard_str'))
print('meta', str(D['meta'])[:600])
st = D['stages']
print('stages type', type(st), len(st), str(st)[:300])
polys = D['polys']
print('poly type', type(polys[0]), str(polys[0])[:200])
