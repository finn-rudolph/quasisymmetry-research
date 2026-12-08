"""M162-a referee: second implementation of q/allpos.py at numeric positions, compared with the lane's pickle.

Own code: X89's own rows (X88 referee's own.py exporter, swarm/X89/scratch/rows), chart a = 1, x = u, each row divided
by its unit t^nu c d and evaluated at a rational position (t0, c0, d0); all constants symbolic (omF = 4 + g,
lFG = (k - omF omG)/2, mFGG = b - omF lGG); series in (h, g) truncated at h <= H, g <= MG.  Pivot rows 0, 3, 6
solved by Newton in the total (h, g)-degree with the boundary Jacobian written out by hand:
   A-row [p0, 0, q0, 0, c2, 0],  B-row [p1, p0, q1, q0, c3, c2]
(p, q: x^0, x^1 coefficients of P_v, P_eta on the base curve (x, -x, x); c_n: x^n coefficient of P(x, -x, x)),
unknowns (v0, v1, e0, e1, s0, s1).  Then A_i + B_i x of every row and At_i = A_i + B_i s1/2.
Comparison: the lane's q/allpos_H{H}_G{MG}.pkl (regenerate with q/allpos.py H MG), evaluated at the same position,
must agree exactly in every row (At and B) and in the six pivot unknowns.
Usage: swarm/sw run M162 swarm/M162/review/allpos_check.py H MG t0 c0 d0
"""
import pickle
import sys
import time
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89"))
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
from generators import DEGREES, UNITS, data, own  # noqa: E402

H, MG = int(sys.argv[1]), int(sys.argv[2])
POS = [Fraction(x) for x in sys.argv[3:6]]
t0 = time.time()
PAR = ("k", "b", "hF", "hFF", "hFFF", "hFFFF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mGGG")
CTX = fmpq_mpoly_ctx.get(("h", "g") + PAR)
G = dict(zip(CTX.names(), CTX.gens()))
ZERO, ONE = CTX.constant(0), CTX.constant(1)
F = lambda x: fmpq(Fraction(x).numerator, Fraction(x).denominator)


def tr(p):
    return CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if m[0] <= H and m[1] <= MG})


img = {p: G[p] for p in own.PROF if p in G}
img["omF"] = 4 + G["g"]
img["lFG"] = (G["k"] - img["omF"] * G["omG"]) / 2
img["mFGG"] = G["b"] - img["omF"] * G["lGG"]
cache = {}


def pv(prof):
    if prof not in cache:
        v = ONE
        for p, e in zip(own.PROF, prof):
            if e:
                v = tr(v * img[p] ** e)
        cache[prof] = v
    return cache[prof]


ROWS, TOP = [], []
for i in range(24):
    acc, top = {}, {}
    for (T, C, D, a, u, v, e, *prof), co in data(i):
        hp = DEGREES[i] - (a + u + v + 2 * e)
        if hp > H:
            continue
        val = co * F(POS[0] ** (T - UNITS[i // 3]) * POS[1] ** (C - 1) * POS[2] ** (D - 1))
        term = tr(val * pv(tuple(prof)) * G["h"] ** hp)
        if term:
            acc[(u, v, e)] = acc.get((u, v, e), ZERO) + term
    for m, p in acc.items():
        c0 = dict(zip(p.monoms(), p.coeffs())).get((0,) * CTX.nvars(), fmpq(0))
        if c0:
            top[m] = c0
    ROWS.append({m: p for m, p in acc.items() if p})
    TOP.append(top)
print(f"rows at position {tuple(str(x) for x in POS)} [{time.time()-t0:.0f}s]", flush=True)


def jac_rows(i):
    top = TOP[i]
    c = [sum((x * (-1) ** m[1] for m, x in top.items() if sum(m) == n), fmpq(0)) for n in range(4)]
    assert c[0] == 0 and c[1] == 0, "base curve does not solve the top"
    pvv = [sum((x * m[1] * (-1) ** ((m[1] + 1) % 2) for m, x in top.items() if sum(m) == n + 1), fmpq(0)) for n in range(2)]
    qe = [sum((x * m[2] * (-1) ** m[1] for m, x in top.items() if sum(m) == n + 1), fmpq(0)) for n in range(2)]
    return [pvv[0], 0, qe[0], 0, c[2], 0], [pvv[1], pvv[0], qe[1], qe[0], c[3], c[2]]


PIV = (0, 3, 6)
J = fmpq_mat([r for i in PIV for r in jac_rows(i)])
Ji = J.inv()
print("boundary Jacobian det", J.det(), flush=True)


def evaluate(idx, vals):
    (v0, v1), (e0, e1), (s0, s1) = vals

    def mul(a, b):
        p, q = a
        r, s = b
        qs = tr(q * s)
        return tr(p * r + qs * s0), tr(p * s + q * r + qs * s1)
    pw = {"x": [(ONE, ZERO)], "v": [(ONE, ZERO)], "e": [(ONE, ZERO)]}
    base = {"x": (ZERO, ONE), "v": (v0, v1), "e": (e0, e1)}
    out = {}
    for i in idx:
        A = B = ZERO
        for (u, v, e), c in ROWS[i].items():
            for key, n in (("x", u), ("v", v), ("e", e)):
                while len(pw[key]) <= n:
                    pw[key].append(mul(pw[key][-1], base[key]))
            m = mul(mul(pw["x"][u], pw["v"][v]), pw["e"][e])
            A += m[0] * c
            B += m[1] * c
        out[i] = (tr(A), tr(B))
    return out


def tot(p, n):
    return CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if m[0] + m[1] == n})


flat = [ZERO, -ONE, ZERO, ONE, ZERO, ZERO]
for n in range(1, H + MG + 1):
    r = evaluate(PIV, [(flat[0], flat[1]), (flat[2], flat[3]), (flat[4], flat[5])])
    vec = []
    for i in PIV:
        for comp in (0, 1):
            p = r[i][comp]
            assert all(m[0] + m[1] >= n for m in p.monoms())
            vec.append(tot(p, n))
    for j in range(6):
        flat[j] = tr(flat[j] - sum((Ji[j, kk] * vec[kk] for kk in range(6)), ZERO))
vals = [(flat[0], flat[1]), (flat[2], flat[3]), (flat[4], flat[5])]
res = evaluate(range(24), vals)
for i in PIV:
    assert res[i] == (ZERO, ZERO), f"pivot {i} not solved"
s1 = flat[5]
mine = {i: (tr(a + b * s1 / 2), b) for i, (a, b) in res.items() if i not in PIV}
print(f"solved [{time.time()-t0:.0f}s]", flush=True)

# the lane's pickle at the same position
pk = Path(__file__).resolve().parents[1] / "q" / f"allpos_H{H}_G{MG}.pkl"
D = pickle.load(open(pk, "rb"))
names = D["names"]
ip = [names.index(x) for x in ("h", "g") + PAR]


def at_pos(d):
    out = {}
    for m, (a, b) in d.items():
        val = Fraction(a, b) * POS[0] ** (m[2] - m[5]) * POS[1] ** (m[3] - m[6]) * POS[2] ** (m[4] - m[7])
        assert m[-1] == 0
        key = tuple(m[j] for j in ip)
        out[key] = out.get(key, 0) + val
    return CTX.from_dict({k: F(v) for k, v in out.items() if v})


bad = []
for i, (a, b) in mine.items():
    if at_pos(D["At"][i]) != a:
        bad.append(("At", i))
    if at_pos(D["B"][i]) != b:
        bad.append(("B", i))
for j, p in enumerate(flat):
    if at_pos(D["vals"][j]) != p:
        bad.append(("pivot unknown", j))
nterms = sum(len(a.monoms()) + len(b.monoms()) for a, b in mine.values())
print(f"H = {H}, MG = {MG}: {len(mine)} residual rows ({nterms} terms) and 6 pivot unknowns compared with the lane's "
      f"pickle at this position; mismatches: {bad}  [{time.time()-t0:.0f}s]")
