"""Referee: K0 != 0 at the origin r = h = 0 of the second factor (lane engine).
As origin_chart.py: H30 solves n (unit pivot); the W-projected H41, H42 start in (z, A)^2 at every nearby rate.
Here kap = K0/(4-o) is kept free: it enters the projected quadratics only through n's first-order term.
z^2 coefficient of projected H42 unchanged => z = O(A); then two equations for Z = res(z/A)."""
import sys
sys.path.insert(0, "swarm/X86")
from affine_graph import Scalars, tables, sym
from covectors import covectors
import sympy as sp

engine = sys.argv[1] if len(sys.argv) > 1 else "review"
s = Scalars({"r": 0, "h": 0, "rho": 0})
keys = ("H30", "W30", "W31", "H41", "H42")
t = tables(engine, 2, s, keys)
cov = covectors(engine)
zero = {sp.Symbol("r"): 0, sp.Symbol("h"): 0}
for k in ("H41", "H42"):
    a, b = (s.from_expr(p.subs(zero)) for p in cov[k])
    t[k] = {i: t[k].get(i, s.Z) - a*t["W30"].get(i, s.Z) - b*t["W31"].get(i, s.Z)
            for i in set(t[k]) | set(t["W30"]) | set(t["W31"])}
    assert all(not v.n for i, v in t[k].items() if sum(i) < 2)
at = lambda k, p: t[k].get(p, s.Z)
hn, hz, ha = at("H30", (1, 0, 0)), at("H30", (0, 1, 0)), at("H30", (0, 0, 1))
print("H30 pivot", sym(hn), "| z-coeff", sym(hz), "| A-coeff (with kap)", sym(ha), flush=True)
Z, kap, c, d = sp.symbols("Z kap c d")
nf = -sym(ha/hn) - Z*sym(hz/hn)
pols = {}
for k in ("H41", "H42"):
    pol = sp.factor(sum((sym(v)*nf**i*Z**j for (i, j, a), v in t[k].items() if i + j + a == 2), sp.S.Zero))
    pols[k] = sp.numer(sp.together(pol))
    print(k, "projected quadratic in Z:", pol, flush=True)
    print("   Z^2 coefficient:", sp.factor(sp.Poly(pols[k], Z).coeff_monomial(Z**2)), flush=True)
res = sp.factor(sp.resultant(pols["H41"], pols["H42"], Z))
print("resultant in Z:", res, flush=True)
num = sp.numer(sp.together(res))
coeffs = sp.Poly(sp.expand(num), c, d).coeffs()
print("c,d coefficients of the resultant numerator:", [sp.factor(x) for x in coeffs], flush=True)
print("gcd over the coefficients:", sp.factor(sp.gcd_list(coeffs)), flush=True)
print("complete")
