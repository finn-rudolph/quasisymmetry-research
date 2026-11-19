# Last updated 2026-11-19 18:05 by M59
"""K64 positive control for the bivariate pipeline (after M57's control/k64_check.py).  At stage 9 the (AX0_2)(i)
system is non-empty on an exceptional curve E9 of the (h, s)-plane; on the line h = 3 + 2t, s = -7 + 5t its points are
the roots of the eliminant E(t) of the stage-9 line system (elim_line.py, Singular, same prime).  The stage-9 bivariate
denominator D9(h, s) mod P (biv59.py --plane work/m2iq9_L9.json --Donly) must vanish there: the squarefree part of E
divides D9(3 + 2t, -7 + 5t).  The stage-10 denominators D (bp_<order>/bp_P.npz) restricted to the line must be prime
to E.  usage: k64_59.py BP9.npz ELIM.npz [BP10.npz ...]"""
import sys
import numpy as np
from flint import nmod_poly


def restrict(fn):
    Z = np.load(fn)
    P = int(Z['P'])
    D = Z['D'].astype(np.int64)
    h = nmod_poly([3, 2], P)
    s = nmod_poly([P - 7, 5], P)
    out = nmod_poly([0], P)
    for b in range(D.shape[1] - 1, -1, -1):          # Horner in s
        col = nmod_poly([int(x) for x in D[:, b]], P)
        out = out * s + col.compose(h)
    return P, out


P9, D9 = restrict(sys.argv[1])
Z = np.load(sys.argv[2])
P = int(Z['P'])
assert P == P9
E = nmod_poly([int(c) for c in Z['E']], P)
g = E.gcd(E.derivative())
Esf = E // g if g.degree() > 0 else E
print('P %d: eliminant E(t) of the stage-9 line system on (3, -7) + t(2, 5): degree %d, squarefree part degree %d' % (
    P, E.degree(), Esf.degree()))
G = D9.gcd(Esf)
print('stage 9: D9 on the line: degree %d; gcd with squarefree E: degree %d -> %s' % (
    D9.degree(), G.degree(), 'E DIVIDES D9 (control passed)' if G.degree() == Esf.degree() else 'E does NOT divide D9'))
ok = G.degree() == Esf.degree() and Esf.degree() > 0
for fn in sys.argv[3:]:
    _, D = restrict(fn)
    G = D.gcd(Esf)
    print('stage 10 (%s): D on the line: degree %d; gcd with squarefree E: degree %d' % (fn.split('/')[-2], D.degree(), G.degree()))
    ok = ok and G.degree() == 0
print('RESULT (K64): %s' % ('PASSED' if ok else 'FAILED'))
