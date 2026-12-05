"""c7: the three exceptional ratios f = F/(VL) = -1/3, 1/4, 1 on the tie p = 2 delta (1 < p < 2), at s = 0, from the
own angular polynomials ang_<orient>.pkl (ang.py; profile-free and c, d, V-free, o and k = c K0/(4 - o) symbolic).
Physical relation j = (4 - o) a^2 / f. Own series code; the lane's numbers are compared as data only.
 f = -1/3: n = w - phi, a solved from W (unit a-pivot), every row on that graph in powers of n.
 f = 1/4:  w solved from H (radial row, unit w-pivot); lambda_R = d_w R / d_w W at the base; (R - lambda_R W)|H.
 f = 1:    R(a = 0) = b0 C_R, b0 = w (16 w - (1 - f)); G_R = (C_W R - C_R W)/a; w solved from G_B; rows on it.
With fp=<q>: the same at f = f0 + q (a rational sample offset), to check that the low-order identities hold off the
exceptional ratio too (sample points at s = 0; f symbolic was too slow in sympy).
Usage: ratios.py orient [fp=<q>]
"""
import pickle
import sys
import time
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
T0 = time.time()
orient = sys.argv[1] if len(sys.argv) > 1 else "plain"
withfp = len(sys.argv) > 2 and sys.argv[2].startswith("fp=")
a, j, f, w, o, k, n, fp_, X = sp.symbols("a j f w o k n fp X")
fp = sp.Rational(sys.argv[2][3:]) if withfp else fp_
ANG = {kk: sp.sympify(v) for kk, v in pickle.loads((HERE / f"ang_{orient}.pkl").read_bytes())["ang"].items()}
NAMES = ["W", "H", "B", "B2", "H43", "H44", "Z", "DW", "DH", "DB", "DB2", "DZ"]


def log(*x):
    print(*x, f"[{time.time() - T0:.0f}s]", flush=True)


def simp(e):
    return sp.factor(sp.cancel(sp.together(e)))


def ser(expr, x, N):
    """coefficients of x^0..x^N of a polynomial expression in x"""
    e = sp.expand(expr)
    return [simp(e.coeff(x, m)) for m in range(N + 1)]


def solve_series(G, x, y, y0, N):
    """y = y0 + y1 x + ... + yN x^N with G(x, y(x)) = O(x^(N+1)); G polynomial in x, y"""
    ys = [y0]
    for m in range(1, N + 1):
        cur = sum(ys[i] * x ** i for i in range(m)) + X * x ** m
        cm = sp.expand(sp.expand(G.subs(y, cur)).coeff(x, m))
        sol = sp.solve(cm, X)
        assert len(sol) == 1, (m, cm)
        ys.append(simp(sol[0]))
    return ys


def on_graph(R, x, y, ys, N):
    cur = sum(ys[i] * x ** i for i in range(len(ys)))
    return ser(R.subs(y, cur), x, N)


def phys(R, fv):
    return sp.expand(R.subs({j: (4 - o) * a ** 2 / fv, f: fv}))


log("orientation", orient, "| offset fp:", fp if withfp else 0)

# ---------------------------------------------------------------- f = -1/3
f0 = sp.Rational(-1, 3)
fv = f0 + fp if withfp else f0
phi = (1 - fv) / 16
rows = {kk: sp.expand(phys(ANG[kk], fv).subs(w, phi + n)) for kk in NAMES}
W = rows["W"]
print("=== f = -1/3 (phi = (1 - f)/16 = 1/12 at fp = 0) ===")
print("W at a = 0, coefficients n^0, n^1, n^2:", ser(W.subs(a, 0), n, 2))
Wa = simp(sp.diff(W, a).subs({a: 0, n: 0}))
print("W a-pivot at the base:", Wa)
alph = solve_series(W, n, a, sp.Integer(0), 4)
print("graph a(n) coefficients n^1..n^4:", alph[1:])
for kk in NAMES[1:]:
    cs = on_graph(rows[kk], n, a, alph, 4)
    first = next((m for m, cc in enumerate(cs) if cc != 0), None)
    lead = cs[first] if first is not None else None
    ratio = simp(lead / Wa) if lead is not None else None
    extra = sorted(str(s) for s in (lead.free_symbols if lead is not None else set()))
    print(f"  {kk}: zero coefficients through n^{(first - 1) if first is not None else 4}; first nonzero n^{first}:",
          lead, "| / W a-pivot:", ratio, "| symbols:", extra)
log("f = -1/3 done")

# ---------------------------------------------------------------- f = 1/4
f0 = sp.Rational(1, 4)
fv = f0 + fp if withfp else f0
phi = (1 - fv) / 16
rows = {kk: phys(ANG[kk], fv) for kk in NAMES}
print("=== f = 1/4 (phi = 3/64 at fp = 0) ===")
Hw = simp(sp.diff(rows["H"], w).subs({a: 0, w: phi}))
print("H w-pivot at the base:", Hw, "| W w-derivative at the base:", simp(sp.diff(rows["W"], w).subs({a: 0, w: phi})))
# lambda_R as a function of f at s = 0 (regularity at f = 1/4)
lam = {}
Wf = sp.expand(ANG["W"].subs(j, 0))
for kk in NAMES:
    Rf = sp.expand(ANG[kk].subs(j, 0))
    num = sp.diff(Rf, w).subs({a: 0}).subs(w, (1 - f) / 16)
    den = sp.diff(Wf, w).subs({a: 0}).subs(w, (1 - f) / 16)
    lamf = simp(num / den)
    dd = sp.denom(sp.together(lamf))
    lam[kk] = simp(lamf.subs(f, fv))
    print(f"  lambda_{kk}(f) at s = 0:", lamf, "| denominator at f = 1/4:", dd.subs(f, sp.Rational(1, 4)))
hs = solve_series(rows["H"], a, w, phi, 3)
print("H graph w(a) coefficients a^1..a^3:", hs[1:])
WH = on_graph(rows["W"], a, w, hs, 3)
print("W|H coefficients a^0..a^3:", WH)
print("W|H at k = 0, a^2:", simp(WH[2].subs(k, 0)), "| lane (10192 o - 39085)/6272, ratio:",
      simp(WH[2].subs(k, 0) / ((10192 * o - 39085) / 6272)) if not withfp else "-")
quad = []
for kk in NAMES:
    if kk in ("W", "H"):
        continue
    cs = on_graph(sp.expand(rows[kk] - lam[kk] * rows["W"]), a, w, hs, 3)
    quad.append(cs[2])
    print(f"  ({kk} - lambda W)|H a^0..a^3:", cs[0], cs[1], "|", cs[2], "|", simp(cs[3].subs(k, 0)), "(a^3 at k = 0)")
    if kk == "B" and not withfp:
        print("    B a^3 at k = 0 / lane -3(93520 o - 377093)/1568:",
              simp(cs[3].subs(k, 0) / (-3 * (93520 * o - 377093) / 1568)))
        b3 = sp.numer(simp(cs[3].subs(k, 0)))
        w2 = sp.numer(simp(WH[2].subs(k, 0)))
        print("    resultant in o of the numerators of W|H a^2 and (B - lambda W)|H a^3 (k = 0):", sp.resultant(
            sp.Poly(w2, o), sp.Poly(b3, o)))
print("gcd of the a^2 coefficients of (R - lambda_R W)|H:", sp.factor(sp.gcd_list([sp.numer(sp.together(q)) for q in quad])))
log("f = 1/4 done")

# ---------------------------------------------------------------- f = 1
f0 = sp.Integer(1)
fv = f0 + fp if withfp else f0
print("=== f = 1 ===")
b0 = w * (16 * w - (1 - f))
C = {}
for kk in NAMES:
    R0 = sp.Poly(sp.expand(ANG[kk].subs({a: 0, j: 0})), w)
    q, rem = sp.div(R0, sp.Poly(b0, w))
    assert rem.is_zero, (kk, rem)
    C[kk] = sp.expand(q.as_expr().subs(f, fv))
print("every row at a = 0 is divisible by b0 = w (16 w - (1 - f)) (f symbolic): True")
print("C_W at the meeting point w = 0, f = 1:", C["W"].subs({w: 0, fp: 0}))
rows = {kk: phys(ANG[kk], fv) for kk in NAMES}
G = {}
for kk in NAMES:
    if kk == "W":
        continue
    num = sp.expand(C["W"] * rows[kk] - C[kk] * rows["W"])
    assert sp.expand(num.subs(a, 0)) == 0
    G[kk] = sp.expand(sp.cancel(num / a))
GB = G["B"]
print("G_B at a = 0, w = phi:", simp(GB.subs({a: 0}).subs(w, (1 - fv) / 16)), "| w-pivot at the meeting point:",
      simp(sp.diff(GB, w).subs({a: 0, w: 0, fp: 0})))
gs = solve_series(GB, a, w, (1 - fv) / 16, 3)
print("G_B graph w(a) coefficients a^1..a^3:", gs[1:])
print("G_H on the graph, a^0 (k free):", on_graph(G["H"], a, w, gs, 0)[0])
res = {}
for kk, R in [("H", rows["H"])] + [("G_" + kk, G[kk]) for kk in G if kk != "B"]:
    cs = on_graph(R.subs(k, 0), a, w, gs, 2)
    res[kk] = cs[2]
    print(f"  {kk} at k = 0 on the G_B graph, a^0..a^2:", cs[0], cs[1], "|", cs[2])
if not withfp:
    nums = [sp.numer(sp.together(v)) for v in (res["H"], res["G_DW"], res["G_DB"], res["G_DB2"])]
    print("Groebner basis in Q[o] of the a^2 coefficients of H, G_DW, G_DB, G_DB2:", list(sp.groebner(nums, o)))
log("complete")
