"""Fork V5: items (e), (a), (b)-leading from the own angular polynomials ang_<order>.pkl (angular_own.py).
Own series code (no lane code); the lane's printed polynomials (l_cubic.txt, l_checks.txt, l_interior.txt) are
compared as data only (ratios printed).
Usage: analyse.py order
"""
import pickle
import sys
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
order = int(sys.argv[1]) if len(sys.argv) > 1 else 5
a, j, f, w, o, k, x, t, y = sp.symbols("a j f w o k x t y")
UNK = sp.Symbol("unknown_w")
ang = {kk: sp.sympify(v) for kk, v in pickle.loads((HERE / f"ang_{order}.pkl").read_bytes()).items()}


def branch(rows, var, w0, n):
    """w(var) = w0 + w1 var + ... solving rows['W'] = 0; returns list and a coefficient function"""
    W = rows["W"]
    ws = [w0]
    piv = sp.factor(sp.diff(W, w).subs({var: 0, w: w0}))
    assert piv != 0
    for m in range(1, n + 1):
        cur = sum(ws[i] * var ** i for i in range(m)) + UNK * var ** m
        cm = sp.expand(sp.series(W.subs(w, cur), var, 0, m + 1).removeO()).coeff(var, m)
        sol = sp.solve(cm, UNK)
        assert len(sol) == 1
        ws.append(sp.factor(sol[0]))
    return ws, piv


def coeffs(R, var, ws, n):
    cur = sum(ws[i] * var ** i for i in range(len(ws)))
    ser = sp.expand(sp.series(R.subs(w, cur), var, 0, n + 1).removeO())
    return [sp.factor(ser.coeff(var, m)) for m in range(n + 1)]


def ratio(p, q):
    return sp.factor(sp.cancel(p / q))


print("=== (e) separated tie, affine sheet: l = 1, K = 0, j = (4 - o) a^2 / f, w0 = (1 - f)/16 ===", flush=True)
rows = {kk: sp.expand(v.subs({k: 0, j: (4 - o) * a ** 2 / f})) for kk, v in ang.items()}
ws, piv = branch(rows, a, (1 - f) / 16, 3)
print("W pivot in w at a = 0:", piv, flush=True)
H = coeffs(rows["H"], a, ws, 2)
B = coeffs(rows["B"], a, ws, 3)
DW = coeffs(rows["DW"], a, ws, 3)
print("H a^0, a^1:", H[0], H[1], "| B a^0..a^2:", B[:3], "| DW a^0..a^2:", DW[:3], flush=True)
lane = {
    "H2": "2*(175*f**4 + 324*f**3*o - 1287*f**3 + 252*f**2*o - 1016*f**2 + 60*f*o - 227*f + 4*o - 13)/(3*(3*f + 1)**2*(4*f - 1))",
    "B3": "-(4830*f**6 + 11592*f**5*o - 62958*f**5 - 17832*f**4*o + 48945*f**4 - 32672*f**3*o + 120377*f**3 - 16064*f**2*o + 62189*f**2 - 3176*f*o + 12569*f - 216*o + 864)/(16*f*(3*f + 1)**3*(4*f - 1))",
    "DW3": "-(4830*f**7 + 11592*f**6*o - 5418*f**6 + 59784*f**5*o - 215145*f**5 + 33400*f**4*o - 138643*f**4 - 10128*f**3*o + 32709*f**3 - 11688*f**2*o + 44673*f**2 - 2872*f*o + 11362*f - 216*o + 864)/(96*f*(3*f + 1)**3*(4*f - 1))"}
own = {"H2": H[2], "B3": B[3], "DW3": DW[3]}
for kk in own:
    print(kk, "own / lane (l_cubic.txt):", ratio(own[kk], sp.sympify(lane[kk])), flush=True)
print("DW3 own:", own["DW3"], flush=True)
# first a coefficient of H with K free: -4 k f / 3 expected
rowsK = {kk: sp.expand(v.subs({j: (4 - o) * a ** 2 / f})) for kk, v in ang.items()}
wsK, _ = branch(rowsK, a, (1 - f) / 16, 1)
print("H first a coefficient with k free:", coeffs(rowsK["H"], a, wsK, 1)[1], flush=True)
nums = [sp.factor(sp.numer(sp.together(v))) for v in (own["H2"], own["B3"], own["DW3"])]
r1 = sp.factor(sp.resultant(nums[0], nums[1], o))
r2 = sp.factor(sp.resultant(nums[0], nums[2], o))
print("numerators:", [sp.factor(nn) for nn in nums], flush=True)
print("Res_o(H2, B3) =", r1, flush=True)
print("Res_o(H2, DW3) =", r2, flush=True)
print("gcd =", sp.factor(sp.gcd(r1, r2)), flush=True)
zz = sp.Symbol("zz")
gb = sp.groebner(nums + [zz * f * (f - 1) * (3 * f + 1) * (4 * f - 1) - 1], zz, o, f, order="lex")
print("ideal (H2, B3, DW3) with f (f-1)(3f+1)(4f-1) inverted:", list(gb), flush=True)

print("=== (a) strictly speed-leading axial sheet: a = x t, j = t, f = (4 - o) x^2 t, w0 = 0 ===", flush=True)
rows = {kk: sp.expand(v.subs({a: x * t, j: t, f: (4 - o) * x ** 2 * t}, simultaneous=True)) for kk, v in ang.items()}
ws, piv = branch(rows, t, sp.Integer(0), 2)
print("W pivot in w:", piv, "w1:", ws[1], flush=True)
val = {kk: coeffs(rows[kk], t, ws, 2) for kk in ("DW", "B", "DB", "DB2", "Z", "H", "DH")}
for kk, v in val.items():
    print(kk, "t^0, t^1:", v[0], v[1], flush=True)
dx = sp.factor(-val["DW"][2].subs(x, 32) / sp.diff(val["DW"][1], x))
print("DW x-pivot:", sp.diff(val["DW"][1], x), "| x1 = dx/dt at t = 0:", dx, flush=True)
tests = {kk: sp.factor((val[kk][2] + dx * sp.diff(val[kk][1], x)).subs(x, 32)) for kk in ("B", "DB", "DB2", "Z")}
print("second coefficients on the DW graph at x = 32:", tests, flush=True)
print("lane (l_checks.txt): [-32*(24*o - 97), -32*(3*o - 2)/3, -8*(12*o - 89)/3, -2*(24*o - 97)/3]", flush=True)
print("ideal over Q[o]:", list(sp.groebner(list(tests.values()), o)), flush=True)
# also: the linear term of DW at s = f = 0 in (a, j) before x: coefficient of a and j
lin = sp.expand(ang["DW"].subs(w, 0))
print("DW at w = 0: coefficient of a:", lin.coeff(a, 1).subs({j: 0, f: 0}), " of j:", lin.coeff(j, 1).subs({a: 0, f: 0}),
      flush=True)

print("=== (b) strictly speed-leading affine sheet at s = f = 0 (leading part) ===", flush=True)
for title, sub, n in (("a = x t, j = t, f = (4 - o) x^2 t", {a: x * t, j: t, f: (4 - o) * x ** 2 * t}, 2),
                      ("o = 4, f = 0, j = y a^2", {o: 4, f: 0, j: y * a ** 2}, 3)):
    var = t if "t" in title.split(",")[0] else a
    rows = {kk: sp.expand(v.subs(sub, simultaneous=True)) for kk, v in ang.items()}
    ws, piv = branch(rows, var, sp.Rational(1, 16), n)
    print(title, "| W pivot", piv, "w1", ws[1], flush=True)
    for kk in ("B", "DW"):
        print("  ", kk, coeffs(rows[kk], var, ws, n), flush=True)
print("complete", flush=True)
