"""
Floating-point validation of Proposition 7.8 (result.md, Section 7f); not part of a proof.

The exact polynomials C3, w11, e03, e12 are evaluated directly (no expansion) on the first-order ansatz
    K = k0 + e K1(s),  Q = e Q1(s),  Q1 = -K1'/(2 k0),  g = e^2 (gamma + e conj(gamma) K1/k0),
    omF = aF/e^2, omG = aG/e^4, lFF = bFF/e^4, lFG = bFG/e^6, lGG = bGG/e^8  (other constants: hF = e^4, hFF = e^2, hFFF = 1)
for e = 1e-1, 1e-2, 1e-3, at a few points s, with K1 = A exp(i n s) + B exp(-i n s).
Expected orders:
  case II constants and (A, conj B) in the kernel of the C3 row:   C3 = O(e^2),  w11, e03, e12 = O(1) or smaller
  case II constants, generic (A, B):                                C3 ~ e,      w11, e03 ~ 1/e,   e12 = O(1)
  generic constants (background relation only), kernel of C3 row:   C3 = O(e^2), w11, e03, e12 ~ 1/e
Run: python3 code/thin_tube_num.py      (5 s)
"""
import cmath
import numpy as np
import level4
from level4 import cj

d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e12': d4['e12']}
k0, gam, aF, aG, n = 1.0, 0.3 + 0.8j, 0.7, -0.4, 2
Gam, gr = gam.imag, gam.real
d = gam - gam.conjugate()
C3A = -0.5 * k0 ** 3 * n * n + 1j * d * k0 * n * (aF * k0 + aG * gam.conjugate())
C3B = -0.5 * k0 ** 3 * n * n - 1j * d * k0 * n * (aF * k0 + aG * gam)


def consts(caseII):
    if caseII:
        bFG, bGG = -2 * aF * aG, -2 * aG * aG
    else:
        bFG, bGG = 0.37, -0.52
    al1, al2 = aF * aG + bFG, aG * aG + bGG
    al0 = -(2 * al1 * k0 * gr + al2 * abs(gam) ** 2) / k0 ** 2          # background relation
    return al0 - aF * aF, bFG, bGG


def residuals(e, A, Bb, caseII, s):
    bFF, bFG, bGG = consts(caseII)
    B = Bb.conjugate()
    K1 = A * cmath.exp(1j * n * s) + B * cmath.exp(-1j * n * s)
    dK1 = [(1j * n) ** j * A * cmath.exp(1j * n * s) + (-1j * n) ** j * B * cmath.exp(-1j * n * s) for j in range(8)]
    K = k0 + e * K1
    g = e * e * (gam + e * gam.conjugate() * K1 / k0)
    env = {'I': 1j, 'K0': K, 'Kb0': K.conjugate(), 'u0': 1 / K, 'ub0': 1 / K.conjugate(), 'g0': g, 'gb0': g.conjugate(),
           'hF': e ** 4, 'hFF': e ** 2, 'omF': aF / e ** 2, 'omG': aG / e ** 4, 'hFFF': 1.0,
           'lFF': bFF / e ** 4, 'lFG': bFG / e ** 6, 'lGG': bGG / e ** 8}
    for j in range(6):
        q = -e * dK1[j + 1] / (2 * k0)
        env[f'Q{j}'] = q; env[f'Qb{j}'] = q.conjugate()
    return {nm: abs(p.ev(env)) for nm, p in polys.items()}


rng = np.random.default_rng(3)
ker = (C3B, -C3A)                                    # (A, conj B) in the kernel of the C3 row
gen = (0.6 - 0.2j, 0.3 + 0.5j)
cases = [("case II, kernel of the C3 row", True, ker), ("case II, generic (A, B)", True, gen), ("generic constants, kernel of the C3 row", False, ker)]
ok = True
for title, cII, (A, Bb) in cases:
    print(title)
    tab = {}
    for e in (1e-1, 1e-2, 1e-3):
        acc = {nm: 0.0 for nm in polys}
        for s in (0.3, 1.1, 2.5):
            r = residuals(e, A, Bb, cII, s)
            for nm in polys:
                acc[nm] = max(acc[nm], r[nm])
        tab[e] = acc
        print("   e=%.0e:  " % e + "   ".join("|%s|=%.3e" % (nm, acc[nm]) for nm in polys))
    slopes = {nm: np.log10(tab[1e-2][nm] / tab[1e-3][nm]) for nm in polys}
    print("   observed orders in e:  " + "   ".join("%s: %.2f" % (nm, slopes[nm]) for nm in polys))
    if cII and (A, Bb) == ker:        # no negative powers of e survive
        ok = ok and slopes['C3'] > 1.8 and all(slopes[nm] > -0.3 for nm in ('w11', 'e03', 'e12'))
    elif cII:                         # only the e12 rows vanish
        ok = ok and abs(slopes['C3'] - 1) < 0.2 and abs(slopes['w11'] + 1) < 0.2 and abs(slopes['e03'] + 1) < 0.2 and slopes['e12'] > -0.3
    else:                             # the level-4 rows are independent of the C3 row
        ok = ok and slopes['C3'] > 1.8 and slopes['w11'] < -0.7 and slopes['e12'] < -0.7 and slopes['e03'] < -0.6
assert ok
print("CHECKS PASSED")
