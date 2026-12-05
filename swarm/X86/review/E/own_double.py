"""Fork E: equal.md double direction (and X84's weight-four identity) on the own physical rows, flint version,
at fixed rational positions (c, d) from the command line, all profiles symbolic, omF = 4 (so F = 0).

Weights (v, z, A, T) = (1, 1, 2, 4) via a grading parameter u: v = 16U - 2 -> u v, z -> u z, A -> u^2 A,
T -> u^4 T; V = 1/8 + w with w solved from W30 (n = 16UV - U - V since F = 0).
Rows checked on that graph through weight 4: J = 3 E H30reg + W31 (physical E), W31, H30reg.
Lane/X84 (frozen J = physical J - 24 (T(c+d) - A) H30reg, the difference has weight >= 5):
J has nothing below weight 4 and its weight-4 part is -64 A z^2.
"""
import pickle
import sys
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
import sympy as sp

HERE = Path(__file__).resolve().parent
data = pickle.loads((HERE / "own_rows.pkl").read_bytes())
NAMES = data["names"]
CV, DV = Fraction(sys.argv[1]), Fraction(sys.argv[2])
ORDER = 4
PROF = [k for k in NAMES if k not in ("c", "ic", "d", "id", "n", "z", "A", "T", "U", "V", "D2s", "C3s", "omF")]
RN = ["u", "v", "z", "A", "T"] + PROF
ctx = fmpq_mpoly_ctx.get(tuple(RN))
g = dict(zip(RN, ctx.gens()))
ui = RN.index("u")
spec = {"c": CV, "ic": 1 / CV, "d": DV, "id": 1 / DV, "omF": Fraction(4)}


def tr(f):
    return ctx.from_dict({e: c for e, c in f.terms() if e[ui] <= ORDER})


def mul(a, b):
    return tr(a * b)


def load(key):
    out = {}
    for e, (p, q) in data["rows"][key]:
        dd = dict(zip(NAMES, e))
        co = fmpq(p, q)
        for k, val in spec.items():
            co *= fmpq(val.numerator, val.denominator) ** dd[k]
        mon = tuple(dd[k] for k in ("n", "z", "A", "T", "U", "V"))
        pe = [0] * len(RN)
        for k in PROF:
            pe[RN.index(k)] = dd[k]
        out.setdefault(mon, {})
        out[mon][tuple(pe)] = out[mon].get(tuple(pe), fmpq(0)) + co
    return {m: ctx.from_dict({k: x for k, x in dd.items() if x != 0}) for m, dd in out.items()}


ROWS = {k: load(k) for k in ("W30", "W31", "H30", "J")}
u = g["u"]
one = ctx.constant(1)
Ug = tr(fmpq(1, 8) + u * g["v"] / 16)
zs, As, Ts = u * g["z"], u**2 * g["A"], u**4 * g["T"]


def powers(base, top):
    out = [one]
    for _ in range(top):
        out.append(mul(out[-1], base))
    return out


def evaluate(key, wser):
    Vg = tr(fmpq(1, 8) + wser)
    ng = tr(16 * mul(Ug, Vg) - Ug - Vg)
    rowd = ROWS[key]
    mx = [max(m[i] for m in rowd) for i in range(6)]
    P = [powers(x, mx[i]) for i, x in enumerate((ng, zs, As, Ts, Ug, Vg))]
    tot = ctx.constant(0)
    for m, co in rowd.items():
        t = co
        for i in range(6):
            if m[i]:
                t = mul(t, P[i][m[i]])
                if t == 0:
                    break
        tot += t
    return tr(tot)


def ucoef(f, k):
    return ctx.from_dict({tuple(0 if i == ui else x for i, x in enumerate(e)): c for e, c in f.terms() if e[ui] == k})


cq, dq = fmpq(CV.numerator, CV.denominator), fmpq(DV.numerator, DV.denominator)
piv = -(cq - dq) * (cq + dq) / (128 * cq**3 * dq**2)   # dn/dw = 16U - 1 = 1 at the equal rate
wser = ctx.constant(0)
for k in range(0, ORDER + 1):
    W = evaluate("W30", wser)
    for j in range(k):
        assert ucoef(W, j) == 0, ("W30 residual", k, j)
    ck = ucoef(W, k)
    if ck != 0:
        wser = tr(wser - ck * u**k * (1 / piv))
W = evaluate("W30", wser)
assert all(ucoef(W, j) == 0 for j in range(ORDER + 1)), "W30 not solved"
S = {k: sp.Symbol(k) for k in RN}
sy = lambda f: sp.factor(sp.sympify(str(f).replace("^", "**"), locals=S))
print(f"positions c = {CV}, d = {DV}, omF = 4; w series solved through weight {ORDER}", flush=True)
for key in ("J", "W31", "H30"):
    f = evaluate(key, wser)
    print(key, "weights 0..4:", [str(sy(ucoef(f, j))) for j in range(ORDER + 1)], flush=True)
print("complete")
