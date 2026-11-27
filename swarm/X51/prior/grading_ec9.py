# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Find every grading (weights on the 36 variables) for which all EC9 core equations and all elimination equations
(var * pivot - numerator) are homogeneous: the kernel of the exponent-difference matrix."""
import pickle
from pathlib import Path
import sympy as sp
root = Path(__file__).resolve().parents[2]
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    d = pickle.load(fp)
names = d['names']
n = len(names)
rows = set()
def add(poly_exps):
    e = list(poly_exps)
    base = e[0]
    for m in e[1:]:
        rows.add(tuple(a - b for a, b in zip(m, base)))
for f in d['core']:
    add(f.keys())
for v, num, pv in d['elim']:
    (m, _), = pv.items()
    vm = list(m); vm[names.index(v)] += 1
    add([tuple(vm)] + list(num.keys()))
M = sp.Matrix(sorted(rows))
print('difference vectors', M.shape)
# reduce: rank via fraction-free on a subset
K = M.nullspace()
print('kernel dimension', len(K))
for k in K:
    k = k / sp.gcd(list(k)) if any(k) else k
    print({names[i]: k[i] for i in range(n) if k[i] != 0})
