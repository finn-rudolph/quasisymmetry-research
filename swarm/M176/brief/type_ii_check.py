"""M176 brief writer, first test (part 2): M154 result.md section 2.4 regenerated from the rows, not from M152's cache.

At a type-(ii) place in the canonical chart (t = -p^2/4, D = V(p) d/dp, V = 1 + v1 p + ..., x = x0 + x1 p + ...,
w = c - d = w0 + w1 p + ..., every coefficient and all fourteen constants symbolic), the first coefficients of R1_W12
and of the field residuals D(a) - D_a, D(v) - D_v force 2 x0^2 = h_F.  The series engine is M152's
(swarm/M152/gen/curve_series.py, read only); the rows are swarm/M146/attach/rows/, the source of the frozen Lean data
(lean/gen/tstar4.py reads the same directory).  Only R1_W12 is evaluated (four-row data suffice).

Why it matters for M176: if the leaf (or the formal leaf over the residue field) at a transversal prime over t = 0
of the (t, x) projection is a type-(ii) germ with x0 = X, then X^2 = h_F/2 contradicts X transcendental over C.

Run: swarm/sw run M176 swarm/M176/brief/type_ii_check.py [N]   (N = relative precision, default 4)
"""
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M152" / "gen"))
import curve_series as cs  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
t0 = time.time()
eqs, ctx, names, vals = cs.equations(N, rows=["R1_W12"], verbose=False)
print(f"series to relative precision {N} in {time.time() - t0:.1f} s; nominal valuations {vals}")
S = {n: sp.Symbol(n) for n in names}


def poly(key):
    f = eqs[key]
    out = 0
    for ex, c in f.to_dict().items():
        term = sp.Rational(int(c.p), int(c.q))
        for n, e in zip(names, ex):
            if e:
                term *= S[n] ** e
        out += term
    return sp.expand(out)


for key in ("R1_W12[-5]", "R1_W12[-4]", "R1_W12[-3]", "Da[-1]", "Da[0]", "Dv[-2]", "Dv[-1]", "Dv[0]"):
    print(f"{key} = {sp.factor(poly(key))}")

v1, x0, x1, hF = S["v1"], S["x0"], S["x1"], S["hF"]
r1m4 = poly("R1_W12[-4]")
assert sp.expand(r1m4 + 60 * v1) == 0, "R1_W12[-4] is not -60 v1"
sub = {v1: 0}
dv0 = poly("Dv[0]").subs(sub)
r1m3 = poly("R1_W12[-3]").subs(sub)
da0 = poly("Da[0]").subs(sub)
comb = sp.expand(2 * dv0 - r1m3 / 12 + da0)
print("at v1 = 0:  2 Dv[0] - R1_W12[-3]/12 + Da[0] =", comb)
ok = sp.expand(comb - (2 * x0 ** 2 - hF)) == 0
print("identity 2 x0^2 - h_F:", "HOLDS" if ok else "FAILS")
print("free symbols of the combination:", sorted(map(str, comb.free_symbols)))
print("dl (delta) absent:", S["dl"] not in comb.free_symbols)
sys.exit(0 if ok else 1)
