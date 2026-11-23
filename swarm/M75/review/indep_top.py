# Last updated 2026-11-23 04:03 by the referee of M75 (Claude Opus 5.5)
"""Referee check of M75's top-background statement (theorem.md Sec. 3) on the referee's own construction of N
(indep_N.py, sympy; not m75lib): at stage <= L (L = 9, 10, 11) the top background A_(L-4) occurs in which distinct
scaled rows, and is each occurrence c * A_top * ell(U) with ell(U) = (r + 4) U1 - 2 (r - z + 48) U2 (no U3)?
usage: indep_top.py L"""
import sys
sys.path.insert(0, 'swarm/M75/review')
import sympy as sp
import indep_N as I

L = int(sys.argv[1])
top = L - 4
N = I.split(I.scaled_rows(L))
r, z = I.r, I.z
ell = {1: r + 4, 2: -2 * (r - z + 48), 3: sp.Integer(0)}
hits = []
for i, ent in enumerate(N):
    tk = {k: v for k, v in ent.items() if k[0][top - 3] > 0}
    if not tk:
        continue
    assert all(sum(k[0]) == 1 for k in tk), 'A_top in a product monomial'
    coef = {m: tk.get(((0,) * (top - 3) + (1,) + (0,) * (8 - top), m), 0) for m in (1, 2, 3)}
    c = sp.cancel(coef[1] / ell[1])
    ok = all(sp.expand(coef[m] - c * ell[m]) == 0 for m in (1, 2, 3))
    hits.append((i, ok, sp.factor(c)))
print('L=%d: %d distinct rows; A%d occurs in %d of them; each = c * A%d * ell(U) with ell = (r+4) U1 - 2 (r-z+48) U2: %s; '
      'c (up to the row normalisation) = %s' % (L, len(N), top, len(hits), top, all(h[1] for h in hits), [str(h[2]) for h in hits]))
