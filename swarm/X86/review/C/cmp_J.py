"""Referee: compare J (and H30, W31, E H30) linear coefficients: lane physical/frozen tables vs own (fork E engine).
At one rational rate point and fixed rational profiles, kap symbolic."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "E"))
import sympy as sp
from sympy import QQ
from affine_graph import Scalars, sym, tables
from kappa_physical import physical_tables
from own_phys import build

r0, h0 = sp.Rational(2, 7), sp.Rational(5, 3)
prof = {"b": sp.Rational(1, 2), "hF": sp.Rational(3), "hFF": sp.Rational(-1, 3), "hFFF": 2, "hFFFF": sp.Rational(1, 5),
        "omF": sp.Rational(7, 3), "omG": sp.Rational(-2), "lFF": sp.Rational(3, 4), "lGG": 1, "mFFF": 2, "mFFG": -1,
        "mFGG": sp.Rational(1, 3), "mGGG": 3}
lane_names = {"b": "beta", "omF": "o"}
sub = {lane_names.get(k, k): v for k, v in prof.items()}
sub.update({"r": r0, "h": h0})
sc = Scalars(sub)
keys = ("W30", "W31", "H30", "DH30", "J")
mons = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
for eng in ("lane", "physical"):
    tb = tables(eng, 1, sc, keys) if eng == "lane" else physical_tables(1, sc, keys)
    for k in keys:
        print(eng, k, [sym(tb[k].get(m, sc.Z)) for m in mons], flush=True)

# own: fork E engine
R, rows, laur, E = build(order=4, verbose=False)  # order 4: E(P) of the Laurent numerator A^3 has degree 4
kap, c, d, n, z, A, T = sp.symbols("kap c d n z A T")
o = prof["omF"]; w = 4 - o
U, V = (1 + r0) / 16, (1 + h0) / 16
Fb = U + V - 16 * U * V
vals = {"c": c, "ic": 1 / c, "d": d, "id": 1 / d, "U": U, "V": V, **prof}
vals["lFG"] = ((4 - o) * kap - o * prof["omG"]) / 2


def expr(f, tinv=False):
    out = 0
    for e, co in f.terms():
        ex = dict(zip(R.names, (int(x) for x in e)))
        t = sp.Rational(int(co.p), int(co.q))
        for nm, k in ex.items():
            if k:
                t *= {"n": n, "z": z, "A": A, "T": T}.get(nm, vals.get(nm)) ** k
        out += t
    return out / T if tinv else out


lam = R.red(R.g["T"] * (R.g["c"] + R.g["d"]) - R.g["A"])
P = laur["H30"]
X = R.red(E(P) - 2 * lam * P)
Hfull = expr(rows["H30"]) + expr(P, True)
EHfull = expr(E(rows["H30"])) + expr(X, True)
W31 = expr(rows["W31"])
Tsub = w * A**2 / (Fb + n)
eps = sp.Symbol("eps")


def lin(e, divA=False):
    e = sp.expand(e.subs(T, Tsub)) if False else e.subs(T, Tsub)
    e = e / A if divA else e
    e = e.subs({n: eps * n, z: eps * z, A: eps * A})
    s = sp.series(e, eps, 0, 2).removeO()
    s = sp.expand(s)
    return [sp.factor(s.coeff(eps, 1).coeff(x)) for x in (n, z, A)], sp.simplify(s.coeff(eps, 0))


for name, e, div in (("W31", W31, False), ("H30", Hfull, False), ("EH30", EHfull, False),
                     ("J_phys", 3 * EHfull + W31, True)):
    print("own", name, *lin(e, div), flush=True)
lamS = (T * (c + d) - A)
print("own J_frozen", *lin(3 * (EHfull - 8 * lamS * Hfull) + W31, True), flush=True)
print("complete")
