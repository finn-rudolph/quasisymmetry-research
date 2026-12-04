"""M141: classify census survivors (JSON from census.py): X31 membership, and the shape of the orbit
(kappa constant = helical axis, T constant, P identically zero, ...) from the Hurwitz jets to order N.
Usage: classify.py p file.json [file.json ...] [--N 20]
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import field  # noqa: E402
import x31  # noqa: E402

p = int(sys.argv[1])
files = [a for a in sys.argv[2:] if a.endswith('.json')]
N = 20
surv = []
for f in files:
    surv += json.load(open(f))['survivors']
print('%d survivors' % len(surv))
F = field.Field(p)
X31 = x31.enumerate_points(p)
keys = ('k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4')
cls = Counter()
rows = []
for s in range(0, len(surv), 500):
    ch = surv[s:s + 500]
    arr = {k: np.array([x[k] for x in ch], dtype=np.int64) for k in keys}
    C = {k: arr[k] for k in field.CONST}
    xi, K, PP, TT = F.run(arr['k0'], arr['P1'], arr['T0'], C, N)
    for i, x in enumerate(ch):
        tag = []
        tag.append('xi0..%d=0' % N if (xi[:, i] == 0).all() else 'xi-fails')
        tag.append('kappa-const' if (K[1:N + 1, i] == 0).all() else 'kappa-var')
        tag.append('T-const' if (TT[1:N + 1, i] == 0).all() else 'T-var')
        tag.append('P=0' if (PP[:N + 1, i] == 0).all() else 'P-var')
        key = tuple(x[k] for k in keys)
        tag.append('X31' if key in X31 else ('X31m' if x31.member(x, p) else 'notX31'))
        cls[tuple(tag)] += 1
        rows.append((tag, x))
for k, v in sorted(cls.items()):
    print(v, k)
for tag, x in rows[:12]:
    print(tag, x)
