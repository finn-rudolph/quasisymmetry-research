"""
How h_F, h_FF, h_FFF enter levels 3 and 4 when W on the axis is small (result.md, Section 7f, Theorem 9').  Exact.

The relation d_F(G/w) + d_G(h/w) = 0 determines h from w up to w*phi(F); in rescaled constants (eta = hF/e^4,
aFF = hFF/e^2, aFFF = hFFF, al0 = e^4 (lFF + omF^2)) the direction of phi'(1) is  v = (aFFF, aFF, eta) = (3 al0, 2 aF, 1).

 (1) With E1, E2, E3 as in code/thin_tube4.py (the level-4 equations with the first integral J eliminated, case II):
         dE1.v = -3i |K|^6 J,     dE2.v = -(1/2) K^3 J,     dE3.v = 0,        J = 2 aG I3 + al0
     (identities of polynomials).  So the constants along v enter only through J, which is O(e^2) on solutions.
 (2) The same for arbitrary constants (not case II) at the level of the leading coefficients, in the scaling
         hF = e^2 et,   hFF = 2 aF et + e^2 c2,   hFFF = 3 al0 et/e^2 + c3          (et = hF/e^2 of order 1):
         C3  = 2 |K|^4 [ D0(I3) - et (aF + aG Re(G/K)) ] + O(e^2)      (= 2|K|^4 dI3/ds along  G' = et K - 2 Gb Q),
         w11 and the octupole: leading coefficients as in small_w.py, free of et,
         e12 = e^-2 { (Qb d/Kb) X - et K [ (3/2)|K|^2 J + 2 d1 Kb G + d1 K Gb + (d2/2) G^2 Kb/K + d2 |G|^2 ] } + O(1),
     hence   2i K Kb^2 e12 - Qb K^2 w11 = e^-2 { 2i d^2 Qb K (d1 K + d2 G) - 3i et |K|^6 J
                                                 - 2i et |K|^4 [ 2 d1 Kb G + d1 K Gb + (d2/2) G^2 Kb/K + d2 |G|^2 ] } + O(1).
 (3) Q_nu(y) = 0 and Q_{2 nu}(y) = 0 have a common root y only if 20480 nu^4 - 288128 k0^2 nu^2 + 81920 k0^4 = 0
     (nu^2 = 13.78 k0^2 or 0.29 k0^2, irrational): never for nu a rational multiple of k0.
Run: python3 code/thin_tube7.py        (2 s)
"""
import sys
import time
from fractions import Fraction as Fr
import io
import contextlib

src = open(__file__.replace('thin_tube7.py', 'thin_tube4.py')).read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index("# ---------------- linearisation at the circle")])          # defines E (E1, E2, E3, ...), I3 is rebuilt below

dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]
rho1 = Q[1] * Qb[0] + Q[0] * Qb[1]
A3 = K * K * Qb[0] + Kb * Kb * Q[0]
I3 = c(4) * rho1 * u * ub - A3 * half * u * ub - aF * (G * u + Gb * ub) * half - aG * half * G * Gb * u * ub
J = c(2) * aG * I3 + al0
Lam = {nm: E[nm].coeff('aFFF', 1) * c(3) * al0 + E[nm].coeff('aFF', 1) * c(2) * aF + E[nm].coeff('eta', 1) for nm in ('E1', 'E2', 'E3')}
assert (Lam['E1'] + c(3) * I * (K * Kb) ** 3 * J).is_zero()
assert (Lam['E2'] + half * K ** 3 * J).is_zero()
assert Lam['E3'].is_zero()
print("(1) dE1.v = -3i |K|^6 J,  dE2.v = -(1/2) K^3 J,  dE3.v = 0   for v = (aFFF, aFF, eta) = (3 al0, 2 aF, 1): OK")

# (2) arbitrary constants, scaling with hF = e^2 et
dalg.INV_PAIRS[:] = [('e', 'ei'), ('K0', 'u0'), ('Kb0', 'ub0')]
bFF, bFG, bGG, et = V('bFF'), V('bFG'), V('bGG'), V('et')
a0 = aF * aF + bFF
sub2 = {'g0': e * e * G, 'gb0': e * e * Gb, 'hF': e ** 2 * et, 'hFF': c(2) * aF * et + e ** 2 * V('c2'), 'hFFF': c(3) * a0 * et * ei ** 2 + V('c3'),
        'omF': ei ** 2 * aF, 'omG': ei ** 4 * aG, 'lFF': ei ** 4 * bFF, 'lFG': ei ** 6 * bFG, 'lGG': ei ** 8 * bGG}
polys2 = {'C3': d4['C3'], 'w11': d4['w11'], 'e12': d4['e12'], 'O': d4['O']}
lead = {}
for nm, p_ in polys2.items():
    bo = by_order(p_.subs(sub2), 0)
    lead[nm] = bo[min(bo)]
    assert min(bo) == (0 if nm == 'C3' else -2), (nm, min(bo))
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]


def rule0(v):
    if v == 'K0':
        return c(-2) * Kb * Q[0]
    if v == 'Kb0':
        return c(-2) * K * Qb[0]
    if v == 'G':
        return c(-2) * Gb * Q[0]
    if v == 'Gb':
        return c(-2) * G * Qb[0]
    if v == 'u0':
        return c(2) * u * u * Kb * Q[0]
    if v == 'ub0':
        return c(2) * ub * ub * K * Qb[0]
    if v[:2] == 'Qb' and v[2:].isdigit():
        return V('Qb%d' % (int(v[2:]) + 1))
    if v[0] == 'Q' and v[1:].isdigit():
        return V('Q%d' % (int(v[1:]) + 1))
    return P()


dalg.set_derivation(rule0)
d = G * Kb - Gb * K
d1, d2 = bFG + c(2) * aF * aG, bGG + c(2) * aG * aG
Jg = c(2) * aG * I3 + a0
Xb = K * K * Jg + c(2) * d1 * G * K + d2 * G * G
assert (lead['C3'] - c(2) * (K * Kb) ** 2 * (I3.D() - et * (aF + aG * (G * u + Gb * ub) * half))).is_zero()
assert 'et' not in lead['w11'].vars() and 'et' not in lead['O'].vars()
Yb = K * (c(Fr(3, 2)) * K * Kb * Jg + c(2) * d1 * Kb * G + d1 * K * Gb + d2 * half * G * G * Kb * u + d2 * G * Gb)
assert (lead['e12'] - (Qb[0] * d * ub * Xb - et * Yb)).is_zero()
X1lead = c(2) * I * K * Kb * Kb * lead['e12'] - Qb[0] * K * K * lead['w11']
rhs = (c(2) * I * d * d * Qb[0] * K * (d1 * K + d2 * G) - c(3) * I * et * (K * Kb) ** 3 * Jg
       - c(2) * I * et * (K * Kb) ** 2 * (c(2) * d1 * Kb * G + d1 * K * Gb + d2 * half * G * G * Kb * u + d2 * G * Gb))
assert (X1lead - rhs).is_zero()
print("(2) leading coefficients with hF = e^2 et: C3 = 2|K|^4 [D0(I3) - et (aF + aG Re(G/K))]; w11, O free of et;")
print("    e12 and 2i K Kb^2 e12 - Qb K^2 w11 as stated: OK")

# (3) double resonance
k0, nu = V('k0'), V('nu')
b1, c1 = c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4, k0 ** 2 * nu ** 6
b2, c2_ = c(256) * k0 ** 2 * nu ** 2 - c(256) * nu ** 4, c(64) * k0 ** 2 * nu ** 6
res = (c(384) * (c2_ - c1)) ** 2 - c(384) * (b2 - b1) * (b1 * c2_ - b2 * c1)
fac = c(20480) * nu ** 4 - c(288128) * k0 ** 2 * nu ** 2 + c(81920) * k0 ** 4
# res = const * k0^2 nu^10 * fac
const = None
for mono, cf in res.d.items():
    dd = dict(mono)
    if dd.get('nu', 0) == 14:
        const = Fr(cf) / 20480
assert const is not None and (res - c(const) * k0 ** 2 * nu ** 10 * fac).is_zero()
for n in range(1, 60):
    assert 20480 * n ** 4 - 288128 * n ** 2 + 81920 != 0
assert 20480 * 9 ** 2 - 288128 * 9 + 81920 < 0 < 20480 * 16 ** 2 - 288128 * 16 + 81920       # the larger root nu^2/k0^2 is in (9, 16)
print("(3) resultant of Q_nu and Q_{2nu} in y = %s * k0^2 nu^10 * (20480 nu^4 - 288128 k0^2 nu^2 + 81920 k0^4);" % const)
from math import isqrt
disc = 288128 ** 2 - 4 * 20480 * 81920
assert isqrt(disc) ** 2 != disc          # the roots nu^2/k0^2 are irrational
print("    no zero with nu/k0 an integer, nor with nu/k0 rational (roots nu^2/k0^2 = 13.78.., 0.29.., irrational): OK")
print("ALL CHECKS PASSED   [%.0fs]" % (time.time() - t0))
