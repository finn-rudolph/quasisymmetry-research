"""Referee's own check of critical_continuation.md 'Curves off the intersections' from own rows.

Coordinates on the g-family (critical_faces.md lines 55-58): F = L - 8 g n,
U=(c+g)/(8d)+F/(16d), V=(d-g)/(8c)+F/(16c), Z=(U-8UV+J n)/(8d), J=(c+g)(d-g)/(cd).
Expand p(U,V,Z) to second order in (L,n) by sympy differentiation of the composite; A = d/dL, B = (1/2) d^2/dn^2,
C = first t-layer at the base point.  Check the n-coefficient vanishes, the H30,W30 minor, and the 3x3 determinants.
"""
import time
import sympy as sp
from own_common import rows, c, d, x, U, V, Z, b, P

T0 = time.time()
g, L, n, J, K = sp.symbols('g L n J K')
names = ['H30', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
R = rows(names)
print('own rows built', round(time.time() - T0, 1), 's', flush=True)
Jf = (c + g) * (d - g) / (c * d)
F = L - 8 * g * n
Uf = (c + g) / (8 * d) + F / (16 * d)
Vf = (d - g) / (8 * c) + F / (16 * c)
Zf = (Uf - 8 * Uf * Vf + Jf * n) / (8 * d)
base = {U: (c + g) / (8 * d), V: (d - g) / (8 * c)}
base[Z] = sp.cancel((base[U] - 8 * base[U] * base[V]) / (8 * d))
coef = {}
for nm in names:
    p, q, h = R[nm]
    comp = p.subs({U: Uf, V: Vf, Z: Zf}, simultaneous=True)
    at0 = {L: 0, n: 0}
    assert sp.cancel(comp.subs(at0)) == 0, nm
    A = sp.cancel(sp.diff(comp, L).subs(at0))
    N1 = sp.cancel(sp.diff(comp, n).subs(at0))
    assert N1 == 0, (nm, 'n coefficient')
    B = sp.cancel(sp.diff(comp, n, 2).subs(at0) / 2)
    C = sp.cancel(q.subs(base, simultaneous=True))
    coef[nm] = (A, B, C)
    print(nm, 'base row vanishes, n-coefficient 0', flush=True)
A1, B1, C1 = coef['H30']; A2, B2, C2 = coef['W30']
minor = sp.factor(A1 * B2 - A2 * B1)
print('H30,W30 minor (A,B):', minor, flush=True)
lead = {}
for nm in names[2:]:
    Ak, Bk, Ck = coef[nm]
    det = sp.Matrix([[A1, B1, C1], [A2, B2, C2], [Ak, Bk, Ck]]).det(method='berkowitz')
    num, den = sp.fraction(sp.cancel(det))
    cst, fl = sp.factor_list(num)
    short = [(str(f) if len(str(f)) < 40 else f'<{len(sp.Add.make_args(sp.expand(f)))} terms>', e) for f, e in fl]
    print(nm, 'det numerator factors', short, 'denominator', sp.factor(den), flush=True)
    if nm in ('W31', 'H40'):
        big = [f for f, e in fl if sp.degree(f, c) >= 5]
        assert len(big) == 1
        f = sp.Poly(big[0], c)
        lc = sp.factor(f.LC())
        print('   remaining factor: c-degree', f.degree(), 'leading coefficient', lc,
              '| other c-degrees of coefficient polys in d:', sp.Poly(big[0], d).degree(), flush=True)
        lead[nm] = (big[0], lc)
# level-curve argument
lw, lh = lead['W31'][1], lead['H40'][1]
comb = sp.expand(lh - 19 * lw)
print('H40 leading - 19 * W31 leading =', sp.factor(comb), flush=True)
dinf = g / (1 - J)
for nm, (f, lc) in lead.items():
    dsub = g * (c + g) / ((1 - J) * c + g)
    val = sp.limit(sp.cancel(f.subs(d, dsub)) / c**5, c, sp.oo)
    print(nm, 'lim_{c->oo} f(c,d(c))/c^5 =', sp.factor(val), ' equals leading coeff at d_inf:',
          sp.simplify(val - lc.subs(d, dinf)) == 0, flush=True)
# g = 0: d = c/(1-Kc)
for nm, (f, lc) in lead.items():
    val = sp.limit(sp.cancel(f.subs({g: 0}).subs(d, c / (1 - K * c))) / c**5, c, sp.oo)
    print(nm, 'g=0: limit', sp.factor(val), flush=True)
print('time', round(time.time() - T0, 1), 's')
