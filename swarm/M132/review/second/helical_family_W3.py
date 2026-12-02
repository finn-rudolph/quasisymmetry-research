#!/usr/bin/env python3
"""Second referee of M132 (exploration): the level-5 W-equation on the whole helical family, all data symbolic.

Family (the general level-2 solution on a helical axis, REVIEW verdict 1): curvature 1, torsion w, Frenet quadrupole
Q~ = (x + i (y - w))/2, x' = C - x^2. chi_3, chi_4, chi_5 from Laplace and the top harmonics of W - w(F, G) (they
involve only the Taylor coefficients of log w). Every constant is a free symbol (h_F = C + y^2 - 2 w y). For each level
n = 2..5 it prints the x-degree range of [W - w]_{n-2} (non-top part) and [H - h]_{n-1}, the x-degrees up to which
the constants new at that level enter, and the factored coefficients of the highest x-degrees.
On a non-Killing member x is not constant, so every x-coefficient must vanish.
Usage: helical_family_W3.py [--sym]   (--sym: omega_G = l_FG = 0)
"""
import sys
import time

import sympy as sp
from flint import fmpq

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frenet_engine import Engine, Ser, solve_level  # noqa: E402

T0 = time.time()
E = Engine(minpoly=None, ncap=6, extra=('w', 'y', 'C'))
V = E.V
x, y1, y2, w, y, C = V['x'], V['y1'], V['y2'], V['w'], V['y'], V['C']
E.der = {'x': C - x * x, 'y1': w * y2, 'y2': -w * y1,
         'a': V['da'], 'da': V['dda'], 'dda': V['ddda'], 'b': V['db'], 'db': V['ddb'], 'ddb': V['dddb']}
consts = {n: V[n] for n in ('h20', 'h30', 'h40', 'h31', 'h22', 'h13', 'h04', 'l10', 'l01', 'l20', 'l11', 'l02',
                            'l30', 'l21', 'l12', 'l03')}
consts['h10'] = C + y * y - 2 * w * y
sym = '--sym' in sys.argv
if sym:                                   # stellarator-symmetric class: omega_G = l_FG = 0
    consts['l01'] = E.Z
    consts['l11'] = E.Z
chi = Ser({2: fmpq(1, 2) * x * (y1**2 - y2**2) + (y - w) * y1 * y2}, 2, 2)
F, G, H, W = E.fields(chi)
w0 = E.get(W, 0)
print('W_0 =', w0)
names = E.names
ix, i1, i2 = names.index('x'), names.index('y1'), names.index('y2')
symbols = sp.symbols(names)


def by_monomial(q):
    coef = {}
    for exps, cf in q.terms():
        key = (exps[ix], exps[i1], exps[i2])
        e = list(exps)
        e[ix] = e[i1] = e[i2] = 0
        coef[key] = coef.get(key, E.Z) + E.ctx.from_dict({tuple(e): cf})
    return coef


def show(label, q, top=2, unknowns=()):
    coef = by_monomial(q)
    if not coef:
        print(f'{label}: identically zero')
        return
    xs = sorted({k[0] for k in coef}, reverse=True)
    ucols = [k[0] for k, v in coef.items() if any(not v.derivative(u).is_zero() for u in unknowns)]
    print(f'{label}: x-degrees {xs[-1]}..{xs[0]}; the unknowns {list(unknowns)} enter up to x-degree '
          f'{max(ucols) if ucols else None}')
    for key in sorted(coef, reverse=True):
        if key[0] < xs[0] - top + 1:
            continue
        q_ = coef[key]
        expr = sum(sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[s_**k for s_, k in zip(symbols, ex)])
                   for ex, c in q_.terms())
        print(f'   x^{key[0]} y1^{key[1]} y2^{key[2]}: {sp.factor(expr)}')


hS, wS = E.hw_series(F, G, consts, w0)
show('level 2, [H - h]_1', E.get(E.sub(H, hS), 1))
newc = {3: ('h20', 'l10', 'l01'), 4: ('h30', 'l20', 'l11', 'l02'), 5: ('h40', 'l30', 'l21', 'l12', 'l03')}
for n in (3, 4, 5):
    chi = solve_level(E, chi, n, consts, w0, lambda *a: None)
    F, G, H, W = E.fields(chi)
    hS, wS = E.hw_series(F, G, consts, w0)
    EW = E.get(E.sub(W, wS), n - 2)
    EH = E.get(E.sub(H, hS), n - 1)
    u = [c for c in newc[n] if c in consts and consts[c] == V[c]]
    show(f'level {n}, [W - w]_{n - 2} (non-top part)', EW, top=3 if n == 5 else 2, unknowns=u)
    show(f'level {n}, [H - h]_{n - 1}', EH, top=1, unknowns=u)
print(f'[{time.time() - T0:.1f} s]')
