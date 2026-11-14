"""Jets of strong quasisymmetry without |B| (M14), formulation F1, exact mod p.

Unknowns: u, n (Cartesian power series at 0).  Equations (all polynomial, first order):
  Ea = n.n - 1,  Eb = S_u n  (S_u = sym grad u),  Ec = div u,  Ed = [u, n] = (u.grad) n - (n.grad) u.
Level l unknowns X_l = (u_{l+1}, n_l) (homogeneous parts).  Level-l equations: Ea, Eb, Ec at degree l and Ed at
degree l-1.  Their linear part in X_l is constant-coefficient (depends only on u_0, S_0 = sym grad u_1, n_0):
  u_{l+1} -> Eb: S(u_{l+1}) n_0, Ec: div u_{l+1};   n_l -> Ea: 2 n_0.n_l, Eb: S_0 n_l, Ed: (u_0.grad) n_l.
The right-hand side depends polynomially on X_{<l}.

Normalisation at level 0: n_0 = e_z, S_0 = diag(1, -1, 0) (scale of u), antisymmetric part of grad u_1 and u_0 free.
"""
import os
import sys
import itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M8'))
from zj import S3, P, inv_mod, rref, rank, kernel, left_kernel  # noqa: E402

H2 = inv_mod(2)


def hom(d):
    if d < 0:
        return []
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def zero(N):
    return S3.const(0, N)


class Jet:
    """u, n as lists of 3 S3 series truncated at degree N (u needs degree L+1, n degree L)."""

    def __init__(self, N):
        self.N = N
        self.u = [zero(N) for _ in range(3)]
        self.n = [zero(N) for _ in range(3)]

    def copy(self):
        J = Jet(self.N)
        J.u = [S3(a.a.copy(), self.N) for a in self.u]
        J.n = [S3(a.a.copy(), self.N) for a in self.n]
        return J

    # --------------------------------------------------------------- data access
    def u0(self):
        return [int(self.u[i].a[0, 0, 0]) for i in range(3)]

    def n0(self):
        return [int(self.n[i].a[0, 0, 0]) for i in range(3)]

    def grad_u1(self):
        G = np.zeros((3, 3), dtype=np.int64)
        for i in range(3):
            for j in range(3):
                e = [0, 0, 0]
                e[j] = 1
                G[i, j] = self.u[i].a[tuple(e)]
        return G

    def S0(self):
        G = self.grad_u1()
        return (G + G.T) * H2 % P

    def clear_level(self, l):
        """set X_m = 0 for m >= l (u of degree >= l+1, n of degree >= l)."""
        N = self.N
        i = np.arange(N + 1)
        deg = i[:, None, None] + i[None, :, None] + i[None, None, :]
        for c in range(3):
            self.u[c].a[deg >= l + 1] = 0
            self.n[c].a[deg >= l] = 0

    # --------------------------------------------------------------- equations
    def equations(self):
        u, n = self.u, self.n
        du = [[u[i].d(j) for j in range(3)] for i in range(3)]      # du[i][j] = d_j u_i
        dn = [[n[i].d(j) for j in range(3)] for i in range(3)]
        Ea = n[0] * n[0] + n[1] * n[1] + n[2] * n[2] - 1
        Eb = []
        for i in range(3):
            s = zero(self.N)
            for j in range(3):
                s = s + (du[i][j] + du[j][i]) * n[j]
            Eb.append(s * H2)
        Ec = du[0][0] + du[1][1] + du[2][2]
        Ed = []
        for i in range(3):
            s = zero(self.N)
            for j in range(3):
                s = s + u[j] * dn[i][j] - n[j] * du[i][j]
            Ed.append(s)
        return Ea, Eb, Ec, Ed


# ------------------------------------------------------------------- level structure
class Level:
    def __init__(self, l):
        self.l = l
        self.mu = hom(l + 1)     # u_{l+1}
        self.mn = hom(l)         # n_l
        self.r0 = hom(l)         # Ea, Eb, Ec rows
        self.r1 = hom(l - 1)     # Ed rows
        self.iu = {m: k for k, m in enumerate(self.mu)}
        self.inn = {m: k for k, m in enumerate(self.mn)}
        self.ir0 = {m: k for k, m in enumerate(self.r0)}
        self.ir1 = {m: k for k, m in enumerate(self.r1)}
        nu, nn = len(self.mu), len(self.mn)
        self.ncol = 3 * nu + 3 * nn
        n0, n1 = len(self.r0), len(self.r1)
        # row blocks: Ea (n0), Eb_i (3 n0), Ec (n0), Ed_i (3 n1)
        self.offA = 0
        self.offB = n0
        self.offC = 4 * n0
        self.offD = 5 * n0
        self.nrow = 5 * n0 + 3 * n1

    def colu(self, c, m):
        return c * len(self.mu) + self.iu[m]

    def coln(self, c, m):
        return 3 * len(self.mu) + c * len(self.mn) + self.inn[m]

    def rowB(self, i, m):
        return self.offB + i * len(self.r0) + self.ir0[m]

    def rowD(self, i, m):
        return self.offD + i * len(self.r1) + self.ir1[m]

    def symbol(self, u0, S0, n0):
        M = np.zeros((self.nrow, self.ncol), dtype=np.int64)
        l = self.l
        for c in range(3):
            for m in self.mu:
                col = self.colu(c, m)
                for j in range(3):
                    if m[j] == 0:
                        continue
                    mm = list(m)
                    mm[j] -= 1
                    mm = tuple(mm)
                    # Eb_i += 1/2 (n0_c d_i x^m + delta_ic (n0.grad) x^m)
                    M[self.rowB(j, mm), col] += H2 * n0[c] * m[j]
                    M[self.rowB(c, mm), col] += H2 * n0[j] * m[j]
                    if j == c:
                        M[self.offC + self.ir0[mm], col] += m[j]
                M[:, col] %= P
        for c in range(3):
            for m in self.mn:
                col = self.coln(c, m)
                M[self.offA + self.ir0[m], col] += 2 * n0[c]
                for i in range(3):
                    M[self.rowB(i, m), col] += S0[i, c]
                if l >= 1:
                    for j in range(3):
                        if m[j] == 0:
                            continue
                        mm = list(m)
                        mm[j] -= 1
                        M[self.rowD(c, tuple(mm)), col] += u0[j] * m[j]
                M[:, col] %= P
        return M % P

    def rhs(self, J):
        """residual of the level-l equations with X_{>=l} = 0 (J must have X_{>=l} zero)."""
        Ea, Eb, Ec, Ed = J.equations()
        r = np.zeros(self.nrow, dtype=np.int64)
        for m in self.r0:
            r[self.offA + self.ir0[m]] = Ea.a[m]
            for i in range(3):
                r[self.rowB(i, m)] = Eb[i].a[m]
            r[self.offC + self.ir0[m]] = Ec.a[m]
        for m in self.r1:
            for i in range(3):
                r[self.rowD(i, m)] = Ed[i].a[m]
        return r % P

    def write(self, J, x):
        for c in range(3):
            for m in self.mu:
                J.u[c].a[m] = x[self.colu(c, m)] % P
            for m in self.mn:
                J.n[c].a[m] = x[self.coln(c, m)] % P

    def read(self, J):
        x = np.zeros(self.ncol, dtype=np.int64)
        for c in range(3):
            for m in self.mu:
                x[self.colu(c, m)] = J.u[c].a[m]
            for m in self.mn:
                x[self.coln(c, m)] = J.n[c].a[m]
        return x % P


def level0(J, rng, u0=None, A=None):
    """n_0 = e_z, grad u_1 = diag(1,-1,0) + antisym(A), u_0 random (or given)."""
    J.n[2].a[0, 0, 0] = 1
    if u0 is None:
        u0 = rng.integers(1, P, size=3)
    if A is None:
        A = rng.integers(0, P, size=3)
    for i in range(3):
        J.u[i].a[0, 0, 0] = int(u0[i]) % P
    G = np.zeros((3, 3), dtype=np.int64)
    G[0, 0], G[1, 1] = 1, P - 1
    G[0, 1], G[1, 0] = A[0], -A[0]
    G[0, 2], G[2, 0] = A[1], -A[1]
    G[1, 2], G[2, 1] = A[2], -A[2]
    G %= P
    for i in range(3):
        for j in range(3):
            e = [0, 0, 0]
            e[j] = 1
            J.u[i].a[tuple(e)] = G[i, j]


def solve_affine(M, b, rng, particular_only=False):
    """random solution of M x = b (mod P) or None; also returns rank and the free-dim."""
    m, k = M.shape
    Ab = np.hstack([M % P, (b % P)[:, None]])
    r, piv, R = rref(Ab.copy())
    if k in piv:
        return None, r - 1, None
    free = [c for c in range(k) if c not in set(piv)]
    x = np.zeros(k, dtype=np.int64)
    if not particular_only:
        for c in free:
            x[c] = int(rng.integers(0, P))
    for i, pc in enumerate(piv):
        x[pc] = (R[i, k] - int(np.dot(R[i, free] % P, x[free] % P) % P)) % P
    return x % P, r, len(free)


def invariants0(J):
    """twist n.curl n, |kappa|^2 (as kappa.kappa), div n at 0 (mod P)."""
    n = J.n
    dn = [[int(n[i].d(j).a[0, 0, 0]) for j in range(3)] for i in range(3)]   # d_j n_i at 0
    n0 = J.n0()
    curl = [dn[2][1] - dn[1][2], dn[0][2] - dn[2][0], dn[1][0] - dn[0][1]]
    tw = sum(n0[i] * curl[i] for i in range(3)) % P
    kap = [sum(n0[j] * dn[i][j] for j in range(3)) % P for i in range(3)]
    k2 = sum(k * k for k in kap) % P
    dv = (dn[0][0] + dn[1][1] + dn[2][2]) % P
    return tw, k2, dv, kap


# ------------------------------------------------------------------- exact linearisation (Jacobian) at a jet
def shift(series_a, m, N):
    """array of x^m * series (truncated at degree N)."""
    out = np.zeros_like(series_a)
    i, j, k = m
    if i > N or j > N or k > N:
        return out
    out[i:, j:, k:] = series_a[:N + 1 - i, :N + 1 - j, :N + 1 - k]
    out[~S3.mask(N)] = 0
    return out


def mono(m, N):
    a = np.zeros((N + 1,) * 3, dtype=np.int64)
    if sum(m) <= N:
        a[m] = 1
    return a


def dmono(m, j):
    """(coef, exponent) of d_j x^m, or (0, None)."""
    if m[j] == 0:
        return 0, None
    mm = list(m)
    mm[j] -= 1
    return m[j], tuple(mm)


class Rows:
    """selection of equation coefficients: for each level l in levels: Ea,Eb,Ec at degree l, Ed at degree l-1."""

    def __init__(self, levels):
        self.items = []     # (eq, comp, mono)
        for l in levels:
            for m in hom(l):
                self.items.append(('A', 0, m))
            for i in range(3):
                for m in hom(l):
                    self.items.append(('B', i, m))
            for m in hom(l):
                self.items.append(('C', 0, m))
            for i in range(3):
                for m in hom(l - 1):
                    self.items.append(('D', i, m))
        self.n = len(self.items)

    def extract(self, Ea, Eb, Ec, Ed):
        v = np.zeros(self.n, dtype=np.int64)
        for k, (e, i, m) in enumerate(self.items):
            if e == 'A':
                v[k] = Ea[m] if not isinstance(Ea, S3) else Ea.a[m]
            elif e == 'B':
                v[k] = Eb[i].a[m] if isinstance(Eb[i], S3) else Eb[i][m]
            elif e == 'C':
                v[k] = Ec.a[m] if isinstance(Ec, S3) else Ec[m]
            else:
                v[k] = Ed[i].a[m] if isinstance(Ed[i], S3) else Ed[i][m]
        return v % P


class Cols:
    """unknowns: X_l = (u_{l+1}, n_l) for l in levels."""

    def __init__(self, levels):
        self.items = []     # ('u'|'n', comp, mono); level -1 = u_0 only
        for l in levels:
            if l == -1:
                for c in range(3):
                    self.items.append(('u', c, (0, 0, 0)))
                continue
            for c in range(3):
                for m in hom(l + 1):
                    self.items.append(('u', c, m))
            for c in range(3):
                for m in hom(l):
                    self.items.append(('n', c, m))
        self.n = len(self.items)

    def write(self, J, x):
        for k, (w, c, m) in enumerate(self.items):
            (J.u if w == 'u' else J.n)[c].a[m] = int(x[k]) % P

    def read(self, J):
        return np.array([int((J.u if w == 'u' else J.n)[c].a[m]) for (w, c, m) in self.items], dtype=np.int64)


def jacobian(J, rows, cols):
    """exact d(rows)/d(cols) at J (all products of series exact up to degree J.N)."""
    N = J.N
    u, n = [a.a for a in J.u], [a.a for a in J.n]
    du = [[J.u[i].d(j).a for j in range(3)] for i in range(3)]
    dn = [[J.n[i].d(j).a for j in range(3)] for i in range(3)]
    # S(u)_ic
    Su = [[(du[i][c] + du[c][i]) * H2 % P for c in range(3)] for i in range(3)]
    Jm = np.zeros((rows.n, cols.n), dtype=np.int64)
    Z = np.zeros((N + 1,) * 3, dtype=np.int64)
    for k, (w, c, m) in enumerate(cols.items):
        Ea = Z
        Eb = [Z, Z, Z]
        Ec = Z
        Ed = [Z, Z, Z]
        if w == 'u':
            # dEb_i = 1/2 (n_c d_i x^m + delta_ic sum_j n_j d_j x^m)
            Eb = [Z.copy() for _ in range(3)]
            Ed = [Z.copy() for _ in range(3)]
            for j in range(3):
                cf, mm = dmono(m, j)
                if cf == 0:
                    continue
                Eb[j] = (Eb[j] + H2 * cf * shift(n[c], mm, N)) % P
                Eb[c] = (Eb[c] + H2 * cf * shift(n[j], mm, N)) % P
                # dEd_c -= n_j d_j x^m
                Ed[c] = (Ed[c] - cf * shift(n[j], mm, N)) % P
            cf, mm = dmono(m, c)
            Ec = (cf * mono(mm, N)) % P if cf else Z
            # dEd_i += x^m d_c n_i
            for i in range(3):
                Ed[i] = (Ed[i] + shift(dn[i][c], m, N)) % P
        else:
            Ea = 2 * shift(n[c], m, N) % P
            Eb = [shift(Su[i][c], m, N) for i in range(3)]
            Ed = [Z.copy() for _ in range(3)]
            for j in range(3):
                cf, mm = dmono(m, j)
                if cf == 0:
                    continue
                Ed[c] = (Ed[c] + cf * shift(u[j], mm, N)) % P
            for i in range(3):
                Ed[i] = (Ed[i] - shift(du[i][c], m, N)) % P
        Jm[:, k] = rows.extract(Ea, Eb, Ec, Ed)
    return Jm % P


def residual(J, rows):
    Ea, Eb, Ec, Ed = J.equations()
    return rows.extract(Ea, Eb, Ec, Ed)
