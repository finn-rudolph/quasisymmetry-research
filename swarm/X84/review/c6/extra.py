"""Fork V5 extension: (1) speed_faces.md line 11, the axial point on the separated tie: linear columns in (w, a) of
W, B, B2, Z and their derivatives at w = a = 0 (j = (4 - o) a^2 / f is higher order), the ideal of 2 x 2 minors
in Q[f]; (2) item (c), lines 51-65: the j-entries (at r = 0) of x_Sigma - x_B and of H/j, and the r-entry of H/j
(from the next-weight parts, r = s/(16 - s) at V = 1). Data: ang_5.pkl, ang1_5.pkl (angular_own.py). No lane code.
"""
import pickle
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
a, j, f, w, o, k, x, t, s = sp.symbols("a j f w o k x t s")
UNK = sp.Symbol("unknown_w")
ang = {kk: sp.sympify(v) for kk, v in pickle.loads((HERE / "ang_5.pkl").read_bytes()).items()}
ang1 = {kk: sp.sympify(v) for kk, v in pickle.loads((HERE / "ang1_5.pkl").read_bytes()).items()}

print("=== (1) axial point on p = 2 delta, f a unit ===", flush=True)
keys = ("W", "B", "B2", "Z", "DW", "DB", "DB2", "DZ")
cols = {}
for kk in keys:
    R = sp.expand(ang[kk].subs(j, (4 - o) * a ** 2 / f))
    at0 = sp.simplify(R.subs({w: 0, a: 0}))
    cols[kk] = [sp.factor(sp.diff(R, v).subs({w: 0, a: 0})) for v in (w, a)]
    print(kk, "at w = a = 0:", at0, "| columns (w, a):", cols[kk], flush=True)
minors = []
for i, k1 in enumerate(keys):
    for k2 in keys[i + 1:]:
        m = sp.factor(cols[k1][0] * cols[k2][1] - cols[k1][1] * cols[k2][0])
        if m != 0:
            minors.append(sp.numer(sp.together(m)))
print("number of nonzero minors", len(minors), "| free symbols", set().union(*[m.free_symbols for m in minors]),
      flush=True)
print("ideal of the minors in Q[f]:", list(sp.groebner(minors, f)), flush=True)
print("lane (angular_rank.txt): [(f - 1)**2]", flush=True)

print("=== (2) item (c): affine sheet on m = p - 1, a = x t, j = t, f = (4 - o) x^2 t ===", flush=True)
sub = {a: x * t, j: t, f: (4 - o) * x ** 2 * t}
R0 = {kk: sp.expand(v.subs(sub, simultaneous=True)) for kk, v in ang.items()}
R1 = {kk: sp.expand(v.subs(sub, simultaneous=True)) for kk, v in ang1.items()}


def branch(W, n, w0):
    ws = [w0]
    for m in range(1, n + 1):
        cur = sum(ws[i] * t ** i for i in range(m)) + UNK * t ** m
        cm = sp.expand(sp.series(W.subs(w, cur), t, 0, m + 1).removeO()).coeff(t, m)
        ws.append(sp.factor(sp.solve(cm, UNK)[0]))
    return sum(ws[i] * t ** i for i in range(n + 1))


wser = branch(R0["W"], 3, sp.Rational(1, 16))


def tco(R, n, wexpr=None):
    ser = sp.expand(sp.series(R.subs(w, wser if wexpr is None else wexpr), t, 0, n + 1).removeO())
    return [sp.factor(ser.coeff(t, m)) for m in range(n + 1)]


def root(R):
    c = tco(R, 3)
    assert c[0] == 0 and c[1] == 0, (c[0], c[1])
    x0 = sp.solve(c[2], x)
    assert len(x0) == 1
    x0 = x0[0]
    x1 = sp.factor(-c[3].subs(x, x0) / sp.diff(c[2], x).subs(x, x0))
    return x0, x1, c


xB0, xB1, cB = root(R0["B"])
xS0, xS1, cS = root(R0["S"])
print("x_B residue", xB0, "| x_Sigma residue", xS0, flush=True)
print("x_Sigma - x_B, j-entry at r = 0:", sp.factor(xS1 - xB1), flush=True)
print("lane (speed_columns.txt): -65536*(73728*K*o - 294912*K - 35840*o + 166985)/19683", flush=True)
cH = tco(R0["H"], 2)
print("H: t^0, t^1:", cH[0], cH[1], "| H/j j-entry at x = 256/9:", sp.factor(cH[2].subs(x, xB0)), flush=True)
# r-entry of H/j: weight-4 part of H on the s-corrected W graph, V = c = d = 1, r = s/(16 - s) ~ s/16
# joint graph: W = s^4 (W4 + s W5), w = wser + s w_s(t); first order in s
ws0, ws1 = sp.symbols("ws0 ws1")
Wj = sp.expand((R0["W"] + s * R1["W"]).subs(w, wser + s * (ws0 + ws1 * t)))
c1 = sp.expand(sp.series(sp.expand(Wj).coeff(s, 1), t, 0, 2).removeO())
sol0 = sp.solve(c1.coeff(t, 0), ws0)[0]
sol1 = sp.solve(c1.coeff(t, 1).subs(ws0, sol0), ws1)[0]
print("s-correction of the affine root: t^0", sol0, "| t^1", sp.factor(sol1), flush=True)
wsol0 = sol0 + sol1 * t
Hj = (R0["H"] + s * R1["H"]).subs(w, wser + s * wsol0)
Hs = sp.expand(sp.series(sp.expand(Hj).coeff(s, 1), t, 0, 2).removeO())
hs1 = sp.factor(Hs.coeff(t, 1).subs(x, xB0))
print("H: s^1 t^0 coefficient", sp.factor(Hs.coeff(t, 0).subs(x, xB0)), "| s^1 t^1 at x = 256/9:", hs1,
      "| r-entry (x16):", sp.factor(16 * hs1), flush=True)
hj = sp.factor(cH[2].subs(x, xB0))
print("H row ratio r-entry / j-entry, own:", sp.factor(16 * hs1 / hj), flush=True)
lane_ratio = sp.factor(-16 / (sp.Rational(2048, 2187) * (32768 * k * (o - 4) - 2304 * o + 9513)))
print("lane ratio -16 / ((2048/2187) [32768 k (o - 4) - 2304 o + 9513]):", lane_ratio, flush=True)
print("complete", flush=True)
