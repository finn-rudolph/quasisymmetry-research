"""Referee enumerator + decisions for M158 (own code).  Exponent space p = (m, lam, gam, eps) (pole orders of
x, l, c, d in units of nu(T)); chart 'z' (x == 0): p = (lam, gam, eps).

Key (k, a, b, pc, qd) of a row = monomial T^k x^a l^b c^pc d^qd; its pole order is the affine function
ord(p) = -k + a m + b lam + pc gam + qd eps.  Face lemma: on a cell, the sum of the limits of the keys of maximal
order vanishes.  Limit of a key = coefficient at y_P = -o_P, q = 0, times X^a L^b C^pc D^qd.

Refinement: stage 0 (rows Lin, S) by an exact LP breadth-first search over closed top sets in R^4 / R^3; later stages
inside each surviving piece: dim <= 2 by exact polygon / interval envelopes inside a Cramer box, dim >= 3 by the LP
search.  A cell = a maximal set of points with one signature (top set of every row); signatures are convex.
"""
import sys, os, json, time, itertools, pickle
from fractions import Fraction as Fr
from math import lcm
import flint

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng
sys.path.insert(0, eng.ROOT)
from qslib import singular as sg

# ----------------------------------------------------------------------------------------------- exact linear algebra

def rref(rows, ncols):
    """rows: list of lists of Fractions (augmented, last column = rhs).  Returns (R, pivots) or None if inconsistent."""
    R = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pr = None
        for i in range(r, len(R)):
            if R[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        R[r], R[pr] = R[pr], R[r]
        f = R[r][c]
        R[r] = [v / f for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                g = R[i][c]
                R[i] = [a - g * b for a, b in zip(R[i], R[r])]
        piv.append(c)
        r += 1
    for i in range(r, len(R)):
        if R[i][ncols] != 0:
            return None
    return R[:r], piv


def affine_solve(eqs, k):
    """eqs: list of (alpha in Q^k, beta) meaning alpha.z + beta = 0.  Returns (z0, N) with solutions z0 + N w, or None."""
    if not eqs:
        return [Fr(0)] * k, [[Fr(int(i == j)) for j in range(k)] for i in range(k)]
    res = rref([list(a) + [-b] for a, b in eqs], k)
    if res is None:
        return None
    R, piv = res
    free = [c for c in range(k) if c not in piv]
    z0 = [Fr(0)] * k
    for i, c in enumerate(piv):
        z0[c] = R[i][k]
    N = [[Fr(0)] * len(free) for _ in range(k)]
    for j, f in enumerate(free):
        N[f][j] = Fr(1)
        for i, c in enumerate(piv):
            N[c][j] = -R[i][f]
    return z0, N


def lp_max_slack(G, h):
    """max s s.t. G_i.w + h_i >= s (all i), s <= 1; w free in Q^k.  Exact (dual simplex tableau, Bland).
    Returns (s*, w*)."""
    n = len(G)
    k = len(G[0]) if n else 0
    if n == 0:
        return Fr(1), [Fr(0)] * k
    # dual: min sum h_i y_i + y0 ; sum_i y_i (-G_i) = 0 (k rows) ; sum y_i + y0 = 1 ; y >= 0
    ncol = n + 1
    A = [[-G[i][j] for i in range(n)] + [Fr(0)] for j in range(k)] + [[Fr(1)] * n + [Fr(1)]]
    b = [Fr(0)] * k + [Fr(1)]
    cost = [Fr(x) for x in h] + [Fr(1)]
    r = k + 1
    # phase 1 with artificials
    T = [A[i] + [Fr(int(i == j)) for j in range(r)] + [b[i]] for i in range(r)]
    basis = [ncol + i for i in range(r)]
    tot = ncol + r

    def pivot(pr, pc):
        f = T[pr][pc]
        T[pr] = [v / f for v in T[pr]]
        for i in range(r):
            if i != pr and T[i][pc] != 0:
                g = T[i][pc]
                T[i] = [a - g * bb for a, bb in zip(T[i], T[pr])]
        basis[pr] = pc

    def run(c, allowed):
        while True:
            # reduced costs
            cb = [c[j] for j in basis]
            enter = None
            for j in allowed:
                if j in basis:
                    continue
                rc = c[j] - sum(cb[i] * T[i][j] for i in range(r))
                if rc < 0:
                    enter = j
                    break
            if enter is None:
                return True
            best = None
            for i in range(r):
                if T[i][enter] > 0:
                    ratio = T[i][-1] / T[i][enter]
                    if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                        best = (ratio, i)
            if best is None:
                return False  # unbounded (cannot happen: dual bounded below by weak duality since primal feasible)
            pivot(best[1], enter)

    c1 = [Fr(0)] * ncol + [Fr(1)] * r
    run(c1, list(range(tot)))
    # drive artificials out
    for i in range(r):
        if basis[i] >= ncol:
            assert T[i][-1] == 0
            for j in range(ncol):
                if T[i][j] != 0:
                    pivot(i, j)
                    break
    c2 = cost + [Fr(0)] * r
    ok = run(c2, list(range(ncol)))
    assert ok
    # multipliers pi = c_B B^-1 : solve via the artificial columns (B^-1 = columns ncol.. of T)
    cb = [c2[j] for j in basis]
    pi = [sum(cb[i] * T[i][ncol + j] for i in range(r)) for j in range(r)]
    w = pi[:k]
    s = pi[k]
    # verify primal feasibility exactly
    for i in range(n):
        val = sum(G[i][j] * w[j] for j in range(k)) + h[i]
        assert val >= s, 'LP verification failed'
    assert s <= 1
    obj = sum(cost[j] * (T[i][-1] if j == basis[i] else 0) for i in range(r) for j in [basis[i]] if j < ncol)
    assert obj == s, (obj, s)
    return s, w


# --------------------------------------------------------------------------------------------- rows and keys

LEADNAME = {'x': 'X', 'l': 'L', 'c': 'C', 'd': 'D', 'z': 'Z'}
CHARTS = {'xz': ('M4', ['x', 'l', 'c', 'd']), 'z': ('M4', ['l', 'c', 'd']),
          'A': ('A', ['x', 'l', 'z']), 'Ax0': ('A', ['l', 'z']), 'Az0': ('A', ['x', 'l'])}


class Rows:
    def __init__(self, chart, names):
        self.chart = chart
        self.names = list(names)
        kind, active = CHARTS[chart]
        if kind == 'M4':
            E = eng
            els = eng.build(chart, tuple(names), verbose=False)
        else:
            import engA
            E = engA
            els = engA.build(chart, tuple(names), verbose=False)
        self.kind = kind
        self.prim_all = E.PRIM
        self.tvars = E.TVARS
        self.active = active
        self.lead = [LEADNAME[p] for p in active]
        self.n = len(active)
        self.keys = {}   # row -> list of (keytuple, A vector (n), const)
        self.coef = {}   # row -> {key: coef poly}
        for nm in names:
            g = els[nm].groups()
            self.coef[nm] = g
            self.keys[nm] = [(kk, self.avec(kk), Fr(-kk[0])) for kk in g]

    def avec(self, kk):
        for i, p in enumerate(self.prim_all):
            if p not in self.active:
                assert kk[1 + i] == 0, (kk, p)
        return tuple(kk[1 + self.prim_all.index(p)] for p in self.active)


# ------------------------------------------------------------------------------------------------------ pieces

class Piece:
    """relatively open polyhedron {p0 + M z : ineq_i(z) > 0}, z in Q^k; sig: row -> frozenset of keys."""

    def __init__(self, p0, M, ineqs, sig, pt):
        self.p0, self.M, self.ineqs, self.sig, self.pt = p0, M, ineqs, sig, pt

    @property
    def k(self):
        return len(self.M[0]) if self.M and self.M[0] else 0

    def restrict(self, A, c):
        """affine function A.p + c in piece coordinates: (alpha, beta)."""
        n = len(self.p0)
        k = self.k
        alpha = [sum(A[i] * self.M[i][j] for i in range(n)) for j in range(k)]
        beta = sum(A[i] * self.p0[i] for i in range(n)) + c
        return alpha, beta

    def point(self, z):
        n = len(self.p0)
        return [self.p0[i] + sum(self.M[i][j] * z[j] for j in range(self.k)) for i in range(n)]


def classes(piece, keys):
    """group keys by their restriction to the piece: list of (alpha, beta, [keys])."""
    d = {}
    for kk, A, c in keys:
        al, be = piece.restrict(A, c)
        d.setdefault((tuple(al), be), []).append(kk)
    return [(list(a), b, ks) for (a, b), ks in d.items()]


def sub_piece(piece, eqs, strict, k):
    """eqs/strict in piece coords; returns (z0, N, new strict list in new coords, point in new coords) or None."""
    sol = affine_solve(eqs, k)
    if sol is None:
        return None
    z0, N = sol
    kk = len(N[0]) if N and N[0] else 0
    G, h = [], []
    for al, be in list(piece.ineqs) + strict:
        g = [sum(al[i] * N[i][j] for i in range(k)) for j in range(kk)]
        hh = sum(al[i] * z0[i] for i in range(k)) + be
        if all(x == 0 for x in g):
            if hh <= 0:
                return None
            continue
        G.append(g)
        h.append(hh)
    if kk == 0:
        return z0, N, [], []
    if not G:
        return z0, N, [], [Fr(0)] * kk
    s, w = lp_max_slack(G, h)
    if s <= 0:
        return None
    return z0, N, list(zip(G, h)), w


def compose_piece(piece, z0, N, newineqs, w, sig):
    n = len(piece.p0)
    k = piece.k
    kk = len(N[0]) if N and N[0] else 0
    p0 = [piece.p0[i] + sum(piece.M[i][j] * z0[j] for j in range(k)) for i in range(n)]
    M = [[sum(piece.M[i][j] * N[j][l] for j in range(k)) for l in range(kk)] for i in range(n)]
    pt = [p0[i] + sum(M[i][j] * w[j] for j in range(kk)) for i in range(n)]
    return Piece(p0, M, [(list(g), hh) for g, hh in newineqs], sig, pt)


def refine_lp(piece, row, keys):
    """all cells of piece's subdivision by the row (closed top sets), exact LP search."""
    k = piece.k
    cls = classes(piece, keys)
    nc = len(cls)

    def closure(S):
        i0 = min(S)
        eqs = [([a - b for a, b in zip(cls[i][0], cls[i0][0])], cls[i][1] - cls[i0][1]) for i in S if i != i0]
        sol = affine_solve(eqs, k)
        if sol is None:
            return None
        z0, N = sol
        out = set()
        for j in range(nc):
            dal = [a - b for a, b in zip(cls[j][0], cls[i0][0])]
            dbe = cls[j][1] - cls[i0][1]
            g = [sum(dal[i] * N[i][l] for i in range(k)) for l in range(len(N[0]) if N and N[0] else 0)]
            hh = sum(dal[i] * z0[i] for i in range(k)) + dbe
            if all(x == 0 for x in g) and hh == 0:
                out.add(j)
        return frozenset(out)

    def feasible(S):
        i0 = min(S)
        eqs = [([a - b for a, b in zip(cls[i][0], cls[i0][0])], cls[i][1] - cls[i0][1]) for i in S if i != i0]
        strict = [([a - b for a, b in zip(cls[i0][0], cls[j][0])], cls[i0][1] - cls[j][1]) for j in range(nc) if j not in S]
        return sub_piece(piece, eqs, strict, k)

    found = {}
    queue = []
    for i in range(nc):
        S = frozenset([i])
        r = feasible(S)
        if r is not None:
            found[S] = r
            queue.append(S)
    seen = set(found)
    while queue:
        S = queue.pop()
        for j in range(nc):
            if j in S:
                continue
            S2 = closure(S | {j})
            if S2 is None or S2 in seen:
                continue
            seen.add(S2)
            r = feasible(S2)
            if r is not None:
                found[S2] = r
                queue.append(S2)
    out = []
    for S, (z0, N, ni, w) in found.items():
        sig = dict(piece.sig)
        sig[row] = frozenset(kk for i in S for kk in cls[i][2])
        out.append(compose_piece(piece, z0, N, ni, w, sig))
    return out


# ------------------------------------------------- 2D / 1D envelopes (exact polygons in a Cramer box)

def clip(poly, a, b):
    """polygon (list of points) intersect {a.z + b >= 0}."""
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp = a[0] * P[0] + a[1] * P[1] + b
        fq = a[0] * Q[0] + a[1] * Q[1] + b
        if fp >= 0:
            out.append(P)
        if (fp > 0 and fq < 0) or (fp < 0 and fq > 0):
            t = fp / (fp - fq)
            out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    # remove duplicates
    res = []
    for p in out:
        if not res or res[-1] != p:
            res.append(p)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res


def area2(poly):
    s = Fr(0)
    n = len(poly)
    for i in range(n):
        s += poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1]
    return s


def box_bound(lines):
    """lines: (alpha, beta); integer-normalize; Cramer bound for all pairwise intersections."""
    ma, mb = 1, 1
    for al, be in lines:
        den = lcm(*[x.denominator for x in al], be.denominator)
        ma = max(ma, max(abs(x * den) for x in al))
        mb = max(mb, abs(be * den))
    return 2 * ma * mb + 1


def refine_2d(piece, row, keys):
    cls = classes(piece, keys)
    nc = len(cls)
    # box (Cramer): every vertex of the arrangement of the piece's sides and of all tie lines of this row lies inside
    Ma, Mb = Fr(1), Fr(1)
    for al, be in piece.ineqs:
        dd = lcm(*[x.denominator for x in al], be.denominator)
        Ma = max(Ma, max(abs(x * dd) for x in al))
        Mb = max(Mb, abs(be * dd))
    den = lcm(*[x.denominator for c in cls for x in c[0]], *[c[1].denominator for c in cls], 1)
    mx_a = max([abs(x) for c in cls for x in c[0]] + [Fr(0)])
    mx_b = max([abs(c[1]) for c in cls] + [Fr(0)])
    Ma = max(Ma, 2 * mx_a * den)
    Mb = max(Mb, 2 * mx_b * den)
    Bx = 2 * Ma * Mb + 2
    box = [(Fr(-Bx), Fr(-Bx)), (Fr(Bx), Fr(-Bx)), (Fr(Bx), Fr(Bx)), (Fr(-Bx), Fr(Bx))]
    Q = box
    for al, be in piece.ineqs:
        Q = clip(Q, al, be)
    assert len(Q) >= 3 and area2(Q) > 0
    # incremental envelope
    regions = [(Q, 0)]
    for g in range(1, nc):
        new = []
        for R, h in regions:
            al = [a - b for a, b in zip(cls[g][0], cls[h][0])]
            be = cls[g][1] - cls[h][1]
            if al[0] == 0 and al[1] == 0:
                new.append((R, g) if be > 0 else (R, h))
                continue
            Rp = clip(R, al, be)
            Rm = clip(R, [-al[0], -al[1]], -be)
            if len(Rp) >= 3 and area2(Rp) != 0:
                new.append((Rp, g))
            if len(Rm) >= 3 and area2(Rm) != 0:
                new.append((Rm, h))
        regions = new
    # tiling check: areas add up
    assert sum(area2(R) for R, _ in regions) == area2(Q)
    # candidate points: centroids, edge midpoints (edges split at all vertices), vertices
    verts = set()
    for R, _ in regions:
        verts.update(R)
    verts.update(Q)
    edges = set()
    for R, _ in regions:
        for i in range(len(R)):
            P1, P2 = R[i], R[(i + 1) % len(R)]
            # split at vertices on the segment
            on = [P1, P2]
            for V in verts:
                if V == P1 or V == P2:
                    continue
                cr = (P2[0] - P1[0]) * (V[1] - P1[1]) - (P2[1] - P1[1]) * (V[0] - P1[0])
                if cr != 0:
                    continue
                t = ((V[0] - P1[0]) * (P2[0] - P1[0]) + (V[1] - P1[1]) * (P2[1] - P1[1]))
                L2 = (P2[0] - P1[0]) ** 2 + (P2[1] - P1[1]) ** 2
                if 0 < t < L2:
                    on.append(V)
            on.sort(key=lambda V: ((V[0] - P1[0]) * (P2[0] - P1[0]) + (V[1] - P1[1]) * (P2[1] - P1[1])))
            for A_, B_ in zip(on, on[1:]):
                edges.add((min(A_, B_), max(A_, B_)))

    def inside_open(z):
        if abs(z[0]) >= Bx or abs(z[1]) >= Bx:
            return False
        return all(al[0] * z[0] + al[1] * z[1] + be > 0 for al, be in piece.ineqs)

    def topset(z):
        vals = [c[0][0] * z[0] + c[0][1] * z[1] + c[1] for c in cls]
        mv = max(vals)
        return frozenset(i for i in range(nc) if vals[i] == mv)

    cells = {}
    for R, g in regions:
        n = len(R)
        cz = (sum(p[0] for p in R) / n, sum(p[1] for p in R) / n)
        S = topset(cz)
        assert S == frozenset([g])
        cells.setdefault(S, (2, cz))
    for A_, B_ in edges:
        mz = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2)
        if not inside_open(mz):
            continue
        S = topset(mz)
        if S not in cells:
            cells[S] = (1, mz, (A_, B_))
    for V in verts:
        if not inside_open(V):
            continue
        S = topset(V)
        if S not in cells:
            cells[S] = (0, V)
    out = []
    for S, info in cells.items():
        sig = dict(piece.sig)
        sig[row] = frozenset(kk for i in S for kk in cls[i][2])
        dim = info[0]
        if dim == 2:
            i0 = min(S)
            strict = [([a - b for a, b in zip(cls[i0][0], cls[j][0])], cls[i0][1] - cls[j][1]) for j in range(nc) if j not in S]
            strict = [(al, be) for al, be in strict if al[0] != 0 or al[1] != 0]
            out.append(Piece(piece.p0, piece.M, list(piece.ineqs) + strict, sig, piece.point(info[1])))
        else:
            # affine hull: tie equations of S in piece coords
            i0 = min(S)
            eqs = [([a - b for a, b in zip(cls[i][0], cls[i0][0])], cls[i][1] - cls[i0][1]) for i in S if i != i0]
            strict = [([a - b for a, b in zip(cls[i0][0], cls[j][0])], cls[i0][1] - cls[j][1]) for j in range(nc) if j not in S]
            r = sub_piece(piece, eqs, strict, 2)
            assert r is not None, 'sub piece infeasible?'
            z0, N, ni, w = r
            kk = len(N[0]) if N and N[0] else 0
            assert kk == dim, (kk, dim)
            out.append(compose_piece(piece, z0, N, ni, w, sig))
    return out


def refine_1d(piece, row, keys):
    cls = classes(piece, keys)
    nc = len(cls)
    # interval: ineqs a z + b > 0
    lo, hi = None, None
    for al, be in piece.ineqs:
        a = al[0]
        if a > 0:
            v = -be / a
            lo = v if lo is None or v > lo else lo
        elif a < 0:
            v = -be / a
            hi = v if hi is None or v < hi else hi
    # breakpoints: all pairwise ties inside (lo, hi)
    bps = set()
    for i in range(nc):
        for j in range(i + 1, nc):
            da = cls[i][0][0] - cls[j][0][0]
            if da != 0:
                z = -(cls[i][1] - cls[j][1]) / da
                if (lo is None or z > lo) and (hi is None or z < hi):
                    bps.add(z)
    pts = sorted(bps)
    samples = []
    if not pts:
        if lo is not None and hi is not None:
            samples.append((1, (lo + hi) / 2))
        elif lo is not None:
            samples.append((1, lo + 1))
        elif hi is not None:
            samples.append((1, hi - 1))
        else:
            samples.append((1, Fr(0)))
    else:
        samples.append((1, (pts[0] - 1) if lo is None else (lo + pts[0]) / 2))
        for a_, b_ in zip(pts, pts[1:]):
            samples.append((1, (a_ + b_) / 2))
        samples.append((1, (pts[-1] + 1) if hi is None else (pts[-1] + hi) / 2))
        for z in pts:
            samples.append((0, z))

    def topset(z):
        vals = [c[0][0] * z + c[1] for c in cls]
        mv = max(vals)
        return frozenset(i for i in range(nc) if vals[i] == mv)

    cells = {}
    for dim, z in samples:
        S = topset(z)
        if S in cells and cells[S][0] >= dim:
            continue
        cells[S] = (dim, z)
    out = []
    for S, (dim, z) in cells.items():
        sig = dict(piece.sig)
        sig[row] = frozenset(kk for i in S for kk in cls[i][2])
        if dim == 1:
            # the open interval of S: inequalities of S against the others
            i0 = min(S)
            strict = [([cls[i0][0][0] - cls[j][0][0]], cls[i0][1] - cls[j][1]) for j in range(nc) if j not in S]
            ni = [(al, be) for al, be in list(piece.ineqs) + strict if al[0] != 0]
            p = Piece(piece.p0, piece.M, ni, sig, piece.point([z]))
            out.append(p)
        else:
            p0 = piece.point([z])
            p = Piece(p0, [[] for _ in p0], [], sig, p0)
            out.append(p)
    return out


def refine_0d(piece, row, keys):
    cls = classes(piece, keys)
    mv = max(c[1] for c in cls)
    S = [i for i in range(len(cls)) if cls[i][1] == mv]
    sig = dict(piece.sig)
    sig[row] = frozenset(kk for i in S for kk in cls[i][2])
    return [Piece(piece.p0, piece.M, [], sig, piece.p0)]


def refine(piece, row, keys):
    k = piece.k
    if k == 0:
        return refine_0d(piece, row, keys)
    if k == 1:
        return refine_1d(piece, row, keys)
    if k == 2:
        return refine_2d(piece, row, keys)
    return refine_lp(piece, row, keys)


# ------------------------------------------------------------------------------------------------- decisions

PROFILES = [c for c in eng.CONSTS if c not in ('dl', 'hF')]


def limit_poly(rows, row, key, piece, zn):
    """limit of key on the piece as a flint poly in ring LR (X L C D z.. consts); C, D exponents shifted later."""
    cf = rows.coef[row][key]
    n = len(piece.p0)
    k = piece.k
    ords = {}
    names = ['x', 'l', 'c', 'd'] if rows.chart == 'xz' else ['l', 'c', 'd']
    return cf, names


def decide(rows, piece, hF1=False, timeout=600, want_E1=False):
    """returns dict(status=..., ...).  Equations: for each row in the signature, sum over top keys of limits."""
    n = len(piece.p0)
    k = piece.k
    zv = ['z%d' % i for i in range(k)]
    lead = rows.lead
    prim = rows.active
    LV = lead + zv + eng.CONSTS
    LCTX = flint.fmpq_mpoly_ctx.get(tuple(LV), 'lex')
    LG = dict(zip(LV, LCTX.gens()))
    # exponents as polys in z
    o = []
    for i in range(n):
        e = LCTX.from_dict({}) + flint.fmpq(piece.p0[i].numerator, piece.p0[i].denominator)
        for j in range(k):
            mij = piece.M[i][j]
            if mij != 0:
                e += flint.fmpq(mij.numerator, mij.denominator) * LG[zv[j]]
        o.append(e)
    # substitution for the coefficient ring of the engine: y_P -> -o_P, q -> 0
    subs = []
    for v in rows.tvars:
        if v == 'T' or v in rows.prim_all or v in ('IC', 'ID'):
            subs.append(LCTX.from_dict({}) + 1)
        elif v.startswith('y'):
            P = v[1:]
            if P in prim:
                subs.append(-o[prim.index(P)])
            else:
                subs.append(LCTX.from_dict({}))
        elif v.startswith('q'):
            subs.append(LCTX.from_dict({}))
        else:
            subs.append(LG[v])
    eqs = []
    gpolys = []
    for row, S in piece.sig.items():
        terms = []
        for key in S:
            cf = rows.coef[row][key]
            lim = cf.compose(*subs, ctx=LCTX)
            if lim == 0:
                continue
            mon = {LEADNAME[p_]: key[1 + rows.prim_all.index(p_)] for p_ in prim}
            terms.append((lim, mon))
        if not terms:
            continue
        mins = {v: min(t[1][v] for t in terms) for v in lead}
        tot = LCTX.from_dict({})
        for lim, mon in terms:
            m_ = LCTX.from_dict({}) + 1
            for v in lead:
                m_ *= LG[v] ** (mon[v] - mins[v])
            tot += lim * m_
        if row.startswith('g:'):
            # guard row: the nominal leading coefficient of a derived quantity is assumed nonzero (chart condition)
            assert tot != 0
            gpolys.append(tot)
            continue
        if tot != 0:
            eqs.append((row, tot))
    if hF1:
        eqs = [(r, e.compose(*[LCTX.from_dict({}) + 1 if v == 'hF' else LG[v] for v in LV], ctx=LCTX)) for r, e in eqs]
    guards = set(lead + ['dl', 'hF'])
    gfac = set()
    for gp in gpolys:
        c_, facs = gp.factor()
        for f_, e_ in facs:
            if len(f_) == 1 and all(ex_[i] == 0 or LV[i] in guards for ex_ in f_.to_dict() for i in range(len(LV))):
                continue
            gfac.add(str(f_ if f_.leading_coefficient() == 1 else f_ / f_.leading_coefficient()))

    def invertible(q):
        if q.is_constant():
            return q != 0
        c_, facs = q.factor()
        for f_, e_ in facs:
            if len(f_) == 1:
                (ex_, cc_), = f_.to_dict().items()
                if all(ex_[i] == 0 or LV[i] in guards for i in range(len(LV))):
                    continue
            fn = f_ if f_.leading_coefficient() == 1 else f_ / f_.leading_coefficient()
            if str(fn) in gfac:
                continue
            return False
        return True

    # presolve: a profile that occurs in one equation only to degree 1, with a coefficient that is a nonzero rational
    # times a monomial in guarded variables, is solved for and substituted (cleared by that coefficient) in the
    # others; the equation is dropped.  This is an equivalence for existence and for every elimination ideal that
    # eliminates that profile (profiles are free constants).
    presolved = []
    changed = True
    while changed:
        changed = False
        for ie, (r, e) in enumerate(eqs):
            for pv in PROFILES:
                ip = LV.index(pv)
                degs = {ex[ip] for ex in e.to_dict()}
                if max(degs) != 1:
                    continue
                coef = e.derivative(ip)
                if not invertible(coef):
                    continue
                rest = e - coef * LG[pv]
                new_eqs = []
                for je, (r2, e2) in enumerate(eqs):
                    if je == ie:
                        continue
                    byp = {}
                    for ex, c_ in e2.to_dict().items():
                        k_ = ex[ip]
                        ex2 = list(ex)
                        ex2[ip] = 0
                        byp.setdefault(k_, {})[tuple(ex2)] = c_
                    kmax = max(byp)
                    tot = LCTX.from_dict({})
                    for k_, dct in byp.items():
                        tot += LCTX.from_dict(dct) * (-rest) ** k_ * coef ** (kmax - k_)
                    new_eqs.append((r2, tot))
                presolved.append((r, pv))
                eqs = [(r2, e2) for r2, e2 in new_eqs if e2 != 0]
                changed = True
                break
            if changed:
                break
    # quick decisions
    for r, e in eqs:
        if e.is_constant():
            return {'status': 'excluded', 'how': 'constant', 'row': r}
        # a product of guarded factors?
        if invertible(e):
            return {'status': 'excluded', 'how': 'guarded product', 'row': r}
    if not eqs:
        return {'status': 'survives', 'how': 'no conditions', 'eqs': [], 'presolved': presolved}
    # Singular
    used = sorted({LV[i] for _, e in eqs for ex in e.to_dict() for i in range(len(LV)) if ex[i] > 0} | set(lead) | (set() if hF1 else {'hF'}) | {'dl'}, key=LV.index)
    gvars = [v for v in used if v in guards]
    ring_vars = ['w'] + [v for v in used if v in PROFILES] + [v for v in used if v in lead or v in ('dl', 'hF')] + [v for v in used if v in zv]
    polys = [e for _, e in eqs]
    txt = [sg.ring(0, ring_vars, 'dp')]
    ptxt = []
    for e in polys:
        ptxt.append(polytxt(e, LV))
    gmon = '*'.join(gvars + ['(%s)' % polytxt(gp, LV) for gp in gpolys])
    txt.append('ideal I = %s, w*%s-1;' % (', '.join(ptxt), gmon))
    txt.append('option(redSB); ideal G = std(I);')
    txt.append(sg.emit('unit', 'G[1]==1 && size(G)==1'))
    elim_all = '*'.join(['w'] + [v for v in ring_vars if v not in zv and v != 'w'])
    if zv:
        txt.append('ideal E2 = eliminate(G, %s);' % elim_all)
        txt.append(sg.emit('E2', 'E2'))
    if want_E1:
        elimp = '*'.join(['w'] + [v for v in ring_vars if v in PROFILES])
        txt.append('ideal E1 = eliminate(G, %s);' % elimp)
        txt.append(sg.emit('E1', 'E1'))
    res = sg.run('\n'.join(txt), timeout=timeout, max_rss_gb=1.5)
    if not res.ok:
        return {'status': 'unfinished', 'reason': res.reason, 'eqs': [(r, str(e)) for r, e in eqs]}
    vals = res.values
    out = {'eqs': [(r, str(e)) for r, e in eqs], 'ring': ring_vars, 'presolved': presolved}
    if vals['unit'].strip() == '1':
        out['status'] = 'excluded'
        out['how'] = 'unit ideal'
        return out
    out['status'] = 'survives'
    if zv:
        out['E2'] = vals['E2'].strip()
    if want_E1:
        out['E1'] = vals['E1'].strip()
    return out


def polytxt(e, LV):
    parts = []
    for ex, c in e.to_dict().items():
        mon = '*'.join('%s^%d' % (LV[i], ex[i]) if ex[i] > 1 else LV[i] for i in range(len(LV)) if ex[i] > 0)
        c = Fr(int(c.p), int(c.q)) if hasattr(c, 'p') else Fr(str(c))
        cs = '(%s)' % c
        parts.append(cs + ('*' + mon if mon else ''))
    return '+'.join(parts) if parts else '0'
