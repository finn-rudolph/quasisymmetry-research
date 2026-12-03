"""Compare X78's irregular_jets.exact_rows (lane code: X75 alt1_faces.raw + lane Frenet env) with the referee's own
Frenet evaluation of the raw rows (frenet_leading dictionary), as differential polynomials in t,x,s,y and jets."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flint import fmpq, fmpq_mpoly_ctx
import irregular_jets as IJ
from frenet_regular import load_rows, PARAMS
from math import comb

field, lane = IJ.exact_rows(("C3", "L4_W11", "W30", "W31"))
LR, LG = IJ.R, IJ.G
names = list(IJ.NAMES)
# own engine on the same ring plus T (T^2 = t)
R = fmpq_mpoly_ctx.get(tuple(["T"] + names))
G = dict(zip(["T"] + names, R.gens()))
T = G["T"]; x = G["x"]; s = G["s"]; y = G["y"]; b = G["b"]
zero, one = R.constant(0), R.constant(1)
t2 = T**2
fld = {"T": T*(s - x), "x": G["hF"] - x**2 + 2*b*t2*y - b**2*t2**2, "s": G["s1"], "y": G["y1"]}
for k in ("s", "y"):
    for j in range(1, IJ.MAXJET):
        fld[f"{k}{j}"] = G[f"{k}{j+1}"]
order = ["T"] + names


def D(f):
    out = zero
    for k, v in fld.items():
        df = f.derivative(order.index(k))
        if df != 0:
            out += df*v
    return out


spn = b*t2 - y
val = {"K0": (1, one), "Kb0": (1, one), "u0": (-1, one), "ub0": (-1, one), "g0": (1, x + b*t2), "gb0": (1, x - b*t2)}
q, qb = (s + y)*fmpq(1, 2), (s - y)*fmpq(1, 2)
for j in range(7):
    val[f"Q{j}"], val[f"Qb{j}"] = (0, q), (0, qb)
    q, qb = D(q) + 2*spn*q, D(qb) - 2*spn*qb
for p in PARAMS:
    val[p] = (0, G[p])
rows = load_rows()


def polar(n, j, v):
    return sum(comb(j, a)*comb(n-j, v-a)*(-1)**(v-a) for a in range(max(0, v-n+j), min(j, v)+1))


combos = {"C3": [(1, "C3")], "L4_W11": [(1, "L4_W11")], "W30": [(polar(3, j, 0), f"L5_W{j}{3-j}") for j in (1, 2)],
          "W31": [(polar(3, j, 1), f"L5_W{j}{3-j}") for j in (1, 2)]}


def own(combo):
    top = max(max(sum(val[v][0]*e for v, e in m) for _, m in rows[nm]) for _, nm in combo)
    f = zero
    for k, nm in combo:
        for c, m in rows[nm]:
            w = sum(val[v][0]*e for v, e in m)
            g = R.constant(fmpq(c.numerator, c.denominator)*k)
            for v, e in m:
                g *= val[v][1]**e
            f += g*T**(top - w)
    return f


def to_t(f):
    """own polynomial in T (even powers only) -> lane ring with t=T^2; strip the lowest common T power."""
    d = f.to_dict()
    mn = min(e[0] for e in d)
    out = {}
    for e, c in d.items():
        k = e[0] - mn
        assert k % 2 == 0
        ee = list(e[1:])
        ee[0] += k//2
        out[tuple(ee)] = out.get(tuple(ee), 0) + c
    return LR.from_dict(out), mn


for (nm, combo), lf in zip(combos.items(), lane):
    o = own(combo)
    ot, mn = to_t(o)
    print(nm, "own lowest T power", mn, "equal to lane:", ot == lf, "| own-lane terms:", len(ot - lf), flush=True)
