"""Fork V5: own leading (s -> 0) angular polynomials on the stationary conic, then items (e) and (a) of X84 REVIEW_3
verdict 5. No lane code. Chart: free.Frozen('weighted') (weight = power of the scale s = L), all 13 profiles and o
symbolic, K0 = (4 - o) k / c (glob_k). z <- W31 (unit pivot); effective rows W = W30, H = H30, B = d H41,
B2 = d H42; derivatives along the graph field (z -> Z); Z1 = (field of z - E Z)/d. Angular polynomial = lowest
s-power part with L = 1, A = a/c, T = j/(c^2 V), F = V f, P = w, then c = d = V = 1 and j f -> (4 - o) a^2.
Usage: angular_own.py order
"""
import sys
import time
import sympy as sp
from free import Frozen

T0 = time.time()


def log(*a):
    print(*a, f"[{time.time() - T0:.0f}s]", flush=True)


order = int(sys.argv[1]) if len(sys.argv) > 1 else 5
ch = Frozen("weighted", order, glob_k=True)
r = ch.r
g = r.g
log("built; C3, W11 pivots", ch.pivC3, ch.pivW11)
W31 = ch.row("W31")
piv = r.part(r.subs(W31.derivative("z"), {k: r.zero for k in r.small}), 0)
ipiv = r.inv_monomial(piv)
log("W31 z pivot", piv)
Z = r.zero
for _ in range(order + 3):
    res = r.subs(W31, {"z": Z})
    if res == 0:
        break
    Z = r.red(Z - r.low(res)[1] * ipiv)
assert r.subs(W31, {"z": Z}) == 0
gfield = {k: r.subs(v, {"z": Z}) for k, v in ch.field.items() if k != "z"}


def Eg(f):
    return ch.E(f, gfield)


def eff(k):
    return r.subs(ch.row(k), {"z": Z})


rows = {"W": eff("W30"), "H": eff("H30"), "B": r.red(g["d"] * eff("H41")), "B2": r.red(g["d"] * eff("H42"))}
rows["Z"] = r.red(g["id"] * (r.subs(ch.field["z"], {"z": Z}) - Eg(Z)))
for k in ("W", "H", "B", "B2"):
    rows["D" + k] = Eg(rows[k])
rows["DDH"] = Eg(rows["DH"])
rows["DZ"] = Eg(rows["Z"])
rows["S"] = r.red(rows["B"] + rows["B2"])  # d (H41 + H42)
log("effective rows built")

a, j, f, w, o, k = sp.symbols("a j f w o k")
S = {"L": 1, "A": a, "T": j, "F": f, "P": w, "c": 1, "ic": 1, "d": 1, "id": 1, "V": 1, "iV": 1}


def angular(poly, shift=0):
    wt, part = r.low(poly)
    if wt is not None and shift:
        wt = wt + shift
        part = r.part(poly, wt)
    if part is None:
        return None, 0
    out = 0
    for e, cf in part.terms():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm, x in zip(r.names, e):
            if x:
                t *= S.get(nm, sp.Symbol(nm)) ** x
        out += t
    out = sp.expand(out)
    # reduce j f -> (4 - o) a^2
    P = sp.Poly(out, j, f)
    red = 0
    for (mj, mf), cf in P.terms():
        m = min(mj, mf)
        red += cf * j ** (mj - m) * f ** (mf - m) * ((4 - o) * a ** 2) ** m
    return wt, sp.expand(red)


ang = {}
for kk, v in rows.items():
    wt, p = angular(v)
    if wt is None or wt > order:
        log(kk, "beyond order")
        continue
    if wt == order and kk not in ("DW", "DB", "DB2", "DH", "DDH", "DZ"):
        pass
    ang[kk] = p
    extra = sorted(str(x) for x in p.free_symbols - {a, j, f, w, o, k})
    log(kk, "lowest weight", wt, "terms", len(sp.Add.make_args(p)), "other symbols", extra)
ang1 = {}
for kk in ("W", "H", "B", "S"):
    wt1, p1 = angular(rows[kk], 1)
    if wt1 is not None and wt1 <= order:
        ang1[kk] = p1
        log(kk, "next weight", wt1, "saved")
import pickle  # noqa: E402
from pathlib import Path  # noqa: E402
(Path(__file__).resolve().parent / f"ang_{order}.pkl").write_bytes(pickle.dumps({kk: str(v) for kk, v in ang.items()}))
(Path(__file__).resolve().parent / f"ang1_{order}.pkl").write_bytes(pickle.dumps({kk: str(v) for kk, v in ang1.items()}))
log("complete")
