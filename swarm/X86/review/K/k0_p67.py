"""Referee: K0 != 0 at the two points where the first factor 3hr-h-r-1 meets the second 4hr+h+r (7r^2+4r+1 = 0).
Lane engine. Graph: pivots W30, H30 in (n, A), clock z (as first_points.py), kap free.
Rates: r = x (kept symbolic, reduced mod 7x^2+4x+1 at the end), h = (x+1)/(3x-1) + e*s (displacement off g = 0;
along g = 0 the order-z residuals vanish for every x, see k0_points.txt).
Order-z residual of row i = kap*e*s*a_i + O(e^2); order-z^2 residual q_i at e = 0.
With g ~ z the equations kap*a_i G + q_i = 0 need all 2x2 minors of [a | q] to vanish identically in c, d."""
import sys
sys.path.insert(0, "swarm/X86")
from itertools import combinations
from affine_graph import Scalars, tables, graph, sym
import sympy as sp

engine = sys.argv[1] if len(sys.argv) > 1 else "review"
keys = ("W30", "H30", "W31", "J", "B", "DW30", "DW31", "DH30", "H41", "H42")
e, s, x, kap, c, d = sp.symbols("e s x kap c d")
Q = sp.Poly(7*x**2 + 4*x + 1, x)
def red(v):
    num, den = sp.fraction(sp.together(v))
    assert sp.gcd(sp.Poly(den, x), Q).degree() == 0 if sp.Poly(den, x).degree() > 0 else True
    nr = sp.rem(sp.Poly(sp.expand(num), x), Q).as_expr()
    dr = sp.rem(sp.Poly(sp.expand(den), x), Q).as_expr()
    return sp.factor(nr), sp.factor(dr)
sc = Scalars({"r": "x", "h": "(x+1)/(3*x-1)+e*s", "rho": 0})
t = tables(engine, 2, sc, keys)
det, ser, out = graph(t, sc, 2, ("W30", "H30"), clock=1)
print("pivot det at e=0 mod Q:", red(sym(det).subs(e, 0)), flush=True)
rows = {}
for k in keys[2:]:
    w1 = sym(out[1][k]) if out[1][k].n else sp.S.Zero
    w2 = sym(out[2][k]) if out[2][k].n else sp.S.Zero
    assert sp.simplify(w1.subs(e, 0)) == 0, k
    a = sp.factor(sp.diff(w1, e).subs(e, 0) / s)
    assert not a.has(s)
    q = sp.factor(w2.subs(e, 0))
    an, ad = red(a)
    qn, qd = red(q)
    rows[k] = (sp.together(an/ad), sp.together(qn/qd))
    print(" ", k, "| a (g-slope, mod Q):", an, "/", ad, "| q (z^2, mod Q):", qn, "/", qd, flush=True)
nz = 0
for i, j in combinations(rows, 2):
    m = sp.together(rows[i][0]*rows[j][1] - rows[j][0]*rows[i][1])
    mn, md = red(m)
    if mn != 0:
        nz += 1
        if nz <= 6:
            print("  minor", (i, j), mn, "/", md, flush=True)
print("nonzero 2x2 minors of [a | q] mod Q:", nz, flush=True)
print("complete")
