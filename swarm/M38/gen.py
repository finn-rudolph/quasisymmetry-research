"""M38 gen: stage-L jets of the vacuum witness system E (guide Def. 4.1) at a GENERIC point, in kernel coordinates.

System (rows, columns, integer structure constants): M36's JetSys, imported read-only; here columns and rows are
re-ordered by level (internal order).  to_jetsys(X) gives the coefficient vector in JetSys order.
Normal form: B0 = e_z, u0 = (a, 0, 1); dilation fixed by |S(0)| = 1 (unit=True).
Parameters  p = (a, H11, H12, H13, H23, theta, omega ; c_3 ; ... ; c_Lc),  c_n = n+5 free coefficients of level n
(chosen per chart by a pivoted QR of the symbol kernel at a reference value of a; chart 'x' = structural choice
u_x[x^i y^(n-1-i)], u_y[x^(n-1)], chi[x^n], chi[x^(n-1) y], chi[x^(n-1) z], chi[x^(n-2) y z], good for a < 1.5).
Level 2:  H33 = -a H13, H22 = -H11 + a H13, U = grad u(0) = [[s, t-om, v1],[t+om, -s, v2],[-v1,-v2,0]], v = H u0,
          (s, t) = (cos theta, sin theta)   [unit=False: (s, t) are two parameters, p2 has 8 entries].
Level n >= 3: the pivot rows (all rows except br_z with z-exponent >= 1 and dot with z-exponent >= 3) are solved for
the dependent coefficients by a square linear solve; conditions q_n = C_n R_n(X), C_n = Laplace(d_z e_dot + e_br,z)
(M18 Lemma 1: on a stage-(n-1) jet q_n = [Laplace(u.grad F)]_(n-4)), n = 4..L.
X is a stage-L jet  <=>  q_4 = ... = q_L = 0; checked against JetSys.residual in v1_engine_check.py.
"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = os.environ.get('M38_THREADS', '1')      # one BLAS thread: 10x faster on these small blocks
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M36'))
import numpy as np
from scipy.linalg import lu_factor, lu_solve, qr
from math import factorial
from jetsys import JetSys, monomials, add, E3


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


class Gen:
    def __init__(self, L, cplx=False, unit=True, aref=None):
        self.L = L
        self.S = S = JetSys(L)
        self.dt = complex if cplx else float
        self.cplx = cplx
        self.unit = unit
        self.N, self.M = N, M = S.n, S.m
        # ---- column order by level; row order by level, pivot rows first
        self.cperm = np.argsort(S.collev, kind='stable')          # X_int = X_jetsys[cperm]
        self.cinv = np.argsort(self.cperm)
        self.lev = S.collev[self.cperm]
        ispiv = np.ones(M, dtype=bool)
        for r, (kind, m, lv) in enumerate(S.rows):
            if lv >= 3 and ((kind == 'br2' and m[2] >= 1) or (kind == 'dot' and m[2] >= 3)):
                ispiv[r] = False
        self.rperm = np.lexsort((~ispiv, S.rowlev))               # by level, pivots first
        self.rinv = np.argsort(self.rperm)
        self.rlev = S.rowlev[self.rperm]
        self.rowinfo = [S.rows[r] for r in self.rperm]
        self.ispiv = ispiv[self.rperm]
        self.c0b = {n: int(np.searchsorted(self.lev, n)) for n in range(1, L + 2)}        # first column of level n
        self.r0b = {n: int(np.searchsorted(self.rlev, n)) for n in range(1, L + 2)}       # first row of level n
        self.npv = {n: int(self.ispiv[self.r0b[n]:self.r0b[n + 1]].sum()) for n in range(1, L + 1)}
        self.ic = {m: int(self.cinv[i]) for m, i in S.ic.items()}
        self.iu = [{m: int(self.cinv[i]) for m, i in S.iu[c].items()} for c in range(3)]
        # ---- bilinear terms in internal indices, grouped by row level
        b = S.bil
        br = self.rinv[b[:, 0]]; b1 = self.cinv[b[:, 1]]; b2 = self.cinv[b[:, 2]]; bc = b[:, 3].astype(float)
        o = np.argsort(br, kind='stable')
        self.br, self.b1, self.b2, self.bc = br[o], b1[o], b2[o], bc[o]
        self.bstart = {n: int(np.searchsorted(self.rlev[self.br], n)) for n in range(1, L + 2)}
        self.A = S.A[np.ix_(self.rperm, self.cperm)]
        self.c0 = S.c0[self.rperm]
        self.jflat = np.concatenate([self.br * N + self.b1, self.br * N + self.b2])
        self.ia = self.iu[0][(0, 0, 0)]
        # ---- symbol blocks on the pivot rows: A_n(a) = A0 + a A1  (pivot rows of level n  x  all columns of level n)
        X0 = np.zeros(N); X0[self.ic[(0, 0, 1)]] = 1; X0[self.iu[2][(0, 0, 0)]] = 1
        J0 = self.jac_full(X0)
        X1 = X0.copy(); X1[self.ia] = 1
        J1 = self.jac_full(X1)
        self.A0, self.A1 = {}, {}
        for n in range(3, L + 1):
            rs = slice(self.r0b[n], self.r0b[n] + self.npv[n]); cs = slice(self.c0b[n], self.c0b[n + 1])
            self.A0[n] = J0[rs, cs].copy(); self.A1[n] = (J1 - J0)[rs, cs].copy()
            assert self.npv[n] == (self.c0b[n + 1] - self.c0b[n]) - (n + 5)
        # ---- condition matrices C_n : rows of level n (internal order) -> P_(n-4)
        self.C, self.bw = {}, {}
        for n in range(4, L + 1):
            tm = monomials(n - 4, n - 4); ti = {m: i for i, m in enumerate(tm)}
            nr = self.r0b[n + 1] - self.r0b[n]
            Cn = np.zeros((len(tm), nr))
            for jr in range(nr):
                kind, m, _ = self.rowinfo[self.r0b[n] + jr]
                if kind == 'br2':
                    mm, cf = m, 1
                elif kind == 'dot' and m[2] >= 1:
                    mm, cf = sub(m, E3[2]), m[2]
                else:
                    continue
                for l in range(3):
                    if mm[l] >= 2:
                        Cn[ti[sub(mm, add(E3[l], E3[l]))], jr] += cf * mm[l] * (mm[l] - 1)
            self.C[n] = Cn
            # Bombieri weights: |f|_B^2 = sum_m (m!/d!) f_m^2  (rotation-invariant norm of [Phi]_(n-4))
            self.bw[n] = np.array([np.sqrt(factorial(m[0]) * factorial(m[1]) * factorial(m[2]) / factorial(n - 4)) for m in tm])
        iu, ic = self.iu, self.ic
        self.i2 = dict(c200=ic[(2, 0, 0)], c110=ic[(1, 1, 0)], c101=ic[(1, 0, 1)], c020=ic[(0, 2, 0)], c011=ic[(0, 1, 1)],
                       c002=ic[(0, 0, 2)])
        self.iU = [[iu[i][E3[j]] for j in range(3)] for i in range(3)]
        self.np2 = 7 if unit else 8
        self.set_chart(aref)

    # ------------------------------------------------------------------ charts
    def set_chart(self, aref=None):
        """free columns of each level: structural (aref None) or by pivoted QR of the symbol kernel at a = aref"""
        L = self.L
        self.aref = aref
        self.free, self.dep = {}, {}
        for n in range(3, L + 1):
            c0 = self.c0b[n]; sn = self.c0b[n + 1] - c0
            if aref is None:
                iu, ic = self.iu, self.ic
                fr = [iu[0][(i, n - 1 - i, 0)] for i in range(n)] + [iu[1][(n - 1, 0, 0)]] + \
                     [ic[(n, 0, 0)], ic[(n - 1, 1, 0)], ic[(n - 1, 0, 1)], ic[(n - 2, 1, 1)]]
                fr = np.array(fr)
            else:
                An = self.A0[n] + aref * self.A1[n]
                _, sv, Vh = np.linalg.svd(An)
                K = Vh[self.npv[n]:]                                  # (n+5) x sn, kernel basis (rank = npv)
                assert sv[self.npv[n] - 1] > 1e-9 * sv[0]
                _, _, pv = qr(K, pivoting=True, mode='economic')
                fr = np.sort(pv[:n + 5]) + c0
            frs = set(fr.tolist())
            self.free[n] = fr
            self.dep[n] = np.array([c for c in range(c0, c0 + sn) if c not in frs])
        self._cache_a = None

    def chart_cond(self, a):
        return [np.linalg.cond((self.A0[n] + a * self.A1[n])[:, self.dep[n] - self.c0b[n]]) for n in range(3, self.L + 1)]

    # ------------------------------------------------------------------ parameters
    def npar(self, Lc):
        return self.np2 + sum(n + 5 for n in range(3, Lc + 1))

    def psl(self, n):
        o = self.np2 + sum(k + 5 for k in range(3, n))
        return slice(o, o + n + 5)

    def level2(self, p2, X, D=None):
        if self.unit:
            a, H11, H12, H13, H23, th, om = p2
            s, t = np.cos(th), np.sin(th)
        else:
            a, H11, H12, H13, H23, s, t, om = p2
        i2 = self.i2; iU = self.iU
        H33 = -a * H13; H22 = -H11 - H33
        v1 = a * H11 + H13; v2 = a * H12 + H23
        X[self.ic[(0, 0, 1)]] = 1; X[self.iu[2][(0, 0, 0)]] = 1; X[self.ia] = a
        X[i2['c200']] = H11 / 2; X[i2['c020']] = H22 / 2; X[i2['c002']] = H33 / 2
        X[i2['c110']] = H12; X[i2['c101']] = H13; X[i2['c011']] = H23
        U = [[s, t - om, v1], [t + om, -s, v2], [-v1, -v2, 0]]
        for i in range(3):
            for j in range(3):
                X[iU[i][j]] = U[i][j]
        if D is not None:
            D[self.ia, 0] = 1
            D[i2['c200'], 1] = 0.5
            D[i2['c020'], 1] = -0.5; D[i2['c020'], 0] = H13 / 2; D[i2['c020'], 3] = a / 2
            D[i2['c002'], 0] = -H13 / 2; D[i2['c002'], 3] = -a / 2
            D[i2['c110'], 2] = 1; D[i2['c101'], 3] = 1; D[i2['c011'], 4] = 1
            if self.unit:
                ds = {5: -np.sin(th)}; dtt = {5: np.cos(th)}; jo = 6
            else:
                ds = {5: 1.0}; dtt = {6: 1.0}; jo = 7
            for j, v in ds.items():
                D[iU[0][0], j] += v; D[iU[1][1], j] -= v
            for j, v in dtt.items():
                D[iU[0][1], j] += v; D[iU[1][0], j] += v
            D[iU[0][1], jo] -= 1; D[iU[1][0], jo] += 1
            for (i, j, sg) in ((0, 2, 1), (2, 0, -1)):
                D[iU[i][j], 0] += sg * H11; D[iU[i][j], 1] += sg * a; D[iU[i][j], 3] += sg
            for (i, j, sg) in ((1, 2, 1), (2, 1, -1)):
                D[iU[i][j], 0] += sg * H12; D[iU[i][j], 2] += sg * a; D[iU[i][j], 4] += sg

    # ------------------------------------------------------------------ evaluation
    def _binc(self, idx, w, n):
        if self.cplx and np.iscomplexobj(w):
            return np.bincount(idx, weights=w.real, minlength=n) + 1j * np.bincount(idx, weights=w.imag, minlength=n)
        return np.bincount(idx, weights=w, minlength=n)

    def res_level(self, X, n):
        """residual of the rows of level n (internal order: pivots first)"""
        s, e = self.bstart[n], self.bstart[n + 1]
        r0, r1 = self.r0b[n], self.r0b[n + 1]
        r = self._binc(self.br[s:e] - r0, self.bc[s:e] * X[self.b1[s:e]] * X[self.b2[s:e]], r1 - r0)
        return r + self.A[r0:r1, self.c0b[n]:self.c0b[n + 1]] @ X[self.c0b[n]:self.c0b[n + 1]] + self.c0[r0:r1]

    def residual(self, X):
        r = self._binc(self.br, self.bc * X[self.b1] * X[self.b2], self.M)
        return r + self.A @ X + self.c0

    def jac_full(self, X):
        w = np.concatenate([self.bc * X[self.b2], self.bc * X[self.b1]])
        J = self._binc(self.jflat, w, self.M * self.N).reshape(self.M, self.N)
        J += self.A
        return J

    def lus(self, a, Lc):
        key = (complex(a), Lc, id(self.free))
        if self._cache_a is not None and self._cache_a[0] == key:
            return self._cache_a[1]
        out = {n: lu_factor((self.A0[n] + a * self.A1[n])[:, self.dep[n] - self.c0b[n]], check_finite=False) for n in range(3, Lc + 1)}
        self._cache_a = (key, out)
        return out

    def build(self, p, Lc=None, jac=False, Lq=None):
        """X(p) through level Lc (default L-1), conditions q_4..q_Lq (default min(Lc+1, L)).
        Returns X, q (list by level) [, D = dX/dp, dq (list)]"""
        L = self.L
        if Lc is None:
            Lc = L - 1
        if Lq is None:
            Lq = min(Lc + 1, L)
        p = np.asarray(p, dtype=self.dt)
        P = self.npar(Lc)
        assert len(p) == P, (len(p), P)
        X = np.zeros(self.N, dtype=self.dt)
        self.level2(p[:self.np2], X)
        a = p[0]
        lus = self.lus(a, Lc)
        q = []
        for n in range(3, Lq + 1):
            if n <= Lc:
                X[self.free[n]] = p[self.psl(n)]
                r = self.res_level(X, n)
                X[self.dep[n]] = -lu_solve(lus[n], r[:self.npv[n]], check_finite=False)
            if n >= 4:
                r = self.res_level(X, n)
                q.append(self.C[n] @ r)
        if not jac:
            return X, q
        J = self.jac_full(X)
        D = np.zeros((self.N, P), dtype=self.dt)
        self.level2(p[:self.np2], np.zeros(self.N, dtype=self.dt), D)
        dq = []
        for n in range(3, Lq + 1):
            r0, r1 = self.r0b[n], self.r0b[n + 1]
            if n <= Lc:
                c1 = self.c0b[n + 1]; npv = self.npv[n]
                D[self.free[n], self.psl(n)] = np.eye(n + 5)
                T = J[r0:r1, :c1] @ D[:c1]
                Dd = -lu_solve(lus[n], T[:npv], check_finite=False)
                D[self.dep[n]] = Dd
                if n >= 4:
                    dq.append(self.C[n][:, npv:] @ (T[npv:] + J[r0 + npv:r1, self.dep[n]] @ Dd))
            else:
                c1 = self.c0b[n]
                dq.append(self.C[n] @ (J[r0:r1, :c1] @ D[:c1]))
        return X, q, D, dq

    def to_jetsys(self, X):
        return X[self.cinv]

    def from_jetsys(self, Xj):
        return Xj[self.cperm]

    # ------------------------------------------------------------------ parameters of a given jet X (inverse of build)
    def params_of(self, X, Lc):
        i2 = self.i2; iU = self.iU
        a = X[self.ia]
        H11 = 2 * X[i2['c200']]; H12 = X[i2['c110']]; H13 = X[i2['c101']]; H23 = X[i2['c011']]
        s = X[iU[0][0]]; t = (X[iU[0][1]] + X[iU[1][0]]) / 2; om = (X[iU[1][0]] - X[iU[0][1]]) / 2
        if self.unit:
            th = np.arctan2(t, s) if not self.cplx else -1j * np.log((s + 1j * t))
            p2 = [a, H11, H12, H13, H23, th, om]
        else:
            p2 = [a, H11, H12, H13, H23, s, t, om]
        return np.concatenate([np.array(p2, dtype=self.dt)] + [X[self.free[n]] for n in range(3, Lc + 1)])

    # ------------------------------------------------------------------ invariants at the point
    def invariants(self, X):
        i2 = self.i2; iU = self.iU
        a = X[self.ia]
        H = np.zeros((3, 3), dtype=X.dtype)
        H[0, 0] = 2 * X[i2['c200']]; H[1, 1] = 2 * X[i2['c020']]; H[2, 2] = 2 * X[i2['c002']]
        H[0, 1] = H[1, 0] = X[i2['c110']]; H[0, 2] = H[2, 0] = X[i2['c101']]; H[1, 2] = H[2, 1] = X[i2['c011']]
        H2 = H @ H
        cxzz = 2 * X[self.ic[(1, 0, 2)]]; cyzz = 2 * X[self.ic[(0, 1, 2)]]; czzz = 6 * X[self.ic[(0, 0, 3)]]
        gF = 2 * H[:, 2]
        gG = 4 * H2[:, 2] + 2 * np.array([cxzz, cyzz, czzz])
        cr = np.cross(gF, gG)
        s = X[iU[0][0]]; t = (X[iU[0][1]] + X[iU[1][0]]) / 2; om = (X[iU[1][0]] - X[iU[0][1]]) / 2
        return dict(a=a, G0=2 * H[2, 2], W0=cr[2], Wx_minus_aW=cr[0] - a * cr[2], Wy=cr[1], s=s, t=t, om=om,
                    Q=H[0, 0] - H[1, 1] + 2j * H[0, 1], H13=H[0, 2], H23=H[1, 2], H11=H[0, 0], H12=H[0, 1],
                    hnorm=np.sqrt(np.sum(np.abs(H) ** 2)))
