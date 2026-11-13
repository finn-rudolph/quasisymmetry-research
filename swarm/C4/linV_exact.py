"""EXACT (rational arithmetic) version of linV.py: infinitesimal rigidity of strong quasisymmetry without
force balance at an explicit Killing-symmetric seed.

System for v (Taylor polynomial of degree N at the rational point x0), imposed to degree N-1:
    div v = 0,   (B0.grad) v + (grad v) B0 = 0,
B0 = xi x grad Psi + C xi  (xi = (-y,x,0)), Psi and C polynomials with rational coefficients (only the direction
of B0 matters).  Output: d(K) = dim of K-jets of solutions = n_low(K) - #pivots in columns of degree <= K, from
one exact row reduction with columns ordered by decreasing degree.  d(1) = 6 means: every solution has a
Killing 1-jet at x0, i.e. S_v(x0) = 0.

Run: swarm/sw run C4 swarm/C4/linV_exact.py [N] [seed: gen|cconst|helical]
"""
import sys, itertools, time
from fractions import Fraction as Fr
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ, QQ


def seed_poly(kind):
    x, y, z = sp.symbols('x y z')
    s = x**2 + y**2
    R = sp.Rational
    Psi = R(7, 10) * s - R(3, 10) * s**2 + R(9, 10) * z**2 + R(1, 5) * s * z - R(2, 5) * s * z**2 + R(3, 20) * z**3
    if kind == "gen":
        C = R(13, 10) + R(2, 5) * s - R(3, 5) * z + R(1, 4) * z**2 + R(3, 10) * s * z
    elif kind == "cconst":
        C = R(13, 10)
    elif kind == "pol":
        C = sp.Integer(0)
    elif kind == "trans":
        # translation-symmetric seed B0 = zhat x grad Psi(x,y) + C(x,y) zhat
        Psi2 = R(1, 2) * x**2 + R(4, 5) * y**2 + R(3, 10) * x**2 * y - R(1, 5) * x * y**3
        C2 = 1 + R(3, 10) * x * y + R(1, 5) * x**2 - R(1, 4) * y**3
        B0 = [-sp.diff(Psi2, y), sp.diff(Psi2, x), C2]
        return [sp.expand(b) for b in B0], (x, y, z), (R(21, 20), R(31, 100), R(17, 100))
    elif kind == "helical":
        # helical seed, xi = e_z + k(-y,x,0), k = 3/5; invariants s and q = Re[(x+iy)^2 e^{-2ikz}];
        # exact 12-jet at z0 = 0 through the Taylor polynomials of cos, sin (rational coefficients)
        k = R(3, 5)
        cz = sum((-1)**j * (2 * k * z)**(2 * j) / sp.factorial(2 * j) for j in range(7))
        sz = sum((-1)**j * (2 * k * z)**(2 * j + 1) / sp.factorial(2 * j + 1) for j in range(7))
        q = (x**2 - y**2) * cz + 2 * x * y * sz
        Psi2 = R(1, 2) * s + R(1, 5) * s**2 + R(3, 10) * q
        C2 = -1 + R(3, 10) * s + R(1, 5) * q
        xi = sp.Matrix([-k * y, k * x, 1])
        g = sp.Matrix([sp.diff(Psi2, v) for v in (x, y, z)])
        B0 = xi.cross(g) + C2 * xi
        return [sp.expand(b) for b in B0], (x, y, z), (R(21, 20), R(31, 100), sp.Integer(0))
    else:
        raise ValueError(kind)
    xi = sp.Matrix([-y, x, 0])
    g = sp.Matrix([sp.diff(Psi, v) for v in (x, y, z)])
    B0 = xi.cross(g) + C * xi
    x0 = (R(21, 20), R(31, 100), R(17, 100))
    return [sp.expand(b) for b in B0], (x, y, z), x0


def local_poly(expr, vars_, x0, N):
    """dict monomial -> Fraction of expr(x0 + d), truncated at degree N."""
    d = sp.symbols('d1 d2 d3')
    e = sp.expand(expr.subs({vars_[i]: x0[i] + d[i] for i in range(3)}, simultaneous=True))
    if e == 0:
        return {}
    P = sp.Poly(e, *d)
    out = {}
    for mon, c in P.terms():
        if sum(mon) <= N:
            out[mon] = Fr(int(c.p), int(c.q))
    return out


def build(N, kind):
    B0s, vars_, x0 = seed_poly(kind)
    B0 = [local_poly(b, vars_, x0, N) for b in B0s]
    monos = sorted((m for m in itertools.product(range(N + 1), repeat=3) if sum(m) <= N), key=lambda m: (-sum(m), m))
    col = {(i, m): k for k, (m, i) in enumerate(((m, i) for m in monos for i in range(3)))}
    coldeg = [0] * len(col)
    for (i, m), k in col.items():
        coldeg[k] = sum(m)
    emonos = [m for m in itertools.product(range(N), repeat=3) if sum(m) <= N - 1]
    row = {(a, m): k for k, (a, m) in enumerate(((a, m) for a in range(4) for m in emonos))}
    rows = [dict() for _ in range(len(row))]

    def add(a, m, c, k):
        if sum(m) <= N - 1:
            r = rows[row[(a, m)]]
            r[k] = r.get(k, Fr(0)) + c

    def dec(m, j):
        return tuple(m[t] - (1 if t == j else 0) for t in range(3))

    for (i, m), k in col.items():
        # div v: d_i d^m
        if m[i] > 0:
            add(3, dec(m, i), Fr(m[i]), k)
        # eq_i gets (B0.grad) v_i = sum_j B0_j m_j d^{m-e_j}
        for j in range(3):
            if m[j] > 0:
                mm = dec(m, j)
                for bm, bc in B0[j].items():
                    add(i, tuple(mm[t] + bm[t] for t in range(3)), bc * m[j], k)
        # eq_a gets (d_a v_i) B0_i
        for a in range(3):
            if m[a] > 0:
                mm = dec(m, a)
                for bm, bc in B0[i].items():
                    add(a, tuple(mm[t] + bm[t] for t in range(3)), bc * m[a], k)
    return rows, len(col), coldeg


def exact_counts(N, kind):
    t0 = time.time()
    rows, ncol, coldeg = build(N, kind)
    # integer rows
    import math
    dense = []
    for r in rows:
        if not r:
            continue
        den = 1
        for c in r.values():
            den = den * c.denominator // math.gcd(den, c.denominator)
        dr = [0] * ncol
        for k, c in r.items():
            dr[k] = int(c * den)
        g = 0
        for v in dr:
            g = math.gcd(g, abs(v))
        if g == 0:
            continue
        dense.append([v // g for v in dr])
    M = DomainMatrix(dense, (len(dense), ncol), ZZ).to_sparse()
    Rr, den, pivots = M.rref_den()
    rank = len(pivots)
    print(f"seed {kind}, N={N}: {len(dense)} equations, {ncol} unknowns, exact rank {rank}, kernel {ncol - rank}"
          f"  ({time.time() - t0:.0f} s)")
    for K in range(0, N - 1):
        nlow = sum(1 for dgr in coldeg if dgr <= K)
        plow = sum(1 for p in pivots if coldeg[p] <= K)
        print(f"   K={K}: d = {nlow - plow}")
    return pivots


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    kinds = sys.argv[2].split(",") if len(sys.argv) > 2 else ["gen"]
    for kind in kinds:
        exact_counts(N, kind)
