"""M158 engine 1: the Newton-Puiseux fan of the raw rows at a CURVE place over t = 0, exponents symbolic.

Input: scratch/M158/rows_exact.pkl (rows_exact.py: the 13 raw polarized rows of the X78 face engine, exact Laurent
polynomials in T with coefficients in x, l_k = D^k l, Z_k = D^k Z; D x = h - x^2 + b T Z_0 by the level-two field).

Curve place (clause C): D = -(l/2) theta, theta = T d/dT (from D T = -l T/2).  Orders, in units of nu(T), as POLE
orders: x = T^-m xi, l = T^-d lam, Z = T z = T^(1-w) zeta, with xi, lam, zeta Puiseux series with nonzero limits
X, L, Z.  Then exactly
    D^k l = T^-(k+1)d * P_k,   P_k -> k! (d/2)^k L^(k+1),
    D^j Z = T^(1-w-jd) * Q_j,  Q_j -> Z L^j prod_{s<j} (w-1+s d)/2,
(induction: D(T^-e F) = -(1/2) T^-(e+d) lam (theta F - e F), theta F -> 0).  So each monomial c T^k x^a prod l_i^b_i
prod Z_j^c_j is T^-(pole order) times a convergent function, pole order = c0 + a m + cd d + cw w with
    c0 = -k - sum c_j,  cd = sum (i+1) b_i + sum j c_j,  cw = sum c_j,
and limit c X^a prod(...)  -- a polynomial in X, L, Z, d, w, b, h and the profiles.  The face of a row at an
exponent point is the sum of the limits of the groups of maximal pole order; it vanishes (the row vanishes, every
group converges).  No truncation anywhere.
The slope row S = D x - (h - x^2 + b T Z) with the CURVE derivative of x: groups
    (m/2) L X at m + d,   -h at 0,   X^2 at 2m,   -b Z at w - 2.
Charts: 'xz' (x, z not identically 0), 'x' (z == 0: Z-monomials dropped), 'z' (x == 0: x-monomials dropped).
"""
import pickle
from fractions import Fraction as Fr
from math import factorial
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

PROF = "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
VARS = ["X", "L", "Z", "m", "d", "w", "b", "h"] + PROF
CTX = fmpq_mpoly_ctx.get(tuple(VARS), "lex")
G = dict(zip(VARS, CTX.gens()))
ONE = CTX.constant(1)
ROWS13 = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]


def load_rows(path="scratch/M158/rows_exact.pkl"):
    B = pickle.loads(Path(path).read_bytes())
    return B["names"], B["rows"]


def _limits():
    LI = []
    for i in range(9):
        LI.append(CTX.constant(fmpq(factorial(i))) * (G["d"] * fmpq(1, 2)) ** i * G["L"] ** (i + 1))
    ZJ = []
    for j in range(9):
        p = G["Z"] * G["L"] ** j
        for s in range(j):
            p = p * (G["w"] - 1 + s * G["d"]) * fmpq(1, 2)
        ZJ.append(p)
    return LI, ZJ


def groups_of(names, row, chart="xz"):
    """{(c0, cm, cd, cw): limit polynomial} for one exact row."""
    LI, ZJ = _limits()
    ix = names.index("x")
    lidx = {i: names.index(f"l{i}") for i in range(9)}
    zidx = {j: names.index(f"Z{j}") for j in range(9)}
    other = [(names.index(n), G[n]) for n in ["b", "h"] + PROF]
    out = {}
    for (k, ex), co in row.items():
        a = ex[ix]
        cs = [ex[zidx[j]] for j in range(9)]
        bs = [ex[lidx[i]] for i in range(9)]
        if chart == "x" and any(cs):
            continue
        if chart == "z" and a:
            continue
        c0 = -k - sum(cs)
        cd = sum((i + 1) * bs[i] for i in range(9)) + sum(j * cs[j] for j in range(9))
        cw = sum(cs)
        key = (int(c0), int(a), int(cd), int(cw))
        p = CTX.constant(fmpq(co.numerator, co.denominator)) * G["X"] ** a
        for i in range(9):
            if bs[i]:
                p = p * LI[i] ** bs[i]
        for j in range(9):
            if cs[j]:
                p = p * ZJ[j] ** cs[j]
        for idx, gen in other:
            if ex[idx]:
                p = p * gen ** ex[idx]
        out[key] = out.get(key, CTX.constant(0)) + p
    return out          # zero-limit keys would be kept (none occur: engine2_exactjets.py)


def slope_groups(chart="xz"):
    g = {}
    if chart != "z":
        g[(0, 1, 1, 0)] = G["m"] * G["L"] * G["X"] * fmpq(1, 2)
        g[(0, 2, 0, 0)] = G["X"] ** 2
    g[(0, 0, 0, 0)] = -G["h"]
    if chart != "x":
        g[(-2, 0, 0, 1)] = -G["b"] * G["Z"]
    return g


# ---------------------------------------------------------------- exact 2D polygon geometry (parameters s1, s2)

def lin(f, p):
    return f[0] + f[1] * p[0] + f[2] * p[1]


def clip(poly, f):
    """keep lin(f) >= 0 of a convex polygon (ccw list of points)"""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = lin(f, p), lin(f, q)
        if fp >= 0:
            out.append(p)
        if (fp > 0 and fq < 0) or (fp < 0 and fq > 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    res = []
    for p in out:
        if not res or res[-1] != p:
            res.append(p)
    while len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res


def area(poly):
    s = Fr(0)
    n = len(poly)
    for i in range(n):
        s += poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1]
    return s / 2


def centroid(poly):
    n = len(poly)
    return (sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n)


def classes(funcs):
    """funcs: {gid: (a0, a1, a2)} -> {(a0,a1,a2): [gids]} (groups equal as functions on the plane)"""
    out = {}
    for g, f in funcs.items():
        out.setdefault(f, []).append(g)
    return out


def refine(rowfuncs, poly):
    """rowfuncs: list of lists of distinct affine triples.  Partition poly into convex polygons on each of which
    every row has one top triple (ties only on boundaries).  Exact."""
    cells = []
    stack = [poly]
    while stack:
        P = stack.pop()
        if len(P) < 3 or area(P) == 0:
            continue
        c = centroid(P)
        halfs = []
        for fs in rowfuncs:
            vals = [lin(f, c) for f in fs]
            mx = max(vals)
            tops = [f for f, v in zip(fs, vals) if v == mx]
            g = tops[0]
            if len(tops) > 1:  # tie at the centroid: choose by a tiny generic perturbation (exact)
                eps = Fr(1, 10 ** 9)
                for dp in ((eps, eps / 3), (-eps / 3, eps), (eps / 7, -eps), (-eps, -eps / 5)):
                    pp = (c[0] + dp[0], c[1] + dp[1])
                    v2 = [lin(f, pp) for f in tops]
                    m2 = max(v2)
                    t2 = [f for f, v in zip(tops, v2) if v == m2]
                    if len(t2) == 1:
                        g = t2[0]
                        break
                else:
                    raise RuntimeError("unresolved tie")
            for f in fs:
                if f != g:
                    halfs.append((g[0] - f[0], g[1] - f[1], g[2] - f[2]))
        Q = P
        used = []
        for hf in halfs:
            if min(lin(hf, p) for p in Q) >= 0:
                continue
            Q = clip(Q, hf)
            used.append(hf)
            if len(Q) < 3 or area(Q) == 0:
                break
        if len(Q) < 3 or area(Q) == 0:
            raise RuntimeError("degenerate region")
        cells.append(Q)
        rest = P
        for hf in used:
            piece = clip(rest, (-hf[0], -hf[1], -hf[2]))
            if len(piece) >= 3 and area(piece) != 0:
                stack.append(piece)
            rest = clip(rest, hf)
            if len(rest) < 3 or area(rest) == 0:
                break
    return cells


def _between(a, b, p):
    cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    if cr != 0:
        return False
    return min(a, b) < p < max(a, b)


def sample_points(cells):
    """representatives: centroids of the polygons, midpoints of all (split) edges, all vertices"""
    verts = set()
    edges = set()
    for Q in cells:
        n = len(Q)
        for i in range(n):
            verts.add(Q[i])
            a, b = Q[i], Q[(i + 1) % n]
            edges.add((min(a, b), max(a, b)))
    pts = [centroid(Q) for Q in cells]
    for a, b in edges:
        on = [p for p in verts if p not in (a, b) and _between(a, b, p)]
        ps = sorted([a, b] + on)
        for i in range(len(ps) - 1):
            pts.append(((ps[i][0] + ps[i + 1][0]) / 2, (ps[i][1] + ps[i + 1][1]) / 2))
    pts += list(verts)
    return pts


# ---------------------------------------------------------------- exact linear algebra

def rref(rows, ncols):
    """rows: list of lists of Fractions (length ncols+1: coefficients, then constant, meaning coef.x + const = 0)"""
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    M = M[:r]
    return M, piv
