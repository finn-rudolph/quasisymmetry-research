"""fork C, own check (no lane code): the delta = 1, p > 2 base model of outer_faces.md on the referee rows (eng.py).

Frozen speed e, D_e = e D, x = A/e, D^k c = e^-k g_k, D^k d = e^-k h_k, t = T.  The face l = L/s -> 0 keeps, in each
row, exactly the monomials of maximal (x-degree + jet order).  Model: g_0 = c, g_k = 0 (k >= 1); h_0 = d, h_1 = V,
h_2 = A V, h_k = 0 (k >= 3); T = (omF - 4) A / (12 c V)  (i.e. F = (4-omF) A^2/T = -12 c A V).
Consistency of the model with D_e T = -2 T A, D_e A = -A^2 (the e -> 0 limits) is checked symbolically too.
Also prints, for comparison, the model with T free (which rows force the T relation).
"""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eng

A, c, d, V, T, eps = sp.symbols('A c d V T eps')
rows = eng.rows()
names = eng.NAMES
# model consistency
DT = lambda f: sp.diff(f, A) * (-A**2) + sp.diff(f, V) * (A * V)
Tm = (sp.Symbol('omF') - 4) * A / (12 * c * V)
assert sp.simplify(DT(Tm) - (-2 * Tm * A)) == 0
assert sp.simplify(DT(A * V) - 0) == 0
print('model consistent: D_e T = -2TA, D_e (A V) = 0 (so h_3 = 0)', flush=True)
jets_c = {0: c}
jets_d = {0: d, 1: V, 2: A * V}
syms = {n: sp.Symbol(n) for n in names}
for name in ['C3', 'W11', 'W30', 'W31', 'H30', 'H31', 'H32', 'H33', 'H40', 'H41', 'H42', 'H43', 'H44']:
    p, top = rows[name]
    best = None
    terms = []
    for e, co in p.terms():
        dd = dict(zip(names, e))
        j = sum(int(n[1:]) * dd[n] for n in names if n[0] in 'cd' and n[1:].isdigit())
        a = dd['x']
        terms.append((a + j, dd, co))
        best = a + j if best is None else max(best, a + j)
    tot_free = 0
    tot = 0
    for aj, dd, co in terms:
        if aj != best:
            continue
        val = sp.Rational(int(co.p), int(co.q)) * A**dd['x']
        for n in names:
            k = dd[n]
            if not k or n == 'x':
                continue
            if n == 't':
                val *= T**k
            elif n[0] == 'c' and n[1:].isdigit():
                val *= jets_c.get(int(n[1:]), 0)**k
            elif n[0] == 'd' and n[1:].isdigit():
                val *= jets_d.get(int(n[1:]), 0)**k
            else:
                val *= syms[n]**k
        tot_free += val
    tot = sp.factor(sp.together(tot_free.subs(T, Tm)))
    print(name, 'top (x-degree + jet order)', best, '| on the model:', tot, '| with T free:', sp.factor(tot_free), flush=True)
print('complete', flush=True)
