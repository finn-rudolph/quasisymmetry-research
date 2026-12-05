"""M141 referee: re-solve the helical family from EngineHel's own level-<=4 equations (not from the brief's reduced
system, which the lane's helical_solve.py used). EngineHel's conditions are the direct Boozer-E2 obstruction
(hel_direct.py). Expect: b20, b02 from Q2; lam = (c30, c12, j2, I4) from 4 of the C3/Q3 rows; every residual lies in
the ideal (R0, R3) of the lane, and R0, R3 themselves occur.  Exact over Q (sympy + flint).
"""
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'lane'))
from engine_hel import EngineHel  # noqa: E402

E = EngineHel()
E.setB()
E.first_order()
assert E.terminal(2).is_zero()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
ix = E.idx['x']
k0, nu, T0, x = sp.symbols('k0 nu T0 x')
cs = {n: sp.Symbol(n) for n in E.cnames}
sub = {'L': 1 / k0, 'nui': 1 / nu, 'k0': k0, 'nu': nu, 'T0': T0, 'x': x}


def tosym(p):
    out = 0
    for m, c in p.to_dict().items():
        t = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                nm = E.names[i]
                t *= (sub[nm] if nm in sub else cs[nm]) ** e
        out += t
    return out


def xco(p):
    e = sp.Poly(sp.expand(tosym(p)), x)
    return [sp.together(c) for c in e.all_coeffs() if c != 0]


eqQ2 = xco(Q2)
eqC3 = xco(c3[2])
eqQ3 = xco(Q3)
print('EngineHel x-coefficient equations: Q2 %d, C3 %d, Q3 %d' % (len(eqQ2), len(eqC3), len(eqQ3)))
b20, b02, I2, pp = cs['b20'], cs['b02'], cs['I2'], cs['pp']
lam = [cs['c30'], cs['c12'], cs['j2'], cs['I4']]
sb = sp.solve([sp.numer(e) for e in eqQ2], [b20, b02], dict=True)
assert len(sb) == 1
sb = sb[0]
rows = [sp.numer(sp.together(e.subs(sb))) for e in eqC3 + eqQ3]
A = sp.Matrix([[sp.expand(sp.diff(r, l)) for l in lam] for r in rows])
bvec = sp.Matrix([sp.expand(r.subs({l: 0 for l in lam})) for r in rows])
for r in rows:
    assert all(sp.expand(sp.diff(r, l1, l2)) == 0 for l1 in lam for l2 in lam), 'not affine in lam'
pt = {k0: sp.Rational(3, 2), T0: sp.Rational(5, 7), nu: sp.Rational(2, 3), I2: sp.Rational(1, 5), pp: sp.Rational(3, 11)}
import itertools  # noqa: E402
idx = next(c for c in itertools.combinations(range(len(rows)), 4) if A.extract(list(c), [0, 1, 2, 3]).subs(pt).rank() == 4)
A4 = A.extract(list(idx), [0, 1, 2, 3])
print('lam rows', idx, '; det of the 4 x 4 minor:', sp.factor(A4.det()))
R0 = 13 * I2 * k0**2 - 14 * T0 * k0**2 - 37 * nu
R3 = (-36 * I2**2 * k0**4 - 30 * I2 * T0 * k0**4 + 171 * I2 * k0**2 * nu + 78 * T0**2 * k0**4 + 52 * T0 * k0**2 * nu
      + 7 * k0**6 - 25 * k0**4 * nu**2 - 227 * nu**2)
I2sol = sp.solve(R0, I2)[0]
for extra in range(len(rows)):
    if extra in idx:
        continue
    M5 = A.extract(list(idx) + [extra], [0, 1, 2, 3]).row_join(bvec.extract(list(idx) + [extra], [0]))
    D = sp.factor(M5.det())
    fl = sp.factor_list(D)[1]
    hasR0 = any(sp.expand(f - R0) == 0 or sp.expand(f + R0) == 0 for f, _ in fl)
    hasR3 = any(sp.expand(f - R3) == 0 or sp.expand(f + R3) == 0 for f, _ in fl)
    # membership in (R0, R3): substitute I2 from R0, then the remainder by R3 (as a polynomial in T0)
    Ds = sp.numer(sp.together(D.subs(I2, I2sol)))
    r3s = sp.numer(sp.together(R3.subs(I2, I2sol)))
    rem = sp.rem(sp.Poly(Ds, T0), sp.Poly(r3s, T0))
    print('row %d: bordered minor factors %s; contains R0: %s, R3: %s; in (R0, R3): %s'
          % (extra, [str(f)[:60] for f, _ in fl], hasR0, hasR3, rem.is_zero))
    if not (hasR0 or hasR3):
        quo = sp.div(sp.Poly(Ds, T0), sp.Poly(r3s, T0))[0]
        print('   on R0 = 0: minor = (%s) * R3' % sp.factor(quo.as_expr()))
