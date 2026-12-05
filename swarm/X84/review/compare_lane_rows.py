"""Compare the referee's rows (eng.py) with the lane's rows (X78 irregular_jets via X84 super_faces), in s,y jets."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import eng
from flint import fmpq
from super_faces import polys, NAMES as LN, R as LR

lane = polys()
mine = eng.rows()
# map my ring to the lane ring: t,x,b, params, c_k=(s_k+y_k)/2, d_k=(s_k-y_k)/2
LG = dict(zip(LN, LR.gens()))
def jet(v, k):
    return LG[v] if k == 0 else LG[f"{v}{k}"]
img = []
for n in eng.NAMES:
    if n in ("t", "x"):
        img.append(LG[n])
    elif n == "b":
        img.append(LG["b"])
    elif n in eng.PROF:
        img.append(LG[n])
    else:
        k = int(n[1:])
        s, y = jet("s", k), jet("y", k)
        img.append((s + y) * fmpq(1, 2) if n[0] == "c" else (s - y) * fmpq(1, 2))
name_map = {"C3": "C3", "L4_W11": "W11"}
for k in lane:
    mk = name_map.get(k, k)
    if mk not in mine:
        print(k, "not in mine"); continue
    P = mine[mk][0].compose(*img)
    Q = lane[k]
    # compare up to a rational multiple and a power of t
    tp = min(e[0] for e, c in P.terms()); tq = min(e[0] for e, c in Q.terms())
    (e1, c1) = next(iter(P.terms()))
    ratio = None
    # find a matching monomial shift
    shift = tp - tq
    t = LG["t"]
    if shift >= 0:
        Qs = Q * t**shift; Ps = P
    else:
        Ps = P * t**(-shift); Qs = Q
    lead = max(Ps.terms())
    co = dict(Qs.terms()).get(lead[0])
    ok = co is not None and Ps * co - Qs * lead[1] == 0
    print(k, "terms", len(list(P.terms())), len(list(Q.terms())), "t-shift", shift, "ratio", (co / lead[1]) if co else None, "EQUAL up to scalar" if ok else "DIFFER")
