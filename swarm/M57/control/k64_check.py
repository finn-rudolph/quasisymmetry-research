# Last updated 2026-11-19 15:06 by M57
"""K64 positive control for the bivariate pipeline: the stage-9 chart B of (ii-a) is non-empty on a curve E_q (M40,
X37); the stage-9 bivariate denominator D9(h0, g0) mod P (biv_cert.py --plane control/planeB9_Q.json --Donly) must
vanish on it.  On the line g0 = 6 the curve is the zero set of the eliminant E(h0) of the stage-9 line system
(elim_line.py on control/gen9_g6.json, Singular, same prime): the squarefree part of E must divide D9(h0, 6).
For comparison the stage-10 denominators D (bp_<order>/bp_P.npz) restricted to g0 = 6 must NOT vanish on E_q.
usage: k64_check.py BP9.npz ELIM.npz [BP10.npz ...]"""
import sys
import numpy as np
from flint import nmod_poly


def restrict(fn, gval):
    Z = np.load(fn)
    P = int(Z['P'])
    D = Z['D'].astype(np.int64)
    co = []
    gp = [pow(gval, k, P) for k in range(D.shape[1])]
    for a in range(D.shape[0]):
        co.append(sum(int(D[a, b]) * gp[b] for b in range(D.shape[1]) if D[a, b]) % P)
    return P, nmod_poly(co, P)


P9, D9 = restrict(sys.argv[1], 6)
Z = np.load(sys.argv[2])
P = int(Z['P'])
assert P == P9
E = nmod_poly([int(c) for c in Z['E']], P)
Esf = E.gcd(E.derivative())
Esf = E // Esf if Esf.degree() > 0 else E
print('P %d: eliminant E(h0) of the stage-9 chart B on g0 = 6: degree %d, squarefree part degree %d, E(0) = %s' % (
    P, E.degree(), Esf.degree(), int(E(0))))
G = D9.gcd(Esf)
print('stage 9: D9(h0, 6) degree %d; gcd with squarefree E: degree %d -> %s' % (
    D9.degree(), G.degree(), 'E_q DIVIDES D9 (control passed)' if G.degree() == Esf.degree() else 'E_q does NOT divide D9'))
for fn in sys.argv[3:]:
    _, D = restrict(fn, 6)
    G = D.gcd(Esf)
    print('stage 10 (%s): D(h0, 6) degree %d; gcd with squarefree E: degree %d' % (fn.split('/')[-2], D.degree(), G.degree()))
