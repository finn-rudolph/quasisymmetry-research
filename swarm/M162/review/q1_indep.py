"""M162 referee: independent check of Proposition Q1 (first layer at q, g = 0, all positions).

Rows: X89's own scratch rows (X88 referee's own.py exporter, swarm/X89/scratch/rows), not the indep_rows export
the lane used.  Own algebra, written here (not the lane's columns nor X89's axis_layer.py):
chart a = 1, x = u, base point of q at g = 0: v = -x, eta = x, x^2 = 0.  First order in h:
    v = -x + h(al0 + al1 x),  eta = x + h(be0 + be1 x),  x^2 = h(si0 + si1 x)   (mod h^2)
so x^3 = h si0 x, x^4 = 0.  Each row r = P0 + h P1 (P0: nominal top, P1: next) gives the first-h remainder
    [P0(x,-x,x) up to x^3 with x^2, x^3 replaced] + dP0/dv (al) + dP0/deta (be) + P1(x,-x,x)   (mod x^2)
Constant and x parts: A_i^(1), B_i^(1).  Solve the six unknowns from rows 0, 3, 6; print A^(1), B^(1) for all rows.
Also asserts: the top P0 at g = 0 has no profile constant (part of (V)); P0(x,-x,x) = O(x^2).
Positions t, c, d symbolic (each row divided by its unit t^nu c d).
Usage: swarm/sw run M162 swarm/M162/review/q1_indep.py
"""
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89"))
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
from generators import DEGREES, UNITS, data, own  # noqa: E402

t0 = time.time()
t, c, d, x = sp.symbols("t c d x")
PS = sp.symbols(own.PROF)
P = dict(zip(own.PROF, PS))
k = sp.Symbol("k")
# g = 0: omF = 4, lFG = (k - 4 omG)/2
img = dict(P)
img["omF"] = sp.Integer(4)
img["lFG"] = (k - 4 * P["omG"]) / 2
others = [s for s in PS if str(s) not in ("omF", "lFG")]

al0, al1, be0, be1, si0, si1 = sp.symbols("al0 al1 be0 be1 si0 si1")
A1, B1 = {}, {}
for i in range(24):
    unit = t ** UNITS[i // 3] * c * d
    top = {}      # (u,v,e) -> coefficient (top layer, a^.. with a = 1)
    nxt = {}      # (u,v,e) -> coefficient, next layer, u+v+e <= 1
    for (T, C, D, a, u, v, e, *prof), co in data(i):
        hp = DEGREES[i] - (a + u + v + 2 * e)
        if hp > 1 or u + v + e > 3:
            continue
        if hp == 1 and u + v + e > 1:
            continue
        val = sp.Rational(int(co.p), int(co.q)) * t ** T * c ** C * d ** D
        for p, ex in zip(own.PROF, prof):
            if ex:
                val *= img[p] ** ex
        tgt = top if hp == 0 else nxt
        tgt[(u, v, e)] = tgt.get((u, v, e), 0) + val
    top = {m: sp.expand(sp.simplify(v_ / unit)) for m, v_ in top.items()}
    nxt = {m: sp.expand(v_ / unit) for m, v_ in nxt.items()}
    for m, v_ in top.items():
        assert not (v_.free_symbols - set()), (i, m, v_)          # position- and profile-free at g = 0
    # P0 along the base curve: coefficient c_n of x^n
    cn = [sum((v_ * (-1) ** m[1] for m, v_ in top.items() if sum(m) == n), sp.Integer(0)) for n in range(4)]
    assert cn[0] == 0 and cn[1] == 0, (i, cn)
    # derivatives of P0 along the base curve, x^0 and x^1 coefficients
    dv = [sum((v_ * m[1] * (-1) ** (m[1] - 1) for m, v_ in top.items() if sum(m) == n + 1), sp.Integer(0))
          for n in range(2)]
    de = [sum((v_ * m[2] * (-1) ** m[1] for m, v_ in top.items() if sum(m) == n + 1), sp.Integer(0))
          for n in range(2)]
    p1 = [sum((v_ * (-1) ** m[1] for m, v_ in nxt.items() if sum(m) == n), sp.Integer(0)) for n in range(2)]
    A1[i] = cn[2] * si0 + dv[0] * al0 + de[0] * be0 + p1[0]
    B1[i] = cn[2] * si1 + cn[3] * si0 + dv[1] * al0 + dv[0] * al1 + de[1] * be0 + de[0] * be1 + p1[1]
print(f"rows read [{time.time()-t0:.0f}s]", flush=True)
sol = sp.solve([A1[i] for i in (0, 3, 6)] + [B1[i] for i in (0, 3, 6)], [al0, be0, si0, al1, be1, si1], dict=True)
assert len(sol) == 1
sol = sol[0]
for nm in (al0, be0, si0, al1, be1, si1):
    print(f"{nm} = {sp.factor(sol[nm])}", flush=True)
allk = True
for i in range(24):
    a_ = sp.factor(sp.expand(A1[i].subs(sol)))
    b_ = sp.factor(sp.expand(B1[i].subs(sol)))
    fa = a_.free_symbols & set(others)
    allk &= not fa
    print(f"row {i:2d}: A^(1) = {a_}   | B^(1) = {b_}", flush=True)
print("A^(1) free of every profile constant except k, all rows:", allk)
print(f"[{time.time()-t0:.0f}s]")
