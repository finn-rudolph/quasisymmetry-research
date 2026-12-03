"""Referee: initial faces at X75's hF=0 corner r=1/4, q=1/2 (and sample decay orders), in the referee's own engine.

Frame and jets as in alt1_frenet.py (symmetric Frenet frame K = Kb = k^(1/2), s = k^(-1/4), D = -(ell/4) s d/ds).
Data: x = s (X + x1 s + ... + xN s^N), ell = s (L + l1 s + ...), all corrections symbolic, beta = 1, hF = 0,
and z := s^-4 (D x + x^2), so the level-2 slope equation D x = -x^2 + beta z/k holds identically and
z = s^-2 (X(X - L/4) + ...): the corner q = 1/2 with Z = X(X - L/4).

In this symmetric frame the lane's section rows (K = 1, alt1_zero_slow.rows_and_limits) become, up to powers of k:
C = C3, W = W11, P = W12 + W21, N = W12 - W21, H = H03, Hb = H30, J = H04, Jb = H40, and the binary-form
contractions Hn_p = sum_j [y^p](1+y)^j (1-y)^(n-j) H_{j,n-j} with no k-shifts (the lane's factor k^-j is the
change of section). For every series the script finds the first coefficient that is not identically zero and checks
that it contains no correction symbol: that coefficient is then the initial face at the limits (within the Puiseux
ansatz in integer steps of s). The faces, with the guard ib X (4X - L) = 1 (X != 0, Z != 0), go to Singular over Q
(std, then lift and multiply back).

    swarm/sw run X75 swarm/X75/review/alt1_corner_faces.py [--N 12] [--hzero] [--compare]
    swarm/sw run X75 swarm/X75/review/alt1_corner_faces.py --d D --p P --guard XLV --all --hzero   (r = P/(2D))
--hzero sets hFF = hFFF = hFFFF = 0 as the lane does at this corner; without it they stay free.
--compare repeats the lane's two profile solves (lFF from W, mFFF from P) on the referee's faces, writes them in
U = X^4, R = L/X and compares each with the corresponding "fixed" line of the lane's alt1_zero_corner.txt.
"""
import argparse
import sys
import time
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bishop_series import CONSTS, Series, evaluate, load_rows  # noqa: E402
from pole_bishop import unit_test  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--N", type=int, default=12)
ap.add_argument("--hzero", action="store_true")
ap.add_argument("--compare", action="store_true")
ap.add_argument("--timeout", type=int, default=900)
ap.add_argument("--d", type=int, default=2, help="s = t^(1/d) = k^(-1/(2d))")
ap.add_argument("--p", type=int, default=1, help="x, ell = O(s^p): decay order r = p/(2d)")
ap.add_argument("--guard", choices=("XZ", "X", "L", "XLV"), default="XZ",
                help="XZ: X (4X-L) != 0 (the corner); XLV: X L V != 0 with V = X(X - rL)")
ap.add_argument("--all", action="store_true",
                help="use every correction-free coefficient before the first one with a correction symbol")
a = ap.parse_args()
t0 = time.time()
N = a.N
corr = [f"x{i}" for i in range(1, N + 1)] + [f"l{i}" for i in range(1, N + 1)]
names = CONSTS + ["X", "L", "ib"] + corr
R = fmpq_mpoly_ctx.get(tuple(names))
G = dict(zip(names, R.gens()))
corr_idx = [names.index(c) for c in corr]


def C(v):
    v = Fraction(v)
    return R.constant(fmpq(v.numerator, v.denominator))


def mono(p):
    return Series(p, [C(1)] + [C(0)] * N)


d, pp = a.d, a.p
r = Fraction(pp, 2 * d)
x = Series(pp, [G["X"]] + [G[f"x{i}"] for i in range(1, N + 1)])
ell = Series(pp, [G["L"]] + [G[f"l{i}"] for i in range(1, N + 1)])


def D(f):
    return ell * Series(f.val, [(f.val + i) * c for i, c in enumerate(f.c)]) * C(Fraction(-1, 2 * d))


t, t2, kappa = mono(d), mono(2 * d), mono(-d)
z = mono(-2 * d) * (D(x) + x * x)
assert z.val == 2 * pp - 2 * d and z.c[0] == G["X"] ** 2 - G["L"] * G["X"] * C(r)
print(f"r = {r}: x, ell ~ k^-{r}, z = O(k^{1 - 2 * r}) with leading V = X(X - {r} L)", flush=True)
sp = (t2 - z) * C(Fraction(1, 2))
A, B = x + t2, x - t2
base = {"K0": kappa, "Kb0": kappa, "u0": t, "ub0": t, "g0": A * kappa, "gb0": B * kappa}
q = (A - ell * C(Fraction(1, 2)) - sp) * C(Fraction(1, 2))
qb = (B - ell * C(Fraction(1, 2)) + sp) * C(Fraction(1, 2))
for j in range(8):
    base[f"Q{j}"], base[f"Qb{j}"] = q, qb
    q = D(q) + sp * q * C(2)
    qb = D(qb) - sp * qb * C(2)
for c in CONSTS:
    base[c] = G[c]
base["hF"] = C(0)
if a.hzero:
    for c in ("hFF", "hFFF", "hFFFF"):
        base[c] = C(0)
rows = load_rows()
cache = {}
S = {}
for name in rows:
    S[name] = evaluate(rows[name], base, cache, conv=lambda f: C(f))
print(f"rows evaluated N={N} {time.time()-t0:.1f}s", flush=True)
S["P"] = S["L5_W12"] + S["L5_W21"]
S["N"] = S["L5_W12"] - S["L5_W21"]
for n in (3, 4):
    hs = [S[f"L{n+1}_H{j}{n-j}"] for j in range(n + 1)]
    for p in range(n + 1):
        acc = None
        for j in range(n + 1):
            from math import comb
            m = sum(comb(j, b) * comb(n - j, p - b) * (-1) ** (p - b) for b in range(max(0, p - (n - j)), min(p, j) + 1))
            if m:
                term = hs[j] * C(m)
                acc = term if acc is None else acc + term
        S[f"H{n}_{p}"] = acc
LANE = {"C3": "C", "L4_W11": "W", "P": "P", "N": "N", "L4_H03": "H", "L4_H30": "Hb", "L5_H04": "J", "L5_H40": "Jb"}
LANE.update({f"H{n}_{p}": f"H{n}_{p}" for n in (3, 4) for p in range(n + 1)})
faces = {}
for name, s in S.items():
    nominal = s.val
    for k in range(s.val, s.prec + 1):
        e = s.coeff(k)
        if e == 0:
            continue
        degs = e.degrees()
        free = all(degs[i] == 0 for i in corr_idx)
        print(f"{name:8s} nominal s^{nominal} first nonzero s^{k} (relative {k-nominal}) terms {len(e)} "
              f"correction-free {free}", flush=True)
        if not free:
            break
        faces.setdefault(name, []).append(e)
        if not a.all:
            break
    else:
        print(f"{name:8s} nominal s^{nominal}: zero through s^{s.prec} (raise N)", flush=True)
V = G["X"] * (G["X"] - C(r) * G["L"])
guard = G["ib"] * {"XZ": G["X"] * (4 * G["X"] - G["L"]), "X": G["X"], "L": G["L"],
                   "XLV": G["X"] * G["L"] * V}[a.guard] - 1
eqs = [(f"{n}[{i}]", f) for n, fs in faces.items() if n in LANE for i, f in enumerate(fs)] + [("guard", guard)]
print("equations per series", {n: len(fs) for n, fs in faces.items() if n in LANE}, flush=True)
print("faces used", [n for n, _ in eqs], flush=True)
unit_test(f"faces r={r} guard={a.guard} hzero={a.hzero} all={a.all}", R, eqs, a.timeout, 0)

if a.compare:
    import sympy as sy
    syms = {n: sy.Symbol(n) for n in names}
    Rs, Us = sy.symbols("R U")
    lane = {}
    for line in (HERE.parent / "alt1_zero_corner.txt").read_text().splitlines():
        parts = line.split(" fixed ", 1)
        if len(parts) == 2:
            lane[parts[0]] = sy.sympify(parts[1], locals={"omF": syms["omF"], "R": Rs, "U": Us})
    eq = {}
    assert (d, pp) == (2, 1) and not a.all, "the comparison is for the corner, first faces only"
    for name, fs in faces.items():
        f = fs[0]
        if name not in LANE:
            continue
        ex = sy.sympify(str(f).replace("^", "**"), locals=syms).subs(syms["L"], Rs * syms["X"])
        poly = sy.Poly(sy.expand(ex), syms["X"])
        res = min(m[0] for m in poly.monoms()) % 4
        assert all((m[0] - res) % 4 == 0 for m in poly.monoms()), name
        eq[LANE[name]] = sum(c * Us ** ((m[0] - res) // 4) for m, c in zip(poly.monoms(), poly.coeffs()))
    fix = {}
    for n, var in (("W", syms["lFF"]), ("P", syms["mFFF"])):
        f = sy.expand(eq[n].subs(fix))
        slope = f.diff(var)
        assert slope != 0 and not slope.free_symbols, (n, slope)
        fix[var] = sy.cancel(var - f / slope)
    for n in sorted(eq):
        out = sy.cancel(eq[n].subs(fix, simultaneous=True))
        if n not in lane:
            print(f"compare {n:6s}: lane prints no fixed line; referee's is {'zero' if out == 0 else 'nonzero'}")
            continue
        ratio = sy.factor(sy.cancel(out / lane[n]))
        print(f"compare {n:6s}: referee/lane = {ratio}", flush=True)
print(f"total {time.time()-t0:.1f}s")
