"""M19: jets at a point of the Cartesian ONE-SYSTEM for quasisymmetric MHS (SEARCH_INSTRUCTIONS, "one system"):

    unknowns  B (vector), p (scalar), profiles C(p) = sum c_k p^k, D(p) = sum d_k p^k   (base point 0, p(0) = 0)
    u := (C(p) B + grad p x B) / F,   F = |B|^2,   J = curl B
    E1 := J + u + D(p) B = 0     (3)
    E2 := div B = 0
    E3 := B.grad p = 0
    Q  := u.grad F = 0           (quasisymmetry; a first-order consequence of E1-E3, see theorem.md, identity (I1))

Levels: p_k (degree k) -> k, B_k -> k+1, c_k -> k+1, d_k -> k+2.
Stage L = unknowns of level <= L and the equations of level <= L:  E1, E2, Q at degree <= L-2, E3 at degree <= L-1.
Weight w = level - 1: every monomial of a level-L row has total weight <= L-1, so stage L is affine in levels > (L+1)/2.

Arithmetic: exact mod p (P = 67108859) via swarm/M16/vj.Ring (read-only import), or float64 (p=None).
"""
import os
import sys
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
from vj import Ring, hom, inv, rank, nullspace, solve_affine, rref, P  # noqa: E402,F401


class Cart:
    def __init__(self, L, p=P, ring=None):
        self.L, self.p = L, p
        self.R = ring if (ring is not None and ring.N == L) else Ring(L, p)
        R = self.R
        cols = []
        for k in range(1, L + 1):
            for m in hom(k):
                cols.append(('p', k, 0, R.idx[m]))
            for comp in range(3):
                for m in hom(k - 1):
                    cols.append(('B', k, comp, R.idx[m]))
            cols.append(('c', k, 0, k - 1))
            if k >= 2:
                cols.append(('d', k, 0, k - 2))
        self.cols = cols
        self.nunk = len(cols)
        self.collev = np.array([c[1] for c in cols])
        rows = []
        for k in range(1, L + 1):
            if k >= 2:
                for comp in range(3):
                    for m in hom(k - 2):
                        rows.append(('E1', k, comp, R.idx[m]))
                for m in hom(k - 2):
                    rows.append(('E2', k, 0, R.idx[m]))
                for m in hom(k - 2):
                    rows.append(('Q', k, 0, R.idx[m]))
            for m in hom(k - 1):
                rows.append(('E3', k, 0, R.idx[m]))
        self.rows = rows
        self.neq = len(rows)
        self.rowlev = np.array([r[1] for r in rows])
        # selectors
        self._csel = {}
        for name in ('p', 'B', 'c', 'd'):
            for comp in range(3):
                ii = [i for i, c in enumerate(cols) if c[0] == name and c[2] == comp]
                if ii:
                    self._csel[(name, comp)] = (np.array(ii), np.array([cols[i][3] for i in ii]))
        self._rsel = {}
        for name in ('E1', 'E2', 'E3', 'Q'):
            for comp in range(3):
                ii = [i for i, r in enumerate(rows) if r[0] == name and r[2] == comp]
                if ii:
                    self._rsel[(name, comp)] = (np.array(ii), np.array([rows[i][3] for i in ii]))
        self.dt = np.int64 if p else float

    # ------------------------------------------------------------------ helpers
    def red(self, a):
        return a % self.p if self.p else a

    def sc(self, c, a):
        """scalar * series"""
        return self.red(int(c) * a) if self.p else c * a

    def unpack(self, X):
        R = self.R
        p_ = R.zero()
        ii, mm = self._csel[('p', 0)]
        p_[mm] = X[ii]
        B = []
        for comp in range(3):
            v = R.zero()
            ii, mm = self._csel[('B', comp)]
            v[mm] = X[ii]
            B.append(v)
        cv = np.zeros(self.L + 1, dtype=self.dt)
        ii, kk = self._csel[('c', 0)]
        cv[kk] = X[ii]
        dv = np.zeros(self.L + 1, dtype=self.dt)
        ii, kk = self._csel[('d', 0)]
        dv[kk] = X[ii]
        return p_, B, cv, dv

    def pack(self, p_, B, cv, dv):
        X = np.zeros(self.nunk, dtype=self.dt)
        ii, mm = self._csel[('p', 0)]
        X[ii] = p_[mm]
        for comp in range(3):
            ii, mm = self._csel[('B', comp)]
            X[ii] = B[comp][mm]
        ii, kk = self._csel[('c', 0)]
        X[ii] = cv[kk]
        ii, kk = self._csel[('d', 0)]
        X[ii] = dv[kk]
        return X

    def compose(self, coef, ppow):
        """sum_k coef[k] p^k"""
        R = self.R
        out = R.zero()
        for k in range(len(coef)):
            if coef[k]:
                out = out + (int(coef[k]) * ppow[k] if self.p else coef[k] * ppow[k])
        return self.red(out)

    def grad(self, f):
        return [self.R.d(f, k) for k in range(3)]

    def div(self, V):
        return self.red(sum(self.R.d(V[k], k) for k in range(3)))

    def curl(self, V):
        d = self.R.d
        return [self.red(d(V[2], 1) - d(V[1], 2)), self.red(d(V[0], 2) - d(V[2], 0)),
                self.red(d(V[1], 0) - d(V[0], 1))]

    def dot(self, A, B):
        return self.red(sum(self.R.mul(A[k], B[k]) for k in range(3)))

    def cross(self, A, B):
        m = self.R.mul
        return [self.red(m(A[1], B[2]) - m(A[2], B[1])), self.red(m(A[2], B[0]) - m(A[0], B[2])),
                self.red(m(A[0], B[1]) - m(A[1], B[0]))]

    def lap(self, f):
        d = self.R.d
        return self.red(sum(d(d(f, k), k) for k in range(3)))

    def adv(self, V, f):
        """V.grad f"""
        return self.dot(V, self.grad(f))

    # ------------------------------------------------------------------ fields and equations
    def fields(self, X):
        R = self.R
        p_, B, cv, dv = self.unpack(X)
        ppow = [R.zero()]
        ppow[0][0] = 1
        for k in range(1, self.L + 1):
            ppow.append(R.mul(ppow[-1], p_))
        C = self.compose(cv, ppow)
        D = self.compose(dv, ppow)
        dC = self.compose([k * cv[k] for k in range(1, self.L + 1)] + [0], ppow)
        dD = self.compose([k * dv[k] for k in range(1, self.L + 1)] + [0], ppow)
        F = self.dot(B, B)
        Fi = R.inverse(F)
        gp = self.grad(p_)
        gxB = self.cross(gp, B)
        u = [R.mul(self.red(R.mul(C, B[k]) + gxB[k]), Fi) for k in range(3)]
        J = self.curl(B)
        E1 = [self.red(J[k] + u[k] + R.mul(D, B[k])) for k in range(3)]
        E2 = self.div(B)
        E3 = self.dot(B, gp)
        Q = self.adv(u, F)
        return dict(p=p_, B=B, cv=cv, dv=dv, C=C, D=D, dC=dC, dD=dD, F=F, Fi=Fi, gp=gp, u=u, J=J,
                    E1=E1, E2=E2, E3=E3, Q=Q)

    def residual(self, X, f=None):
        f = f or self.fields(X)
        out = np.zeros(self.neq, dtype=self.dt)
        for comp in range(3):
            ii, mm = self._rsel[('E1', comp)]
            out[ii] = f['E1'][comp][mm]
        for name in ('E2', 'E3', 'Q'):
            ii, mm = self._rsel[(name, 0)]
            out[ii] = f[name][mm]
        return out

    def phi(self, X, f=None):
        """Phi = [Lap, u.grad] F + 2 u.grad(|grad B|^2 + D B.J + B.curl u)   (manifest form)"""
        R = self.R
        f = f or self.fields(X)
        u, F, B, J, D = f['u'], f['F'], f['B'], f['J'], f['D']
        d = R.d
        t1 = self.red(sum(R.mul(self.lap(u[j]), d(F, j)) for j in range(3)))
        t2 = self.red(sum(R.mul(d(u[j], i), d(d(F, i), j)) for i in range(3) for j in range(3)))
        gB2 = self.red(sum(R.mul(d(B[j], i), d(B[j], i)) for i in range(3) for j in range(3)))
        s = self.red(gB2 + R.mul(D, self.dot(B, J)) + self.dot(B, self.curl(u)))
        return self.red(t1 + 2 * t2 + 2 * self.adv(u, s))

    def phi_alt(self, X, f=None):
        """Lap Q - 2 u.grad[(B.grad) E2 - B.curl E1]   (identity (I2): equals phi)"""
        f = f or self.fields(X)
        u, B = f['u'], f['B']
        w = self.red(self.adv(B, f['E2']) - self.dot(B, self.curl(f['E1'])))
        return self.red(self.lap(f['Q']) - 2 * self.adv(u, w))

    def q_identity_rhs(self, X, f=None):
        """-F div E1 - grad p.E1 + (C + F D) E2 + (C' + D + C/F + F D') E3   (identity (I1): equals Q)"""
        R = self.R
        f = f or self.fields(X)
        F, E1, E2, E3, C, D = f['F'], f['E1'], f['E2'], f['E3'], f['C'], f['D']
        a = self.red(-R.mul(F, self.div(E1)) - self.dot(f['gp'], E1) + R.mul(self.red(C + R.mul(F, D)), E2))
        coef = self.red(f['dC'] + D + R.mul(C, f['Fi']) + R.mul(F, f['dD']))
        return self.red(a + R.mul(coef, E3))

    # ------------------------------------------------------------------ blocks and linear algebra
    def level_rows(self, L):
        return np.nonzero(self.rowlev == L)[0]

    def level_cols(self, L):
        return np.nonzero(self.collev == L)[0]

    def block(self, X, rlev, clev, base=None):
        """d(rows of level rlev)/d(cols of level clev) by exact differences (valid where the rows are affine in
        those columns, e.g. rlev = clev >= 2, or clev > (rlev+1)/2)."""
        ri, ci = self.level_rows(rlev), self.level_cols(clev)
        r0 = self.residual(X)[ri] if base is None else base[ri]
        M = np.zeros((len(ri), len(ci)), dtype=self.dt)
        for j, c in enumerate(ci):
            Y = X.copy()
            Y[c] = Y[c] + 1
            M[:, j] = self.red(self.residual(Y)[ri] - r0)
        return M

    def eq_series(self, Evec, L):
        """level-L equation values (in level_rows(L) order) -> series e1[3], e2, e3, q"""
        R = self.R
        e1 = [R.zero() for _ in range(3)]
        e2, e3, q = R.zero(), R.zero(), R.zero()
        for k, i in enumerate(self.level_rows(L)):
            name, lev, comp, m = self.rows[i]
            if name == 'E1':
                e1[comp][m] = Evec[k]
            elif name == 'E2':
                e2[m] = Evec[k]
            elif name == 'E3':
                e3[m] = Evec[k]
            else:
                q[m] = Evec[k]
        return e1, e2, e3, q

    def deg_part(self, f, d):
        R = self.R
        return np.array([f[R.idx[m]] for m in hom(d)], dtype=self.dt)

    def ccal_matrix(self, B0, u0, L):
        """E_L -> [Lap q - 2 (u0.grad)((B0.grad) e2 - B0.curl e1)]_{L-4}"""
        n = len(self.level_rows(L))
        M = np.zeros((comb(L - 2, 2), n), dtype=self.dt)
        R = self.R
        for k in range(n):
            Ev = np.zeros(n, dtype=self.dt)
            Ev[k] = 1
            e1, e2, e3, q = self.eq_series(Ev, L)
            ce = self.curl(e1)
            w = self.red(sum(self.sc(B0[i], R.d(e2, i)) for i in range(3)) - sum(self.sc(B0[i], ce[i]) for i in range(3)))
            uw = self.red(sum(self.sc(u0[i], R.d(w, i)) for i in range(3)))
            c = self.red(self.lap(q) - 2 * uw)
            M[:, k] = self.deg_part(c, L - 4)
        return self.red(M)

    def syz_matrix(self, L):
        """E_L -> [div e1]_{L-3}"""
        n = len(self.level_rows(L))
        M = np.zeros((comb(L - 1, 2), n), dtype=self.dt)
        for k in range(n):
            Ev = np.zeros(n, dtype=self.dt)
            Ev[k] = 1
            e1, e2, e3, q = self.eq_series(Ev, L)
            M[:, k] = self.deg_part(self.div(e1), L - 3)
        return self.red(M)


def base_point(S, rng, B0=None, g0=None, c0=None):
    """level-1 data with B0.g0 = 0 (E3 at degree 0); everything else zero"""
    p = S.p
    X = np.zeros(S.nunk, dtype=np.int64)
    if B0 is None:
        B0 = [int(v) for v in rng.integers(1, p, 3)]
    if g0 is None:
        t = [int(v) for v in rng.integers(1, p, 2)]
        # g0 = (t0, t1, g2) with B0.g0 = 0
        g2 = (-(B0[0] * t[0] + B0[1] * t[1]) * inv(B0[2], p)) % p
        g0 = [t[0], t[1], g2]
    if c0 is None:
        c0 = int(rng.integers(1, p))
    R = S.R
    for i, c in enumerate(S.cols):
        if c[1] != 1:
            continue
        if c[0] == 'p':
            m = R.mons[c[3]]
            X[i] = g0[m.index(1)]
        elif c[0] == 'B':
            X[i] = B0[c[2]]
        elif c[0] == 'c':
            X[i] = c0
    return X % p, B0, g0, c0


def u0_of(B0, g0, c0, p=P):
    F0 = sum(b * b for b in B0) % p
    gxB = [(g0[1] * B0[2] - g0[2] * B0[1]), (g0[2] * B0[0] - g0[0] * B0[2]), (g0[0] * B0[1] - g0[1] * B0[0])]
    Fi = inv(F0, p)
    return [((c0 * B0[k] + gxB[k]) * Fi) % p for k in range(3)]
