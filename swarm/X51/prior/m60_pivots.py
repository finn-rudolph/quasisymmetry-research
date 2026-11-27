# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""The pivots of M60's three-parameter stage-11 core (M88's core3_65521.pkl): which eliminated raw unknown carries a
power of g0 (u)."""
import pickle, sys
from pathlib import Path
root = Path(__file__).resolve().parents[2]
D = pickle.load(open(root / 'M88/scratch/gen3/core3_65521.pkl', 'rb'))
print('keys', list(D.keys()))
for k in D:
    if 'piv' in k.lower() or 'elim' in k.lower() or 'log' in k.lower():
        v = D[k]
        print(k, type(v), len(v) if hasattr(v, '__len__') else '')
        for item in (v if isinstance(v, list) else list(v.items()))[:40]:
            print('  ', str(item)[:200])
