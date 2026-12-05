"""Referee (X86 session 2): first-order kappa screening on the open singular strata, own conversion and solve.

Rows: fork E's physical engine review/E/own_phys.py (eng.py rows). Own Laurent conversion, own J = (3 E H30 + W31)/A
(physical E; the lane's frozen J differs by -24 (s/A) H30), own T substitution T = w A^2/(F_b + n), own solve.
Clock A: two pivot rows solve (n, z) = (n1 A, z1 A); the order-A residual of every other row is printed.
Profiles random (seed) except kap; positions c, d symbolic.

usage: own_screen.py <seed> <stratum: ordinary | U0 | V0 | D2>
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "E"))
import sympy as sp  # noqa: E402
from sympy import QQ  # noqa: E402
from sympy.polys.rings import ring  # noqa: E402
from own_phys import build  # noqa: E402

seed, stratum = int(sys.argv[1]), sys.argv[2]
R, rows, laur, E = build(order=4, verbose=False)  # order 4: E(P) of the Laurent numerator A^3 has degree 4
g = R.g
PROFS = ["b", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
rs, hs, cs, ds, ks = sp.symbols("r h c d kap")
K = QQ.frac_field(rs, hs, cs, ds, ks)
r, h, c, d, kap = (K.convert(s) for s in (rs, hs, cs, ds, ks))
rnd = random.Random(seed)
pv = {p: QQ(rnd.randint(-9, 9), rnd.randint(1, 5)) for p in PROFS}
if pv["omF"] == 4:
    pv["omF"] = QQ(7, 3)
print("profiles", pv, flush=True)
o = K.convert(pv["omF"])
w = 4 - o
rate = {"ordinary": (r, h), "U0": (K.convert(-1), h), "V0": (r, K.convert(-1)),
        "D2": (r, -r / (4 * r + 1))}[stratum]
rr, hh = rate
S, n, z, A, T = ring("n z A T", K)
U, V = (1 + rr) / 16, (1 + hh) / 16
Fb = U + V - 16 * U * V
assert Fb == (1 - rr * hh) / 16
img = {"c": c, "ic": 1 / c, "d": d, "id": 1 / d, "U": U, "V": V, **{p: K.convert(v) for p, v in pv.items()}}
img["lFG"] = ((4 - o) * kap - o * img["omG"]) / 2

lam = R.red(g["T"] * (g["c"] + g["d"]) - g["A"])
P = laur["H30"]
X = R.red(E(P) - 2 * lam * P)
EH = E(rows["H30"])


def to_S(f, maxw, tinv=False):
    out = {}
    pw = {}
    for e, co in f.terms():
        ex = dict(zip(R.names, (int(x) for x in e)))
        i, j, a, t = ex["n"], ex["z"], ex["A"], ex["T"] - (1 if tinv else 0)
        if i + j + a + 2 * t > maxw:
            continue
        coef = K.convert(QQ(int(co.p), int(co.q)))
        for nm, k in ex.items():
            if k and nm not in ("n", "z", "A", "T"):
                if (nm, k) not in pw:
                    pw[(nm, k)] = img[nm] ** k
                coef = coef * pw[(nm, k)]
        out[(i, j, a, t)] = out.get((i, j, a, t), K.zero) + coef
    res = S(0)
    for (i, j, a, t), cf in out.items():
        if t > 0:
            fac = sum(((K.convert(sp.binomial(-t, p)) * Fb ** (-t - p)) * n**p for p in range(maxw + 1)), S(0)) * w**t
        elif t == 0:
            fac = S(1)
        else:
            fac = (S(Fb) + n) / w
        res += S(cf) * n**i * z**j * A**(a + 2 * t) * fac
    return S({m: v for m, v in res.terms() if m[3] == 0 and m[0] + m[1] + m[2] <= maxw})


tabs = {k: to_S(rows[k], 1) for k in ("W30", "W31", "H41", "H42")}
tabs["H30"] = to_S(rows["H30"], 1) + to_S(P, 1, tinv=True)
Jn = to_S(3 * EH + rows["W31"], 2) + 3 * to_S(X, 2, tinv=True)
assert all(m[2] >= 1 for m in Jn.monoms()), "J numerator not divisible by A"
tabs["J"] = S({(i, j, a - 1, t): v for (i, j, a, t), v in Jn.terms() if i + j + a - 1 <= 1})
lin = {k: [tabs[k].coeff(x) for x in (n, z, A)] for k in tabs}
for k, v in lin.items():
    assert tabs[k].coeff(1) == 0, k
piv = {"ordinary": ("W30", "W31"), "U0": ("H30", "J"), "V0": ("H30", "J"), "D2": ("W30", "H30")}[stratum]
(an, az, aA), (bn, bz, bA) = lin[piv[0]], lin[piv[1]]
det = an * bz - az * bn
print(stratum, "pivots", piv, "det(n,z) =", sp.factor(K.to_sympy(det)), flush=True)
n1 = (-aA * bz + az * bA) / det
z1 = (-an * bA + aA * bn) / det
for k, (xn, xz, xA) in lin.items():
    if k in piv:
        continue
    res = xn * n1 + xz * z1 + xA
    expr = sp.factor(K.to_sympy(res))
    print(f"  order-A residual {k}: {expr}", flush=True)
    print(f"     at kap = 0: {sp.factor(expr.subs(ks, 0))}", flush=True)
print("complete")
