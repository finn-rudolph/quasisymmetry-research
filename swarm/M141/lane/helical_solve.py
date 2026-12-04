"""M141: solve the helical-axis equations of helical_p.py (runs/helical_p_eqs.json) exactly over Q.
T2 coefficients -> (b20, b02) (affine); C3 and Xh coefficients are then affine in lam = (c30, c12, j2, I4) -> solve
4 of them, the rest are residual equations in (k0, T0, nu, I2, pp). Reports their number, rank, factorization.
"""
import json
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
x, k0, T0, nu, C = sp.symbols('x k0 T0 nu C')
b20, b02, I2, pp, c30, c12, j2, I4 = sp.symbols('b20 b02 I2 pp c30 c12 j2 I4')
loc = {s.name: s for s in (x, k0, T0, nu, C, b20, b02, I2, pp, c30, c12, j2, I4)}
E = {k: [sp.sympify(c, locals=loc) for c in v] for k, v in json.loads((HERE / 'runs' / 'helical_p_eqs.json').read_text()).items()}
Cval = nu**2 - nu**2 / k0**4 + 2 * T0 * nu / k0**2


def clean(lst):
    out = []
    for e in lst:
        e = sp.factor(sp.together(e.subs(C, Cval)))
        if e != 0:
            out.append(e)
    return out


T2 = clean(E['T2'])
C3 = clean(E['C3'])
XH = clean(E['Xh'])
print('nonzero coefficient equations: T2 %d, C3 %d, Xh %d' % (len(T2), len(C3), len(XH)))
for e in T2:
    print('  T2 eq:', e)
sol_b = sp.solve(T2, [b20, b02], dict=True)
print('T2 -> b20, b02:', sol_b)
sb = sol_b[0]
lam = [c30, c12, j2, I4]
rows = [sp.together(e.subs(sb)) for e in C3 + XH]
rows = [sp.numer(sp.together(r)) for r in rows]
A = sp.Matrix([[sp.expand(sp.diff(r, l)) for l in lam] for r in rows])
for r in rows:
    for l1 in lam:
        for l2 in lam:
            assert sp.expand(sp.diff(r, l1, l2)) == 0, 'not affine in lam'
b = sp.Matrix([sp.expand(r.subs({l: 0 for l in lam})) for r in rows])
print('lam-system: %d equations, 4 unknowns' % len(rows))
# pick 4 independent rows by rank at a random rational point
import random
random.seed(3)
pt = {k0: sp.Rational(3, 2), T0: sp.Rational(5, 7), nu: sp.Rational(2, 3), I2: sp.Rational(1, 5), pp: sp.Rational(3, 11)}
An = A.subs(pt)
print('rank of the lam-matrix at a random point:', An.rank())
M = A.row_join(b)
Mn = M.subs(pt)
print('rank of the augmented matrix at a random point:', Mn.rank())
# residual equations: all 5x5 minors of the augmented matrix vanish on the solution set (rank <= 4)
idx = None
for comb in __import__('itertools').combinations(range(len(rows)), 4):
    if An.extract(list(comb), [0, 1, 2, 3]).rank() == 4:
        idx = comb
        break
print('independent lam-rows:', idx)
A4 = A.extract(list(idx), [0, 1, 2, 3])
b4 = b.extract(list(idx), [0])
lamsol = A4.LUsolve(-b4)
res = []
for i in range(len(rows)):
    if i in idx:
        continue
    r = sp.factor(sp.together((A.row(i) * lamsol)[0] + b[i]))
    res.append(r)
    print('residual %d: numerator factors:' % i, sp.factor_list(sp.numer(r))[1][:6] if r != 0 else 0, flush=True)
Path(HERE / 'runs' / 'helical_p_residuals.json').write_text(json.dumps({'b': {str(k): str(v) for k, v in sb.items()},
                                                                       'lam_rows': list(idx),
                                                                       'residuals': [str(sp.numer(r)) for r in res]}))
print('residual 6 (full):', res[-1])
print('det of the chosen lam-minor:', sp.factor(A4.det()))
for i in range(len(rows)):
    if i in idx:
        continue
    M5 = M.extract(list(idx) + [i], [0, 1, 2, 3, 4])
    d5 = sp.factor(M5.det(method='berkowitz'))
    print('5x5 augmented minor with row %d: factors' % i, [f for f, e in sp.factor_list(d5)[1]][:8], flush=True)
