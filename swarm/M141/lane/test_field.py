"""M141: check field.Field (vectorized Hurwitz mod p) against brief/controls_p.py (Taylor series, other code)."""
import sys, io, contextlib, random
from math import factorial
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'brief'))
import field
p = 10007
F = field.Field(p)
print('trie nodes', len(F.nodes), 'max depth', F.maxdepth, {k: len(v[0]) for k, v in F.pol.items()})
argv = sys.argv; sys.argv = ['x', '10', '1']
with contextlib.redirect_stdout(io.StringIO()):
    import controls_p as CP
sys.argv = argv
CP.PR = p
rng = random.Random(5)
pts = []
for it in range(6):
    cv = {c: rng.randrange(p) for c in CP.SYMC}
    cv['b11'] = cv['c21'] = cv['c03'] = 0
    cv['nu'] = rng.randrange(1, p)
    y0 = {'k0': rng.randrange(1, p), 'k1': 0, 'P0': 0, 'P1': rng.randrange(p), 'P2': 0, 'T0': rng.randrange(1, p), 'T1': 0}
    pts.append((y0, cv))
N = 9
C = {c: np.array([cv[c] for _, cv in pts], dtype=np.int64) for c in field.CONST}
xi, K, PP, TT = F.run(np.array([y['k0'] for y, _ in pts]), np.array([y['P1'] for y, _ in pts]),
                      np.array([y['T0'] for y, _ in pts]), C, N)
ok = True
for j, (y0, cv) in enumerate(pts):
    xs, ys = CP.orbit_xi(y0, cv, N + 1)
    tay = [int(xi[n, j]) * pow(factorial(n), -1, p) % p for n in range(N + 1)]
    good = tay == [int(x) for x in xs]
    ok &= good
    print(j, good, tay[:4], [int(x) for x in xs][:4])
print('ALL AGREE' if ok else 'MISMATCH')
