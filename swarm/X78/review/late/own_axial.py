"""Late X78 referee: own (n, L) expansion for irregular_position.md, "An unbounded center with maximal pole order", 0<p<1.

n = 1/x, L = t x (both in the maximal ideal), E = n D, z = E y, A = E s, B = E z (unknown series in n, L with
coefficients polynomial in s, y, z, b and the profiles). Own derivation of the substitution:
  Dn = -n^2 Dx = 1 - hF n^2 - 2 b y n^3 L + b^2 n^4 L^2           (Dx = hF - x^2 + 2 b t y - b^2 t^2, t = n L)
  E(n^i L^j) = n^i L^j ((i - j) Dn + j (2 n s - 2))              (E log n = Dn, E log t = n Dt/t = 2 n s - 2)
  D^k s = n^-k Zs_k, D^k y = n^-k Zy_k, Zs_1 = A, Zy_1 = z, Z_{k+1} = (E - k Dn) Z_k.
Rows: own_frenet (raw rows only). C, W normalized; P = W31 - D C + 2(s + x) C. Solve n C = 0, n^2 W = 0 for A, B by
fixed-point iteration on the total degree; then expand n^3 P.
Usage: own_axial.py [N] [--omF-symbolic]
"""
import sys
import time
from collections import defaultdict
from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx
from own_core import PARAMS
from own_frenet import TNAMES, build, tfield, Dt_ring

N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 2
SYM = "--omF-symbolic" in sys.argv
t0 = time.time()
Rt, rows = build()
rows = {nm: f for nm, f, _ in rows}
G, fld = tfield(Rt)
C3, W, W31 = rows["C3"], rows["L4_W11"], rows["W31"]
P = W31 - Dt_ring(Rt, fld, C3) + 2*(G["s"] + G["x"])*C3

KN = ["s", "y", "z", "b"] + PARAMS
K = fmpq_mpoly_ctx.get(tuple(KN))
KG = dict(zip(KN, K.gens()))
s, y, z, b, h = KG["s"], KG["y"], KG["z"], KG["b"], KG["hF"]
zero, one = K.constant(0), K.constant(1)
o_val = KG["omF"] if SYM else K.constant(4)
iS, iY, iZ = KN.index("s"), KN.index("y"), KN.index("z")


def ok(i, j):
    return i >= 0 and j >= 0 and i + j <= N


def add(*fs):
    out = defaultdict(lambda: zero)
    for f in fs:
        for p_, v in f.items():
            out[p_] += v
    return {p_: v for p_, v in out.items() if v != 0}


def mul(f, g):
    out = defaultdict(lambda: zero)
    for (i, j), a in f.items():
        for (k, l), c in g.items():
            if ok(i + k, j + l):
                out[i + k, j + l] += a*c
    return {p_: v for p_, v in out.items() if v != 0}


def scal(f, c):
    return {p_: v*c for p_, v in f.items() if v*c != 0}


Dn = {(0, 0): one, (2, 0): -h, (3, 1): -2*b*y, (4, 2): b*b}
Dn = {k: v for k, v in Dn.items() if ok(*k)}


def E(f, A, B):
    out = []
    for (i, j), v in f.items():
        mono = {(i, j): v}
        if i - j:
            out.append(scal(mul(Dn, mono), K.constant(i - j)))
        if j:
            out.append({k: c for k, c in {(i, j): -2*j*v, (i + 1, j): 2*j*s*v}.items() if ok(*k)})
        for idx, img in ((iS, A), (iY, {(0, 0): z}), (iZ, B)):
            dv = v.derivative(idx)
            if dv != 0:
                out.append(mul(img, {(i, j): dv}))
    return add(*out)


def to_series(row, offset, A, B):
    """n^offset * row with x = 1/n, t = n L and the scaled jets."""
    Zs, Zy = {1: A}, {1: {(0, 0): z}}
    for k in range(1, 8):
        Zs[k + 1] = add(E(Zs[k], A, B), scal(mul(Dn, Zs[k]), K.constant(-k)))
        Zy[k + 1] = add(E(Zy[k], A, B), scal(mul(Dn, Zy[k]), K.constant(-k)))

    @lru_cache(None)
    def prod(fac):
        if not fac:
            return {(0, 0): one}
        nm = fac[0]
        return mul((Zs if nm[0] == "s" else Zy)[int(nm[1:])], prod(fac[1:]))
    groups = defaultdict(lambda: zero)
    for e, co in row.to_dict().items():
        e = [int(v) for v in e]
        tk, xe = e[0], e[1]
        J = 0
        fac = []
        m = K.constant(co)
        for nm, k in zip(TNAMES[2:], e[2:]):
            if not k:
                continue
            if nm[0] in "sy" and nm[1:].isdigit():
                fac += [nm]*k
                J += int(nm[1:])*k
            elif nm == "omF":
                m *= o_val**k
            else:
                m *= KG[nm]**k
        groups[(tk - xe - J + offset, tk, tuple(sorted(fac)))] += m
    out = defaultdict(lambda: zero)
    neg = {}
    for (ni, lj, fac), m in groups.items():
        if m == 0:
            continue
        if ni < 0:
            neg[(ni, lj, fac)] = m
            continue
        for (i, j), v in prod(fac).items():
            if ok(ni + i, lj + j):
                out[ni + i, lj + j] += m*v
    return {p_: v for p_, v in out.items() if v != 0}, neg


# o symbolic: the negative powers of n in n C (the lane: only (4 - omF) x^2, i.e. (4 - omF)/n)
if SYM:
    _, neg = to_series(C3, 1, {}, {})
    print("n C, negative n-powers with omF symbolic:", {k: str(v) for k, v in neg.items()}, flush=True)
    sys.exit(0)

A, B = {}, {}
for it in range(N + 4):
    c1, n1 = to_series(C3, 1, A, B)
    w1, n2 = to_series(W, 2, A, B)
    assert not n1 and not n2, (n1, n2)
    if it == 0:
        print("at n = L = 0, before solving: n C =", c1.get((0, 0)), "| n^2 W =", w1.get((0, 0)), flush=True)
    if not c1 and not w1:
        break
    A = add(A, c1)
    B = add(B, scal(w1, fmpq(1, 2)))
assert not c1 and not w1, "no convergence"
print("solved in", it, "iterations; A00 =", A.get((0, 0)), "; B00 =", B.get((0, 0)), flush=True)
# the diagonal: a perturbation of A (B) at a monomial of total degree k changes n C (n^2 W) at degree k by -1 (-2)
# times it, and nothing below degree k (so the solution is unique, degree by degree)
for k in range(N + 1):
    for key in [(i, k - i) for i in range(k + 1)]:
        dA = {key: s*y}
        c2, _ = to_series(C3, 1, add(A, dA), B)
        w2, _ = to_series(W, 2, add(A, dA), B)
        assert all(sum(q) >= k for q in [*c2, *w2]) and c2.get(key) == -s*y and not w2.get(key), (key, c2, w2)
        c3_, _ = to_series(C3, 1, A, add(B, dA))
        w3, _ = to_series(W, 2, A, add(B, dA))
        assert all(sum(q) >= k for q in [*c3_, *w3]) and w3.get(key) == -2*s*y and not c3_.get(key), (key, c3_, w3)
print("diagonal: n C = -A + (higher), n^2 W = -2B + (higher), checked through total degree", N, flush=True)
pp, n3 = to_series(P, 3, A, B)
assert not n3, n3
for key in sorted(pp, key=lambda k: (sum(k), k)):
    if sum(key) <= min(N, 1):
        print("n^3 P", key, pp[key], flush=True)
print("constant term of n^3 P:", pp.get((0, 0), 0))
hg = h*KG["omG"]
assert (0, 0) not in pp and pp[(1, 0)] == -8*s - 6*hg and pp[(0, 1)] == -720*s - 480*hg
print("lane's n^3 P = (-8s - 6 hF omG) n + (-720 s - 480 hF omG) L + O(2): confirmed")
print("time", round(time.time() - t0, 1), "s")
