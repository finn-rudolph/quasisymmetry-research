"""Referee check of the collision definitions of QS/Defs/TStarGradings.lean (liftedRow, firstLayer,
IsPivotCorrection, centeredLayer, lineLayer) against the numbers of QS.CollisionFirstLayer and
QS.CollisionBoundaryOrders, on the frozen M146 rows (laurent.py), in exact arithmetic.

The Lean objects are rebuilt literally: a row's term with position exponents (al,be,ga), velocity monomial
a^i u^j v^k eta^l and velocity degree e gets C(coeff) * q^(al,be,ga) * z^depth * h^(N-e), depth = N+nu+2-(al+be+ga)-e,
divided by q0^nu q1 q2, and is evaluated at a=1, u=x, v=(U+h v0)+(-1+h v1)x, eta=(-U/2+h e0)+(1+h e1)x in
(R[[h]]/h^2)[x]/(x^2 - h s0 - (U + h s1) x), U = g/(12 q0 q1 q2) z^3. Only the top two velocity layers of a
row reach h^0, h^1; D raises the velocity degree by at most one, so truncating to them at every derivative
step is exact. R = Q (z = 1) or Q[[z]]/z^NZ (the radial variable).

Exit 0 iff every check passes.
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent as L  # noqa: E402

ALL = L.ALL
IX = {n: i for i, n in enumerate(ALL)}
data = L.load(ROOT / "swarm/M146/attach/rows")
rng = Random(9505)
OK = True


def fail(msg):
    global OK
    OK = False
    print("FAIL:", msg, flush=True)


def vdeg(ex):
    return ex[IX["a"]] + ex[IX["u"]] + ex[IX["v"]] + 2 * ex[IX["e"]]


# ---- rows: top two velocity layers of the 24 charged rows -------------------------------------
SEEDS = ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")
CHARGE = (0, 1, -1, 4, 2, 0, -2, -4)
NOM = (4, 5, 5, 6, 6, 6, 6, 6)
NU = (2, 1, 0, 3, 2, 1, 0, -1)
a2c = L.add(L.var("a"), L.var("c"), -2)


def trunc(f, n):
    return {ex: c for ex, c in f.items() if vdeg(ex) >= n - 1}


ROWS, NOMI, NUI = {}, {}, {}
for b, name in enumerate(SEEDS):
    f = trunc(data.chart[name], NOM[b])
    for j in range(3):
        i = 3 * b + j
        ROWS[i], NOMI[i], NUI[i] = f, NOM[b] + j, NU[b]
        if max(vdeg(ex) for ex in f) > NOMI[i]:
            fail(f"row {i} above its nominal velocity degree")
        if j < 2:
            g = data.D(f)
            if CHARGE[b]:
                g = L.add(g, L.mul({k: CHARGE[b] * c for k, c in a2c.items()}, f))
            f = trunc(g, NOM[b] + j + 1)
print("rows built (top two velocity layers):", [len(ROWS[i]) for i in range(24)], flush=True)

# ---- series and the lifted algebra -----------------------------------------------------------


class S:
    NZ = 1

    @staticmethod
    def zero():
        return [Fr(0)] * S.NZ

    @staticmethod
    def const(c):
        s = S.zero()
        s[0] = Fr(c)
        return s

    @staticmethod
    def mono(c, d):
        s = S.zero()
        if d < S.NZ:
            s[d] = Fr(c)
        return s


def sadd(a, b, k=1):
    return [x + k * y for x, y in zip(a, b)]


def smul(a, b):
    n = S.NZ
    out = [Fr(0)] * n
    for i, x in enumerate(a):
        if x:
            for j in range(n - i):
                if b[j]:
                    out[i + j] += x * b[j]
    return out


def sscale(a, c):
    return [c * x for x in a]


def sinv(a):
    assert a[0] != 0
    n = S.NZ
    out = [Fr(0)] * n
    out[0] = 1 / a[0]
    for k in range(1, n):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out


class Alg:
    """(R[h]/h^2)[x]/(x^2 - h s0 - (U + h s1) x); element = {(hpow, xpow): series}."""

    def __init__(self, U, s0, s1):
        self.U, self.s0, self.s1 = U, s0, s1

    def el(self, d):
        e = {(i, j): S.zero() for i in (0, 1) for j in (0, 1)}
        for k, v in d.items():
            e[k] = v
        return e

    def mul(self, A, B):
        out = self.el({})
        for (i, j), a in A.items():
            if not any(a):
                continue
            for (k, l), b in B.items():
                if i + k > 1 or not any(b):
                    continue
                p = smul(a, b)
                hh = i + k
                if j + l < 2:
                    out[(hh, j + l)] = sadd(out[(hh, j + l)], p)
                else:  # x^2 = h s0 + U x + h s1 x
                    out[(hh, 1)] = sadd(out[(hh, 1)], smul(p, self.U))
                    if hh == 0:
                        out[(1, 0)] = sadd(out[(1, 0)], smul(p, self.s0))
                        out[(1, 1)] = sadd(out[(1, 1)], smul(p, self.s1))
        return out


def keyed_row(i, q, consts):
    """Group the row's terms by (u, v, eta exponents, depth, h power) with numeric scalars (a = 1)."""
    out = {}
    sigma = NOMI[i] + NUI[i] + 2
    unit = q[0] ** NUI[i] * q[1] * q[2]
    for ex, c in ROWS[i].items():
        e = vdeg(ex)
        hp = NOMI[i] - e
        if hp > 1:
            continue
        pos = ex[0] + ex[1] + ex[2]
        depth = sigma - pos - e
        if depth < 0:
            fail(f"row {i}: negative radial depth")
        sc = c * q[0] ** ex[0] * q[1] ** ex[1] * q[2] ** ex[2]
        for n in ALL[7:]:
            if ex[IX[n]]:
                sc *= consts[n] ** ex[IX[n]]
        key = (ex[IX["u"]], ex[IX["v"]], ex[IX["e"]], depth, hp)
        out[key] = out.get(key, 0) + sc / unit
    return {k: v for k, v in out.items() if v}


def evaluate(krow, alg, p, U, radial):
    v0, v1, e0, e1 = p[0], p[1], p[2], p[3]
    u = alg.el({(0, 1): S.const(1)})
    v = alg.el({(0, 0): U, (1, 0): v0, (0, 1): S.const(-1), (1, 1): v1})
    e = alg.el({(0, 0): sscale(U, Fr(-1, 2)), (1, 0): e0, (0, 1): S.const(1), (1, 1): e1})
    cache = {}

    def power(base, n, tag):
        if (tag, n) not in cache:
            r = alg.el({(0, 0): S.const(1)})
            for _ in range(n):
                r = alg.mul(r, base)
            cache[(tag, n)] = r
        return cache[(tag, n)]

    total = alg.el({})
    for (mu, mv, me, depth, hp), sc in krow.items():
        key = ("m", mu, mv, me)
        if key not in cache:
            cache[key] = alg.mul(alg.mul(power(u, mu, "u"), power(v, mv, "v")), power(e, me, "e"))
        m = cache[key]
        zs = S.mono(sc, depth if radial else 0)
        for (i, j), s in m.items():
            if i + hp > 1:
                continue
            total[(i + hp, j)] = sadd(total[(i + hp, j)], smul(s, zs))
    return total


def solve(M, rhs):
    """Solve M p = rhs over R = Q[[z]]/z^NZ, M with invertible constant part."""
    n = len(M)
    A = [row[:] + [rhs[r]] for r, row in enumerate(M)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col][0] != 0)
        A[col], A[piv] = A[piv], A[col]
        inv = sinv(A[col][col])
        A[col] = [smul(x, inv) for x in A[col]]
        for r in range(n):
            if r != col and any(A[r][col]):
                f = A[r][col]
                A[r] = [sadd(x, smul(f, y), -1) for x, y in zip(A[r], A[col])]
    return [A[r][n] for r in range(n)]


def first_layers(q, consts, rows, radial):
    """Return (p, {i: (A_i, B_i)}, U) for the given rows; checks the h^0 parts vanish."""
    g = consts["omF"] - 4
    U = S.mono(g / (12 * q[0] * q[1] * q[2]), 3) if radial else S.const(g / (12 * q[0] * q[1] * q[2]))
    krows = {i: keyed_row(i, q, consts) for i in set(rows) | {0, 3, 6}}

    def layer(i, p):
        alg = Alg(U, p[4], p[5])
        return evaluate(krows[i], alg, p, U, radial)

    zero = [S.zero() for _ in range(6)]
    base = {i: layer(i, zero) for i in (0, 3, 6)}
    b = [base[i][(1, k)] for i in (0, 3, 6) for k in (0, 1)]
    cols = []
    for k in range(6):
        p = [S.zero() for _ in range(6)]
        p[k] = S.const(1)
        val = {i: layer(i, p) for i in (0, 3, 6)}
        cols.append([sadd(val[i][(1, kk)], base[i][(1, kk)], -1) for i in (0, 3, 6) for kk in (0, 1)])
    M = [[cols[c][r] for c in range(6)] for r in range(6)]
    p = solve(M, [sscale(x, -1) for x in b])
    out = {}
    for i in rows:
        val = layer(i, p)
        if any(any(val[(0, k)]) for k in (0, 1)):
            fail(f"row {i}: nonzero h^0 part at the lifted point")
        out[i] = (val[(1, 0)], val[(1, 1)])
    for i in (0, 3, 6):
        if any(any(s) for s in out.get(i, (S.zero(), S.zero()))):
            fail(f"pivot row {i} not solved")
    return p, out, U


def rnd(lo=1, hi=9):
    return Fr(rng.choice([1, -1]) * rng.randint(lo, hi), rng.randint(1, 7))


def profile(g=None, K=None):
    k = {n: rnd() for n in ALL[7:]}
    k["dl"] = Fr(1)
    if g is not None:
        k["omF"] = 4 + Fr(g)
    if K is not None:  # K = 2 lFG + omF omG
        k["lFG"] = (Fr(K) - k["omF"] * k["omG"]) / 2
    return k


# ---- QS.CollisionFirstLayer, part 1: z = 1, g = 0, all 24 rows ----------------------------------
S.NZ = 1
cs, kappas = {}, {}
for trial in range(2):
    q = (rnd(), rnd(), rnd())
    k = profile(g=0)
    t, C, D = q
    K = 2 * k["lFG"] + k["omF"] * k["omG"]
    W = k["lGG"] + k["omG"] ** 2
    den = t * t * C * D
    p, lay, _ = first_layers(q, k, range(24), radial=False)
    v0, v1, e0, e1, s0, s1 = (x[0] for x in p)
    hF, omG = k["hF"], k["omG"]
    if s0 != Fr(-9, 56) * K / den:
        fail("s0 formula")
    if v0 != 2 * (C + D) + omG / 2 * (1 / C - 1 / D) + Fr(3, 20) / t * (1 / C + 1 / D) \
            + hF * omG / (10 * t * C * D) + K / (126 * den):
        fail("v0 formula")
    if e0 != -2 * D - omG / (2 * C) - Fr(3, 40) / t * (1 / C + 1 / D) - hF * omG / (20 * t * C * D) \
            - W / (8 * t * C * D) - K / (252 * den):
        fail("e0 formula")
    for i in range(24):
        A, B = lay[i][0][0], lay[i][1][0]
        ci = A * den / K
        ki = (B * den - 2 * ci * t * (2 * C - 2 * D - 3 * W)) / K
        if trial == 0:
            cs[i], kappas[i] = ci, ki
        elif (cs[i], kappas[i]) != (ci, ki):
            fail(f"row {i}: c_i or kappa_i not constant (first layer not of the stated form)")
print("CollisionFirstLayer part 1 (z = 1, g = 0, two random positions and profiles):")
print("  c_i     =", [str(cs[i]) for i in range(24)])
print("  kappa_i =", [str(kappas[i]) for i in range(24)])
zero_set = sorted(i for i in range(24) if cs[i] == 0)
print("  c_i = 0 exactly for rows", zero_set, "; c_1 =", cs[1], "; kappa_1, kappa_2 =", kappas[1], kappas[2], flush=True)
if zero_set != [0, 3, 6, 15, 16, 17] or cs[1] != Fr(-9, 4) or kappas[1] != 0 or kappas[2] != 0:
    fail("c/kappa pattern differs from the statement")

# ---- QS.CollisionBoundaryOrders: lines (3,5), (2,3), series in z --------------------------------
S.NZ = 14


def coeffs(s, n):
    return [s[j] for j in range(n)]


for (C, D) in ((Fr(3), Fr(5)), (Fr(2), Fr(3))):
    q = (Fr(1), C, D)
    # (b): k != 0
    k = profile()
    K = 2 * k["lFG"] + k["omF"] * k["omG"]
    p, lay, U = first_layers(q, k, range(9), radial=True)
    A1, B1 = (sscale(x, C * D) for x in lay[1])
    r0, rU = A1, sadd(A1, smul(U, B1))
    Phi = sadd(smul(A1, A1), smul(U, smul(A1, B1)))
    if Phi != smul(r0, rU):
        fail("Phi != r0 rU")
    if any(coeffs(r0, 5)) or any(coeffs(rU, 5)) or r0[5] != Fr(-9, 4) * K or rU[5] != Fr(-9, 4) * K:
        fail(f"line {C},{D}: z^0..z^5 of r0, rU")
    if any(coeffs(Phi, 10)) or Phi[10] != Fr(81, 16) * K * K:
        fail(f"line {C},{D}: Phi to z^10")
    # (c): k = 0, g random
    g = rnd()
    k = profile(g=g, K=0)
    p, lay, U = first_layers(q, k, range(9), radial=True)
    A1, B1 = (sscale(x, C * D) for x in lay[1])
    r0, rU = A1, sadd(A1, smul(U, B1))
    Phi = smul(r0, rU)
    c0 = -g * (43 * g + 42) / 600 if C == 3 else -g * (22 * g + 15) / 160
    cU = -g * (47 * g - 6) / 200 if C == 3 else -g * (164 * g - 15) / 480
    if any(coeffs(r0, 6)) or any(coeffs(rU, 6)):
        fail(f"line {C},{D}, k=0: r0 or rU below z^6")
    if r0[6] != c0 or rU[6] != cU:
        fail(f"line {C},{D}, k=0: z^6 coefficients {r0[6]}, {rU[6]} vs {c0}, {cU}")
    if any(coeffs(Phi, 12)) or Phi[12] != c0 * cU:
        fail(f"line {C},{D}, k=0: Phi to z^12")
    # (d): g = k = 0
    k = profile(g=0, K=0)
    p, lay, U = first_layers(q, k, range(9), radial=True)
    if any(p[4]):
        fail(f"line {C},{D}, g=k=0: s0 correction nonzero")
    ims = {}
    for i in range(9):
        Ai, Bi = (sscale(x, C * D) for x in lay[i])
        if any(Ai):
            fail(f"line {C},{D}, g=k=0: row {i} re part nonzero")
        ims[i] = Bi
    B1 = ims[1]
    j0 = next(j for j in range(S.NZ) if B1[j])
    for i in range(9):
        lam = ims[i][j0] / B1[j0]
        if ims[i] != sscale(B1, lam):
            fail(f"line {C},{D}, g=k=0: im of row {i} not a rational multiple of row 1's")
    if C == 3 and (any(coeffs(B1, 3)) or B1[3] != 18):
        fail("line (3,5), g=k=0: row 1 im to z^3")
    print(f"CollisionBoundaryOrders line ({C},{D}): (a)-(d) checked; k=0 factors at g={g}: {r0[6]}, {rU[6]}",
          flush=True)

# ---- QS.CollisionFirstLayer, part 2: random position, g != 0, centred layers to z^9 -------------
S.NZ = 10
q = (rnd(), rnd(), rnd())
for K0 in (None, 0):
    k = profile(K=K0)
    g = k["omF"] - 4
    K = 2 * k["lFG"] + k["omF"] * k["omG"]
    p, lay, U = first_layers(q, k, range(24), radial=True)
    At = {i: sadd(lay[i][0], smul(sscale(U, Fr(1, 2)), lay[i][1])) for i in range(24)}
    for i in range(24):
        if any(coeffs(At[i], 5)) or At[i][5] != cs[i] * K / (q[0] ** 2 * q[1] * q[2]):
            fail(f"part 2: row {i} centred layer to z^5")
    depths = (6, 7, 8) if K0 == 0 else (6, 7)
    for d in depths:
        ref = At[1][d] / cs[1]
        for i in range(24):
            if At[i][d] != cs[i] * ref:
                fail(f"part 2: depth {d} of row {i} not c_i times a common value")
    if K0 is None:
        print(f"CollisionFirstLayer part 2: z^0..z^5 and c_i-proportionality at z^6, z^7 checked; "
              f"z^7 common value {At[1][7] / cs[1]} at g h_F omG = {g * k['hF'] * k['omG']}", flush=True)
    else:
        print("CollisionFirstLayer part 2 at k = 0: c_i-proportionality at z^8 checked", flush=True)

print("ALL PASS" if OK else "SOME CHECK FAILED")
sys.exit(0 if OK else 1)
