"""Sub-family of the translation-invariant counterexamples with |nbar| constant and F(s) ARBITRARY (M14).

h, g = sqrt(h^2-1) constant; G = R cos(k1 t + phi) + k0/k1, b = G'/k1 = -R sin(k1 t + phi); a = F(s) g + G;
theta = k1 t + h int_0^s (k1 g F + k0) ds' ;  X_t = T/h, X_s = a T + b N;  n = (X_t, g/h), u = (X_s, -F(s)).
Checks the Cartesian equations exactly mod p (as zfam.py) for a NON-Riccati F (here F = 1/2 + s + s^3/3 - s^4).
usage: zfam2.py N
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from tj import S3, P, inv_mod, Jet, Rows, residual, invariants0
from families import q, sin_cos_series
from zjet import integ, reversion

N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
h, g = Fr(5, 4), Fr(3, 4)
k0, k1, R = Fr(1, 3), Fr(2), Fr(3, 2)
sp, cp = Fr(3, 5), Fr(4, 5)          # sin(phi), cos(phi)
s = S3.var(0, N)
t = S3.var(1, N)
sn1, cs1 = sin_cos_series(t * q(k1), N)
sinA = sn1 * q(cp) + cs1 * q(sp)       # sin(k1 t + phi)
cosA = cs1 * q(cp) - sn1 * q(sp)
G = cosA * q(R) + q(k0 / k1)
b = sinA * q(-R)
F = S3.const(q(Fr(1, 2)), N) + s + s * s * s * q(Fr(1, 3)) - s * s * s * s
a = F * q(g) + G
th = t * q(k1) + integ(F * q(k1 * g) + q(k0), 0) * q(h)
sn, cs = sin_cos_series(th, N)
hi = q(1 / h)
Xt = [cs * hi, sn * hi]
Xs = [a * cs - b * sn, a * sn + b * cs]
X = []
for i in range(2):
    Xs0 = S3(Xs[i].a.copy(), N)
    Xs0.a[:, 1:, :] = 0
    X.append(integ(Xs0, 0) + integ(Xt[i], 1))
i_ = np.arange(N + 1)
dm = (i_[:, None, None] + i_[None, :, None] + i_[None, None, :]) <= N - 3
print('X_s consistent:', all(not np.any((X[i].d(0) - Xs[i]).a[dm]) for i in range(2)))
u = [Xs[0], Xs[1], (-1) * F]
n = [Xt[0], Xt[1], S3.const(q(g / h), N)]
Y = reversion(X, N)
zero = S3.const(0, N)
J = Jet(N)
J.u = [c.comp([Y[0], Y[1], zero]) for c in u]
J.n = [c.comp([Y[0], Y[1], zero]) for c in n]
L = N - 3
res = residual(J, Rows(range(0, L + 1)))
print('Cartesian residual nonzero entries up to level', L, ':', int(np.count_nonzero(res)))
tw, k2, dv, kap = invariants0(J)
S0 = J.S0()
print('twist', tw, 'kappa.kappa', k2, 'div n', dv, ' S0 nonzero', bool(np.any(S0)))
