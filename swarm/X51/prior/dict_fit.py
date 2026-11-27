# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Fit the coefficients of dict_probe's dictionary (M60 core in terms of the EC9 core) as polynomials in (h, g, s)
of degree <= 3 in each, by interpolation on a grid of points mod 65521, and reconstruct small rationals. Checks each
fit on extra random points. Prints the dictionary."""
import itertools, random, sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dict_probe import probe, P
from flint import nmod_mat
DG = 3
grid = list(itertools.product(range(1, DG + 2), repeat=3))  # (h, g, s) in {1..4}^3
data = {pt: probe(*pt, quiet=True) for pt in grid}
mons = list(itertools.product(range(DG + 1), repeat=3))
def ratrec(a):
    a %= P
    r0, r1, s0, s1 = P, a, 0, 1
    while r1 * r1 * 2 > P:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return Fraction(r1, s1) if s1 else None
A = nmod_mat(len(grid), len(mons), [pow(h, a, P) * pow(g, b, P) * pow(s, c, P) % P for (h, g, s) in grid for (a, b, c) in mons], P)
Ainv_ok = A.rank() == len(mons)
rnd = random.Random(51)
checks = [(rnd.randrange(1, P), rnd.randrange(1, P), rnd.randrange(1, P)) for _ in range(3)]
cdata = {pt: probe(*pt, quiet=True) for pt in checks}
for X in ('s1v', 'nr2', 'ni2', 'nr3', 'ni3'):
    keys = sorted(set(k for pt in grid for k in (data[pt][X] or {})))
    out = []
    for k in keys:
        b = nmod_mat(len(grid), 1, [data[pt][X].get(k, 0) for pt in grid], P)
        x = A.solve(b)
        poly = {mons[i]: int(x[i, 0]) for i in range(len(mons)) if int(x[i, 0])}
        ok = all((sum(c * pow(h, a, P) * pow(g, bb, P) * pow(s, cc, P) for (a, bb, cc), c in poly.items()) - cdata[pt][X].get(k, 0)) % P == 0 for pt in checks for (h, g, s) in [pt])
        txt = ' + '.join(f'({ratrec(c)})' + ''.join(f'*{v}^{e}' for v, e in zip('hgs', m) if e) for m, c in poly.items())
        out.append(f'  [{k}] = {txt}   (checked at 3 random points: {ok})')
    print(X, ':'); print('\n'.join(out))
