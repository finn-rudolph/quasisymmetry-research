"""Fork E: the m = 1/3 tie (lower.md, 'The remaining tie') on the own physical rows (own_rows.pkl), at fixed
rational positions (c, d) given on the command line, all profiles symbolic.

Weights: A = y u^4, T = y u^6, z = Z u^3, 16U - 2 = u R, F = (4 - omF) A^2/T = (4 - omF) y u^2,
V = (U - F + n)/(16U - 1) (the definition of n), n solved from W30 as a series in u.
Checks: W31's u^5 coefficient is a unit times G = -8R^2 Z - 5 R y + 256 Z (o - 4) y;
the lane's combination  rhat H41 - [ (c(5 hN + 3 rhat) - d(5 rhat^2 + 3 rhat))/(128 c d) + u^3 Z (c+d)^2/(c d) ] W31
(rhat = 1 + uR, hN = 1 - 16F + 16n) vanishes through u^8 identically and its u^9 coefficient becomes 8 Z^3 (c+d)/(5cd)
after R = qZ, y = -64 Z^2/5, o = 4 - 5 q (q - 8)/2048.  Also H42 analogously (lane: -8 Z^3 (c - d)/(5cd)).
Rows are identical in the frozen and physical charts (no derivative is taken here).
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
ORDER = 9
PROF = [k for k in NAMES if k not in ("c", "ic", "d", "id", "n", "z", "A", "T", "U", "V", "D2s", "C3s")]
RN = ["u", "R", "Z", "y"] + PROF
ctx = fmpq_mpoly_ctx.get(tuple(RN))
g = dict(zip(RN, ctx.gens()))
ui = RN.index("u")
spec = {"c": CV, "ic": 1 / CV, "d": DV, "id": 1 / DV}


def tr(f):
    return ctx.from_dict({e: c for e, c in f.terms() if e[ui] <= ORDER})


def mul(a, b):
    return tr(a * b)


def load(key):
    """{(i,j,a,t,eU,eV): polynomial in profiles} with positions specialized"""
    out = {}
    for e, (p, q) in data["rows"][key]:
        dd = dict(zip(NAMES, e))
        co = fmpq(p, q)
        for k, v in spec.items():
            co *= fmpq(v.numerator, v.denominator) ** dd[k]
        mon = tuple(dd[k] for k in ("n", "z", "A", "T", "U", "V"))
        pe = [0] * len(RN)
        for k in PROF:
            pe[RN.index(k)] = dd[k]
        out.setdefault(mon, {})
        out[mon][tuple(pe)] = out[mon].get(tuple(pe), fmpq(0)) + co
    return {m: ctx.from_dict({k: v for k, v in d.items() if v != 0}) for m, d in out.items()}


ROWS = {k: load(k) for k in ("W30", "W31", "H41", "H42")}
u, R, Z, y, o = g["u"], g["R"], g["Z"], g["y"], g["omF"]
one = ctx.constant(1)
Ug = tr(fmpq(1, 8) + u * R / 16)
Fg = tr((4 - o) * y * u**2)
rhat = tr(1 + u * R)
inv = ctx.constant(0)
term = one
for k in range(ORDER + 1):
    inv += term
    term = mul(term, -u * R)
zs, As, Ts = Z * u**3, y * u**4, y * u**6


def powers(base, top):
    out = [one]
    for _ in range(top):
        out.append(mul(out[-1], base))
    return out


def evaluate(key, nser):
    Vg = mul(tr(Ug - Fg + nser), inv)
    rowd = ROWS[key]
    mx = [max(m[i] for m in rowd) for i in range(6)]
    P = [powers(x, mx[i]) for i, x in enumerate((nser, zs, As, Ts, Ug, Vg))]
    tot = ctx.constant(0)
    for m, co in rowd.items():
        w = 3 * (m[0] + m[1]) + 4 * m[2] + 6 * m[3]
        if w > ORDER:
            continue
        t = co
        for i in range(6):
            if m[i]:
                t = mul(t, P[i][m[i]])
        tot += t
    return tr(tot)


def ucoef(f, k):
    return ctx.from_dict({tuple(0 if i == ui else x for i, x in enumerate(e)): c for e, c in f.terms() if e[ui] == k})


nser = ctx.constant(0)
cq, dq = fmpq(CV.numerator, CV.denominator), fmpq(DV.numerator, DV.denominator)
piv = -(cq - dq) * (cq + dq) / (128 * cq**3 * dq**2)   # own_coeffs.txt: W30 n-pivot at the equal rate
print("W30 n-pivot at the equal rate (own_coeffs):", piv, flush=True)
for k in range(1, ORDER + 1):
    W = evaluate("W30", nser)
    for j in range(k):
        assert ucoef(W, j) == 0, ("W30 residual below", k, j)
    ck = ucoef(W, k)
    if ck != 0:
        nser = tr(nser - ck * u**k * (1 / piv))
W = evaluate("W30", nser)
assert all(ucoef(W, j) == 0 for j in range(ORDER + 1))
print("n series lowest order:", min((e[ui] for e, c in nser.terms()), default=None), flush=True)
W31 = evaluate("W31", nser)
S = {k: sp.Symbol(k) for k in RN}
sy = lambda f: sp.factor(sp.sympify(str(f).replace("^", "**"), locals=S))
for j in range(6):
    cj = ucoef(W31, j)
    if cj != 0:
        print("W31 first nonzero u-order", j, ":", sy(cj), flush=True)
        break
hN = tr(1 - 16 * Fg + 16 * nser)
cc, dd = fmpq(CV.numerator, CV.denominator), fmpq(DV.numerator, DV.denominator)
ca = tr(cc * (5 * hN + 3 * rhat))
da = tr(dd * (5 * mul(rhat, rhat) + 3 * rhat))
q_, Zs, ys, os_ = sp.symbols("q Z y omF")
subs = {S["R"]: q_ * Zs, S["y"]: -64 * Zs**2 / 5, S["omF"]: 4 - 5 * q_ * (q_ - 8) / 2048}
for key, sign, lane in (("H41", -1, "8 Z^3 (c+d)/(5cd)"), ("H42", 1, "-8 Z^3 (c-d)/(5cd)")):
    H = evaluate(key, nser)
    # lane: H41: rhat H41 - (ca - da)/(128cd) W31 - u^3 Z (c+d)^2/(cd) W31
    #       H42: rhat H42 + (ca + da)/(128cd) W31 - u^3 Z (c-d)(c+d)/(cd) W31 ... (tie_next initial factors)
    if key == "H41":
        comb = tr(mul(rhat, H) - mul(tr((ca - da) * (1 / (128 * cc * dd))), W31) - mul(Z * u**3 * ((cc + dd)**2 / (cc * dd)), W31))
    else:
        comb = tr(mul(rhat, H) + mul(tr((ca + da) * (1 / (128 * cc * dd))), W31) + mul(Z * u**3 * ((cc - dd) * (cc + dd) / (cc * dd)), W31))
    nz = [j for j in range(ORDER + 1) if ucoef(comb, j) != 0]
    print(key, "combination: nonzero u-orders", nz, flush=True)
    if nz and nz[0] == 9:
        c9 = sy(ucoef(comb, 9))
        print(key, "u^9 coefficient on the tie:", sp.factor(c9.subs(subs, simultaneous=True)),
              " lane formula at these positions:", lane, flush=True)
print("complete")
