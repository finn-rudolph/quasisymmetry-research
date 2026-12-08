"""M162-a: the residual layers at q at ALL positions (t, c, d symbolic), as power series in h and g.
Chart a = 1, x = u.  Unknowns v = v0 + v1 x, eta = e0 + e1 x, x^2 = s0 + s1 x, each a series in (h, g); base point at
h = g = 0: v = -x, eta = x, x^2 = 0.  Newton by total (h, g)-degree with the numeric Jacobian of the pivot rows 0, 3, 6
at the base point (rows divided by their position unit t^nu c d; the top is then position- and profile-free at g = 0).
Rows: the X89 referee's export (indep_rows.py).  Exact over Q; t, c, d Laurent.
Output: for every row the centred x-constant part At = A + B s1/2 and the x-part B, coefficient of h^n g^m, in Taylor
variables (H3 = h_FGG, W2 = w_GG/w0, W3 = w_GGG/w0, B3 = w_FGG/w0; h_FG = hF omG, w_G = omG).
Usage: swarm/sw run M162 swarm/M162/q/allpos.py H MG     (h-order H, g-order MG; MG = 0 means g = 0)
"""
import pickle
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
from indep_rows import rows as export  # noqa: E402
from indep_checks import DEG, NU, PROF  # noqa: E402

H = int(sys.argv[1]) if len(sys.argv) > 1 else 2
MG = int(sys.argv[2]) if len(sys.argv) > 2 else 0
PAR = ("k", "b", "hF", "hFF", "hFFF", "hFFFF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mGGG")
NAMES = ("h", "g", "t", "c", "d", "ti", "ci", "di") + PAR + ("y",)
CTX = fmpq_mpoly_ctx.get(NAMES)
GEN = dict(zip(NAMES, CTX.gens()))
ZERO, ONE = CTX.constant(0), CTX.constant(1)
t0 = time.time()


def norm(p):
    """Laurent normalisation t*ti = 1 etc., and truncation h <= H, g <= MG."""
    out = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        if m[0] > H or m[1] > MG or m[-1] > 1:
            continue
        m = list(m)
        for a, b in ((2, 5), (3, 6), (4, 7)):
            q = min(m[a], m[b])
            m[a] -= q
            m[b] -= q
        m = tuple(m)
        out[m] = out.get(m, 0) + c
    return CTX.from_dict({m: c for m, c in out.items() if c})


def mono(et, ec, ed):
    ex = [0] * len(NAMES)
    for a, b, e in ((2, 5, et), (3, 6, ec), (4, 7, ed)):
        ex[a if e >= 0 else b] = abs(e)
    return CTX.from_dict({tuple(ex): fmpq(1)})


# profile images: omF = 4 + g, lFG = (k - omF omG)/2, mFGG = b - omF lGG
img = {p: GEN[p] for p in PROF if p in GEN}
img["omF"] = 4 + GEN["g"]
img["lFG"] = (GEN["k"] - img["omF"] * GEN["omG"]) * fmpq(1, 2)
img["mFGG"] = GEN["b"] - img["omF"] * GEN["lGG"]
cache = {}


def pval(prof):
    if prof not in cache:
        v = ONE
        for p, e in zip(PROF, prof):
            if e:
                v *= img[p] ** e
        cache[prof] = norm(v)
    return cache[prof]


R = export(None, log=lambda s: None)
ROWS = []
for i, row in enumerate(R):
    acc = {}
    for (T, C, Dd, a, u, v, e, *prof), co in row.items():
        hp = DEG[i] - (a + u + v + 2 * e)
        assert hp >= 0
        if hp > H:
            continue
        term = norm(co * pval(tuple(prof)) * mono(T - NU[i // 3], C - 1, Dd - 1) * GEN["h"] ** hp)
        if term:
            acc[(u, v, e)] = acc.get((u, v, e), ZERO) + term
    ROWS.append({m: p for m, p in acc.items() if p})
print(f"rows built (H = {H}, MG = {MG}) [{time.time()-t0:.0f}s]", flush=True)


def evaluate(rows_idx, vals):
    (v0, v1), (e0, e1), (s0, s1) = vals

    def mul(a, b):
        p, q = a
        r, s = b
        qs = norm(q * s)
        return norm(p * r + qs * s0), norm(p * s + q * r + qs * s1)
    out = {}
    pw = {"x": [(ONE, ZERO)], "v": [(ONE, ZERO)], "e": [(ONE, ZERO)]}
    base = {"x": (ZERO, ONE), "v": (v0, v1), "e": (e0, e1)}
    for i in rows_idx:
        A = B = ZERO
        for (u, v, e), c in ROWS[i].items():
            for key, n in (("x", u), ("v", v), ("e", e)):
                while len(pw[key]) <= n:
                    pw[key].append(mul(pw[key][-1], base[key]))
            m = mul(mul(pw["x"][u], pw["v"][v]), pw["e"][e])
            A += m[0] * c
            B += m[1] * c
        out[i] = (norm(A), norm(B))
    return out


def degpart(p, n):
    return CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if m[0] + m[1] == n})


PIV = (0, 3, 6)
base = [ZERO, -ONE, ZERO, ONE, ZERO, ZERO]
Y = GEN["y"]


def h0g0(p, ydeg):
    d = {m: c for m, c in zip(p.monoms(), p.coeffs()) if m[0] == 0 and m[1] == 0 and m[-1] == ydeg}
    for m in d:
        assert not any(m[2:-1]), f"base part not position/profile-free: {m}"
    return sum(d.values(), fmpq(0))


r0 = evaluate(PIV, [(base[0], base[1]), (base[2], base[3]), (base[4], base[5])])
for i in PIV:
    assert h0g0(r0[i][0], 0) == 0 and h0g0(r0[i][1], 0) == 0, "base point does not solve the pivots"
# Jacobian at the base point: dual number y (y^2 = 0 in norm)
Jm = [[fmpq(0)] * 6 for _ in range(6)]
for kk in range(6):
    b = list(base)
    b[kk] = b[kk] + Y
    r = evaluate(PIV, [(b[0], b[1]), (b[2], b[3]), (b[4], b[5])])
    for row, (i, comp) in enumerate((i, comp) for i in PIV for comp in (0, 1)):
        Jm[row][kk] = h0g0(r[i][comp], 1)
Jmat = fmpq_mat(Jm)
assert Jmat.det() != 0
Ji = Jmat.inv()
print(f"Jacobian det {Jmat.det()} [{time.time()-t0:.0f}s]", flush=True)
flat = list(base)
for n in range(1, H + MG + 1):
    r = evaluate(PIV, [(flat[0], flat[1]), (flat[2], flat[3]), (flat[4], flat[5])])
    vec = []
    for i in PIV:
        for comp in (0, 1):
            p = r[i][comp]
            for m in p.monoms():
                assert m[0] + m[1] >= n, (n, i, comp, m)
            vec.append(degpart(p, n))
    for j in range(6):
        flat[j] = norm(flat[j] - sum((Ji[j, kk] * vec[kk] for kk in range(6)), ZERO))
    print(f"Newton degree {n} done [{time.time()-t0:.0f}s]", flush=True)
vals = [(flat[0], flat[1]), (flat[2], flat[3]), (flat[4], flat[5])]
res = evaluate(range(24), vals)
for i in PIV:
    assert res[i] == (ZERO, ZERO), f"pivot row {i} not solved"
s1 = flat[5]
At = {i: norm(a + b * s1 * fmpq(1, 2)) for i, (a, b) in res.items() if i not in PIV}
Bx = {i: b for i, (a, b) in res.items() if i not in PIV}
out = Path(__file__).with_name(f"allpos_H{H}_G{MG}.pkl")


def dump(p):
    return {tuple(int(x) for x in m): (int(c.p), int(c.q)) for m, c in zip(p.monoms(), p.coeffs())}


with open(out, "wb") as f:
    pickle.dump({"names": NAMES, "vals": [dump(p) for p in flat],
                 "At": {i: dump(p) for i, p in At.items()}, "B": {i: dump(p) for i, p in Bx.items()}}, f)
print(f"saved {out.name} [{time.time()-t0:.0f}s]", flush=True)
