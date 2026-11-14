"""M16: jets of weakly quasisymmetric VACUUM fields at a point (class (b): C = u.B normalised to 1).

Bilinear witness system for (chi, u), chi harmonic, B = grad chi:
    div u = 0,   [u, B] = (u.grad)B - (B.grad)u = 0,   u.B - 1 = 0.
(With B a gradient: L_u B^flat = d(u.B), so S_u B = 0 and u(|B|^2) = 0 follow; this is RHB weak QS with C = 1.)
Identity: div[u,B] + B.grad(div u) = 0 (div B = 0): C(L-1,2) syzygies at level L.

Levels: chi_k (homogeneous degree k) has level k, u_k has level k+1.  Stage L = all unknowns of level <= L
(chi to degree L, u to degree L-1) and all equations of level <= L (div u, [u,B] to degree L-2; u.B - 1 to degree
L-1).  Every bilinear monomial of a level-L equation has level sum L+1, so stage L is affine in levels > L/2.

Arithmetic: float64 (p=None) or exact mod p (int64 residues).  Truncated power series in (x, y, z) about the base
point, monomials ordered by total degree.
"""
import itertools
from math import comb
import numpy as np

P = 67108859


def hom(d):
    """monomials of degree d, as exponent tuples, in a fixed order"""
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def inv(a, p):
    return pow(int(a) % p, p - 2, p)


class Ring:
    """Monomials up to degree N; multiplication tables; derivative maps; harmonic basis."""

    def __init__(self, N, p=None):
        self.N, self.p = N, p
        self.mons = [m for d in range(N + 1) for m in hom(d)]
        self.idx = {m: i for i, m in enumerate(self.mons)}
        self.n = len(self.mons)
        self.deg = np.array([sum(m) for m in self.mons])
        self.off = [comb(d + 2, 3) for d in range(N + 2)]          # start of the degree-d block
        I, J, K = [], [], []
        for i, mi in enumerate(self.mons):
            for j, mj in enumerate(self.mons):
                if sum(mi) + sum(mj) > N:
                    break
                I.append(i); J.append(j); K.append(self.idx[(mi[0] + mj[0], mi[1] + mj[1], mi[2] + mj[2])])
        self.I, self.J, self.K = np.array(I), np.array(J), np.array(K)
        # derivative index maps: d_k of monomial m -> m - e_k with factor m_k
        self.dsrc, self.ddst, self.dfac = [], [], []
        for k in range(3):
            src, dst, fac = [], [], []
            for i, m in enumerate(self.mons):
                if m[k] > 0:
                    mm = list(m); mm[k] -= 1
                    src.append(i); dst.append(self.idx[tuple(mm)]); fac.append(m[k])
            self.dsrc.append(np.array(src)); self.ddst.append(np.array(dst)); self.dfac.append(np.array(fac))
        self._H = None

    # ---- elementwise arithmetic
    def red(self, a):
        return a % self.p if self.p else a

    def zero(self):
        return np.zeros(self.n, dtype=np.int64 if self.p else float)

    def mul(self, a, b):
        if self.p:
            pr = (a[self.I] * b[self.J]) % self.p
            out = np.bincount(self.K, weights=pr.astype(float), minlength=self.n)
            return np.round(out).astype(np.int64) % self.p
        return np.bincount(self.K, weights=a[self.I] * b[self.J], minlength=self.n)

    def d(self, a, k):
        out = self.zero()
        out[self.ddst[k]] = a[self.dsrc[k]] * self.dfac[k]
        return self.red(out)

    def mulmat(self, a):
        """matrix of b -> a*b (truncated)"""
        M = np.zeros((self.n, self.n), dtype=np.int64 if self.p else float)
        if self.p:
            np.add.at(M, (self.K, self.J), a[self.I])
            return M % self.p
        np.add.at(M, (self.K, self.J), a[self.I])
        return M

    def dmat(self, k):
        M = np.zeros((self.n, self.n), dtype=np.int64 if self.p else float)
        M[self.ddst[k], self.dsrc[k]] = self.dfac[k]
        return M

    def inverse(self, a):
        """1/a as a truncated series (a[0] != 0)"""
        p = self.p
        b = self.zero()
        a0inv = inv(a[0], p) if p else 1.0 / a[0]
        b[0] = a0inv
        Ma = self.mulmat(a)
        for d in range(1, self.N + 1):
            s, e = self.off[d], self.off[d + 1]
            t = Ma[s:e] @ b
            if p:
                t = t % p
                b[s:e] = (-t * a0inv) % p
            else:
                b[s:e] = -t * a0inv
        return b

    # ---- harmonic polynomials: free monomials have z-exponent <= 1
    def harmonic_basis(self):
        """H (n x nf): column = harmonic polynomial with exactly one free monomial set to 1; plus degrees."""
        if self._H is not None:
            return self._H
        p = self.p
        free = [m for m in self.mons if m[2] <= 1]
        H = np.zeros((self.n, len(free)), dtype=np.int64 if p else float)
        for c, m in enumerate(free):
            H[self.idx[m], c] = 1
        for i, m in enumerate(self.mons):
            a_, b_, c_ = m
            if c_ < 2:
                continue
            row = np.zeros(len(free), dtype=np.int64 if p else float)
            for (aa, bb, fac) in ((a_ + 2, b_, (a_ + 2) * (a_ + 1)), (a_, b_ + 2, (b_ + 2) * (b_ + 1))):
                j = self.idx.get((aa, bb, c_ - 2))
                if j is not None:
                    row = row - fac * H[j]
            if p:
                H[i] = (row % p) * inv(c_ * (c_ - 1), p) % p
            else:
                H[i] = row / (c_ * (c_ - 1))
        self._H = (H, np.array([sum(m) for m in free]), free)
        return self._H

    def from_poly(self, f, shift=(0, 0, 0)):
        """sympy polynomial in x,y,z (rational coefficients) -> series about shift"""
        import sympy as sp
        x, y, z = sp.symbols('x y z')
        g = sp.Poly(sp.expand(f.subs({x: x + shift[0], y: y + shift[1], z: z + shift[2]})), x, y, z)
        a = self.zero()
        for (i, j, k), c in g.terms():
            if i + j + k <= self.N:
                c = sp.Rational(c)
                a[self.idx[(i, j, k)]] = (int(c.p) % self.p * inv(int(c.q), self.p) % self.p) if self.p else float(c)
        return a


class Stage:
    """Unknown/equation layout of stage L and the residual / Jacobian of the bilinear system."""

    def __init__(self, L, p=None, ring=None):
        self.L, self.p = L, p
        self.R = ring if ring is not None and ring.N == L else Ring(L, p)
        R = self.R
        H, hdeg, free = R.harmonic_basis()
        self.H = H
        # unknowns ordered by level: level k = chi_k free coeffs, then u_{k-1} (3 components)
        cols = []
        for k in range(1, L + 1):
            for c in np.nonzero(hdeg == k)[0]:
                cols.append(('chi', k, int(c)))
            for comp in range(3):
                for m in hom(k - 1):
                    cols.append(('u', k, comp, R.idx[m]))
        self.cols = cols
        self.nunk = len(cols)
        self.collev = np.array([c[1] for c in cols])
        self.chi_cols = [i for i, c in enumerate(cols) if c[0] == 'chi']
        self.chi_free = np.array([c[2] for c in cols if c[0] == 'chi'])
        self.u_cols = [[i for i, c in enumerate(cols) if c[0] == 'u' and c[2] == comp] for comp in range(3)]
        self.u_mon = [np.array([cols[i][3] for i in self.u_cols[comp]]) for comp in range(3)]
        # equations ordered by level: level L' : div (deg L'-2), br x,y,z (deg L'-2), dot (deg L'-1)
        rows = []
        for k in range(1, L + 1):
            if k >= 2:
                for m in hom(k - 2):
                    rows.append(('div', k, 0, R.idx[m]))
                for comp in range(3):
                    for m in hom(k - 2):
                        rows.append(('br', k, comp, R.idx[m]))
            for m in hom(k - 1):
                rows.append(('dot', k, 0, R.idx[m]))
        self.rows = rows
        self.neq = len(rows)
        self.rowlev = np.array([r[1] for r in rows])
        self._rsel = {}
        for name in ('div', 'br', 'dot'):
            for comp in range(3):
                ii = [i for i, r in enumerate(rows) if r[0] == name and r[2] == comp]
                if ii:
                    self._rsel[(name, comp)] = (np.array(ii), np.array([rows[i][3] for i in ii]))
        self._D = [R.dmat(k) for k in range(3)]

    # ---- unpack
    def fields(self, X):
        R = self.R
        fchi = np.zeros(self.H.shape[1], dtype=X.dtype)
        fchi[self.chi_free] = X[self.chi_cols]
        chi = self.H @ fchi
        if self.p:
            chi = chi % self.p
        u = []
        for comp in range(3):
            v = R.zero()
            v[self.u_mon[comp]] = X[self.u_cols[comp]]
            u.append(v)
        return chi, u

    def pack(self, chi, u):
        """inverse of fields (chi must be harmonic; only free coefficients are read)"""
        H, hdeg, free = self.R.harmonic_basis()
        X = np.zeros(self.nunk, dtype=np.int64 if self.p else float)
        fidx = np.array([self.R.idx[m] for m in free])
        X[self.chi_cols] = chi[fidx][self.chi_free]
        for comp in range(3):
            X[self.u_cols[comp]] = u[comp][self.u_mon[comp]]
        return X

    def equations(self, chi, u):
        R = self.R
        B = [R.d(chi, k) for k in range(3)]
        div = R.red(sum(R.d(u[k], k) for k in range(3)))
        br = []
        for i in range(3):
            t = R.zero()
            for j in range(3):
                t = t + R.mul(R.d(B[i], j), u[j]) - R.mul(B[j], R.d(u[i], j))
            br.append(R.red(t))
        dot = R.red(sum(R.mul(u[k], B[k]) for k in range(3)))
        dot[0] = dot[0] - 1
        return R.red(dot), div, br, B

    def residual(self, X):
        chi, u = self.fields(X)
        dot, div, br, _ = self.equations(chi, u)
        F = np.zeros(self.neq, dtype=X.dtype)
        ii, mm = self._rsel[('div', 0)]; F[ii] = div[mm]
        for comp in range(3):
            ii, mm = self._rsel[('br', comp)]; F[ii] = br[comp][mm]
        ii, mm = self._rsel[('dot', 0)]; F[ii] = dot[mm]
        return F

    def jacobian(self, X):
        """exact Jacobian (bilinear system), rows = equations, cols = unknowns"""
        R, p = self.R, self.p
        chi, u = self.fields(X)
        D = self._D
        mm = (lambda A, B_: (A @ B_) % p) if p else (lambda A, B_: A @ B_)
        B = [R.d(chi, k) for k in range(3)]
        Hc = self.H[:, self.chi_free]                     # chi free columns (in col order)
        dHc = [mm(D[k], Hc) for k in range(3)]
        J = np.zeros((self.neq, self.nunk), dtype=np.int64 if p else float)
        MB = [R.mulmat(B[k]) for k in range(3)]
        Mu = [R.mulmat(u[k]) for k in range(3)]
        Bgrad = sum(mm(MB[k], D[k]) for k in range(3))   # f -> B.grad f
        if p:
            Bgrad %= p
        # div
        ii, rm = self._rsel[('div', 0)]
        for comp in range(3):
            J[np.ix_(ii, self.u_cols[comp])] = D[comp][np.ix_(rm, self.u_mon[comp])]
        # br_i = sum_j (d_j B_i) u_j - B.grad u_i
        for i in range(3):
            ii, rm = self._rsel[('br', i)]
            # d/dchi: sum_j u_j d_j d_i chi - sum_j (d_j u_i) d_j chi
            t = sum(mm(Mu[j], mm(D[j], dHc[i])) for j in range(3))
            t = t - sum(mm(R.mulmat(R.d(u[i], j)), dHc[j]) for j in range(3))
            if p:
                t %= p
            J[np.ix_(ii, self.chi_cols)] = t[rm]
            for m_ in range(3):
                t = R.mulmat(R.d(B[i], m_))
                if m_ == i:
                    t = t - Bgrad
                if p:
                    t %= p
                J[np.ix_(ii, self.u_cols[m_])] = t[np.ix_(rm, self.u_mon[m_])]
        # dot = sum_k u_k B_k - 1
        ii, rm = self._rsel[('dot', 0)]
        t = sum(mm(Mu[k], dHc[k]) for k in range(3))
        if p:
            t %= p
        J[np.ix_(ii, self.chi_cols)] = t[rm]
        for k in range(3):
            J[np.ix_(ii, self.u_cols[k])] = MB[k][np.ix_(rm, self.u_mon[k])]
        return J % p if p else J

    def strain(self, X):
        """symmetric part of grad u, as 6 series (xx, yy, zz, xy, xz, yz)"""
        R = self.R
        chi, u = self.fields(X)
        g = [[R.d(u[i], j) for j in range(3)] for i in range(3)]
        h = (lambda a: a * inv(2, self.p) % self.p) if self.p else (lambda a: a / 2)
        return [g[0][0], g[1][1], g[2][2], h(R.red(g[0][1] + g[1][0])), h(R.red(g[0][2] + g[2][0])),
                h(R.red(g[1][2] + g[2][1]))]


# ---------------------------------------------------------------- exact linear algebra mod p
def rref(A, p=P):
    A = A.copy() % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        A[r] = A[r] * inv(A[r, c], p) % p
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r]) % p) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(A, p=P):
    if A.size == 0:
        return 0
    return len(rref(A, p)[1])


def nullspace(A, p=P):
    m, n = A.shape
    Rr, piv = rref(A, p)
    free = [c for c in range(n) if c not in set(piv)]
    Nm = np.zeros((n, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        Nm[f, j] = 1
        for i, c in enumerate(piv):
            Nm[c, j] = (-Rr[i, f]) % p
    return Nm


def solve_affine(A, b, p=P):
    """one solution x of A x = b mod p (None if inconsistent), and the nullspace"""
    m, n = A.shape
    Ab = np.hstack([A % p, (b % p).reshape(-1, 1)])
    Rr, piv = rref(Ab, p)
    if n in piv:
        return None, None
    x = np.zeros(n, dtype=np.int64)
    for i, c in enumerate(piv):
        x[c] = Rr[i, n]
    return x, nullspace(A, p)
