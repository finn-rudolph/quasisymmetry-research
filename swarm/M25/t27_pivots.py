"""Pivot structure of the top harmonic components: coefficient of gamma_(n+4) in T^0_n and D^0_n (n = 1, 3, 5)."""
import sys
from tower import *
R, S, gens = generators(9)
G = {g['name']: g['f'] for g in gens}
V0 = S['V'].get(0, 0)
for n in (1, 3, 5):
    T, D = G['T^0_%d' % n], G['D^0_%d' % n]
    ig = R.idx['G%d_0' % (n + 4)]; ik = R.idx['K%d_0' % (n + 4)]
    aT = T.derivative(ig); aD = D.derivative(ig)
    print('n=%d: T^0_n: d/dgamma_%d = (%s) * V00: %s ; d/dgammabar: %s' % (n, n + 4, aT.factor()[0] / V0.factor()[0], (aT * V0.factor()[0] == V0 * aT.factor()[0]), T.derivative(ik).is_zero()))
    # D + c (L0+M0) T free of gamma_(n+4)?
    q, r = divmod(aD, aT)
    print('     D^0_n: d/dgamma = -(%s) * (d/dgamma of T): remainder zero %s; gammabar absent: %s' % (-q, r.is_zero(), D.derivative(ik).is_zero()))
    E = D - q * T
    print('     E_n := D^0_n - (%s) T^0_n: gamma_%d-free: %s, terms %d' % (q, n + 4, E.derivative(ig).is_zero(), len(E)))
