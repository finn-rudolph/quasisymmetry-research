"""M141: non-Killing germs with a helical axis (kappa, T constant) in the stellarator-symmetric pressure system of
levels <= 4 (reduced system of brief/reduce_p.py; b11 = c21 = c03 = 0), exact over Q.

On kappa = k0, T = T0 constant: (K) gives P' = P^2 + C, C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2 (so P = sqrt(C) tan(sqrt(C)
(s - s0)), non-Killing iff C != 0); then P'' = 2 P (P^2 + C), P''' = (P^2 + C)(6 P^2 + 2 C). The orbit lies in the
level-4 set iff, as polynomials in x = P:
  T2expr = 0 (T'' = 0), C3hat = S P''' + Cb = 0 (S = x^2/T0 + T0), Xi-hat = 0.
This script writes the coefficient equations (in k0, T0, nu, b20, b02, I2, pp, c30, c12, j2, I4) and solves the ones
that are affine in (b20, b02, pp) and lam = (c30, c12, j2, I4), leaving equations in (k0, T0, nu, I2).
"""
import io
import contextlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'brief'))
argv = sys.argv
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import reduce_p as R  # noqa: E402
sys.argv = argv
import sympy as sp  # noqa: E402

x, k0, T0, nu, C = sp.symbols('x k0 T0 nu C')
CON = sp.symbols('b20 b02 I2 pp c30 c12 j2 I4')
cmap = dict(zip(['b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4'], CON))


def to_sympy(poly):
    out = 0
    for m, c in poly.to_dict().items():
        d = dict(zip(R.names, m))
        if d.get('b11', 0) or d.get('c21', 0) or d.get('c03', 0):
            continue
        t = sp.Rational(int(c.p), int(c.q))
        for nm, e in d.items():
            if not e:
                continue
            v = {'L': 1 / k0, 'nui': 1 / nu, 'Ti': 1 / T0, 'k0': k0, 'k1': 0, 'T0': T0, 'T1': 0, 'nu': nu,
                 'P0': x, 'P1': x**2 + C, 'P2': 2 * x * (x**2 + C)}.get(nm)
            if v is None:
                v = cmap[nm]
            t = t * v**e
        out += t
    return out


Cval = nu**2 - nu**2 / k0**4 + 2 * T0 * nu / k0**2
KPP = sp.simplify(to_sympy(R.KPP).subs(C, Cval))
print('KPP on the helix with C(k0, T0, nu):', KPP)
eqs = {}
P3 = (x**2 + C) * (6 * x**2 + 2 * C)
for nm, poly in (('T2', R.T2expr), ('C3', None), ('Xh', R.Xh)):
    if nm == 'C3':
        e = to_sympy(R.S) * P3 + to_sympy(R.Cb)
    else:
        e = to_sympy(poly)
    e = sp.together(sp.expand(e))
    num, den = sp.fraction(e)
    pol = sp.Poly(sp.expand(num), x)
    eqs[nm] = [sp.expand(c) for c in pol.all_coeffs()]
    print('%s: degree %d in x; %d coefficient equations' % (nm, pol.degree(), len(eqs[nm])), flush=True)
Path(HERE / 'runs').mkdir(exist_ok=True)
Path(HERE / 'runs' / 'helical_p_eqs.json').write_text(json.dumps({k: [str(c) for c in v] for k, v in eqs.items()}))
print('saved runs/helical_p_eqs.json (C kept as a symbol: C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2)')
