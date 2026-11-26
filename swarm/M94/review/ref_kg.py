"""Referee of M94: theorem.md (3.1) as an identity: A(g) k(g) = O(g^2) for k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3,
with k0, k1, kappa_6 of ref_kappa6.py (reduced model, sympy over Q(y_lo, h, s)); prints the order in g of every
entry of kappa_6 A(g) k(g) (a polynomial in g) and the leading g^2 coefficients' row labels.  Exact.
usage: ref_kg.py
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref_sbchain import column, labels, names, ix, HI14
sym = {n: sp.Symbol(n) for n in names}
g, h = sym['pg'], sym['ph']


def poly(d):
    e = 0
    for m, c in d.items():
        t = sp.Rational(c.numerator, c.denominator)
        for i, k in enumerate(m):
            if k:
                t *= sym[names[i]] ** k
        e += t
    return sp.expand(e)


e33, e30, e32, e44, s = sym['e3_3'], sym['e3_0'], sym['e3_2'], sym['e4_4'], sym['ps']
L = 2 * e33 + h ** 2
kap = -120 * (3 * e30 - e32 + 2 * (h - s) * e33 + h ** 2 * (h - s))
c83 = (72 * e30 * h - 72 * e30 * s + 12 * e32 * h + 24 * e33 ** 2 + 48 * e33 * h ** 2 - 12 * e44 + 18 * h ** 4 - 5 * h ** 2) / 2
k0 = {'e7_1': 1, 'e8_3': -(6 * e33 + 3 * h ** 2)}
k1 = {'e6_2': 1, 'e7_2': -sp.Rational(5, 2) * L, 'e8_3': c83, 'e8_4': sp.Rational(5, 2) * L ** 2}
# kappa_6 k(g) = kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3  (cleared of the denominator kappa_6)
kk = {}
for n, c in k0.items():
    kk[n] = kk.get(n, 0) + kap * c
for n, c in k1.items():
    kk[n] = kk.get(n, 0) - 30 * g * c
kk['e8_3'] = kk.get('e8_3', 0) + 3 * h * g * kap
C = {n: column(n) for n in kk}
worst = 99
for r, lab in enumerate(labels):
    e = sp.expand(sum(kk[n] * poly(C[n].get(r, {})) for n in kk))
    if e == 0:
        continue
    order = min(sp.Poly(e, g).monoms())[0]
    worst = min(worst, order)
    print('row %s: lowest power of g = %d' % (lab, order))
print('kappa_6 A(g) k(g): lowest power of g over all rows = %d (claim: >= 2): %s' % (worst, worst >= 2))
