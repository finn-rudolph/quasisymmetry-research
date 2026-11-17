"""M36 jetsys: the stage-L jet equations of the vacuum witness system E (guide Definition 4.1) in plain coefficient
space, as an explicit bilinear system with INTEGER structure constants; usable with float64 / complex128 / Python ints
mod p / mpmath.  Independent of M16's vj.py and of M21's exporter (written from the definition).

Unknowns: chi = sum_{1<=|m|<=L} chi[m] x^m,  u_c = sum_{0<=|m|<=L-1} u[c][m] x^m  (c = 0,1,2), monomial exponents m.
Equations (all polynomial identities truncated as in the definition):
  lap : [Delta chi]_d = 0                      (d <= L-2)
  div : [div u]_d = 0                          (d <= L-2)
  br_i: [(u.grad) d_i chi - (grad chi.grad) u_i]_d = 0   (d <= L-2)
  dot : [u.grad chi - 1]_d = 0                 (d <= L-1)
Level of chi[m] is |m|, of u[c][m] is |m|+1; level of an equation: d+2 (lap, div, br), d+1 (dot).

R(X) = c0 + A X + sum_t coef_t X[i1_t] X[i2_t]     (rows = equations).
"""
import itertools, os
if 'M36_THREADS' in os.environ:          # optional thread cap (set before numpy loads its BLAS)
    for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
        os.environ[_v] = os.environ['M36_THREADS']
import numpy as np


def monomials(dmin, dmax):
    return [(i, j, d - i - j) for d in range(dmin, dmax + 1) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


E3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


class JetSys:
    def __init__(self, L):
        self.L = L
        self.cols = []                       # ('chi', m) or ('u', c, m)
        self.ic = {}
        self.iu = [dict(), dict(), dict()]
        for m in monomials(1, L):
            self.ic[m] = len(self.cols); self.cols.append(('chi', m))
        for c in range(3):
            for m in monomials(0, L - 1):
                self.iu[c][m] = len(self.cols); self.cols.append(('u', c, m))
        self.n = len(self.cols)
        self.collev = np.array([sum(c[-1]) + (0 if c[0] == 'chi' else 1) for c in self.cols])
        rows = []; lin = []; bil = []; con = []
        # Laplace
        for m in monomials(0, L - 2):
            e = len(rows); rows.append(('lap', m, sum(m) + 2))
            for i in range(3):
                mm = add(m, add(E3[i], E3[i]))
                lin.append((e, self.ic[mm], mm[i] * (mm[i] - 1)))
        # div
        for m in monomials(0, L - 2):
            e = len(rows); rows.append(('div', m, sum(m) + 2))
            for i in range(3):
                mm = add(m, E3[i])
                lin.append((e, self.iu[i][mm], mm[i]))
        # splits a + b = m
        def splits(m):
            for a in itertools.product(range(m[0] + 1), range(m[1] + 1), range(m[2] + 1)):
                yield a, (m[0] - a[0], m[1] - a[1], m[2] - a[2])
        # bracket: [u,B]_i = u_k d_k d_i chi - d_k chi d_k u_i
        for i in range(3):
            for m in monomials(0, L - 2):
                e = len(rows); rows.append(('br%d' % i, m, sum(m) + 2))
                for a, b in splits(m):
                    for k in range(3):
                        # u_k[a] * (d_k d_i chi)[b]
                        mm = add(b, add(E3[k], E3[i]))
                        cf = mm[k] * (mm[i] - (1 if i == k else 0)) if i != k else mm[k] * (mm[k] - 1)
                        bil.append((e, self.iu[k][a], self.ic[mm], cf))
                        # - (d_k chi)[a] * (d_k u_i)[b]
                        ma = add(a, E3[k]); mb = add(b, E3[k])
                        bil.append((e, self.ic[ma], self.iu[i][mb], -ma[k] * mb[k]))
        # dot: u_i d_i chi - 1
        for m in monomials(0, L - 1):
            e = len(rows); rows.append(('dot', m, sum(m) + 1))
            if sum(m) == 0:
                con.append((e, -1))
            for a, b in splits(m):
                for i in range(3):
                    mb = add(b, E3[i])
                    bil.append((e, self.iu[i][a], self.ic[mb], mb[i]))
        self.rows = rows
        self.m = len(rows)
        self.rowlev = np.array([r[2] for r in rows])
        self.lin = np.array(lin, dtype=np.int64)
        self.bil = np.array(bil, dtype=np.int64)
        self.con = np.array(con, dtype=np.int64)
        self.A = np.zeros((self.m, self.n))
        np.add.at(self.A, (self.lin[:, 0], self.lin[:, 1]), self.lin[:, 2])
        self.c0 = np.zeros(self.m)
        self.c0[self.con[:, 0]] = self.con[:, 1]

    # ---------------------------------------------------------------- float / complex evaluation
    def residual(self, X):
        r = self.c0.astype(X.dtype) + self.A @ X
        np.add.at(r, self.bil[:, 0], self.bil[:, 3] * X[self.bil[:, 1]] * X[self.bil[:, 2]])
        return r

    def jacobian(self, X):
        J = self.A.astype(X.dtype).copy()
        np.add.at(J, (self.bil[:, 0], self.bil[:, 1]), self.bil[:, 3] * X[self.bil[:, 2]])
        np.add.at(J, (self.bil[:, 0], self.bil[:, 2]), self.bil[:, 3] * X[self.bil[:, 1]])
        return J

    # ---------------------------------------------------------------- exact evaluation (Python ints, Fractions, mpmath, mod p)
    def residual_exact(self, X, p=None):
        r = [0] * self.m
        for e, c in self.con:
            r[e] += int(c)
        for e, i, c in self.lin:
            r[e] += int(c) * X[i]
        for e, i1, i2, c in self.bil:
            r[e] += int(c) * X[i1] * X[i2]
        if p:
            r = [v % p for v in r]
        return r

    # ---------------------------------------------------------------- helpers
    def zero(self, dtype=float):
        return np.zeros(self.n, dtype=dtype)

    def set_normal_form(self, X, P, T, u11, u12, u21, k=1):
        """levels 1, 2 of the axis-type normal form: B0 = u0 = e_z,
        Hess chi(0) = [[-P,-T,k],[-T,P,0],[k,0,0]],  grad u(0) = [[u11,u12,k],[u21,-u11,0],[-k,0,0]]"""
        for c in self.cols:
            pass
        lv = self.collev
        X[lv <= 2] = 0
        X[self.ic[(0, 0, 1)]] = 1
        X[self.iu[2][(0, 0, 0)]] = 1
        H = [[-P, -T, k], [-T, P, 0], [k, 0, 0]]
        U = [[u11, u12, k], [u21, -u11, 0], [-k, 0, 0]]
        for i in range(3):
            for j in range(i, 3):
                m = add(E3[i], E3[j])
                X[self.ic[m]] = H[i][j] / 2 if i == j else H[i][j]
            for j in range(3):
                X[self.iu[i][E3[j]]] = U[i][j]
        return X

    def second_jet(self, X):
        """(P, T, u11, u12, u21, k) read off a jet in normal form"""
        P = X[self.ic[(0, 2, 0)]] * 2
        T = -X[self.ic[(1, 1, 0)]]
        k = X[self.ic[(1, 0, 1)]]
        u11 = X[self.iu[0][(1, 0, 0)]]; u12 = X[self.iu[0][(0, 1, 0)]]; u21 = X[self.iu[1][(1, 0, 0)]]
        return P, T, u11, u12, u21, k

    def fixed_mask(self, chart='k'):
        """unknowns held fixed in the search: level 1, and the normal-form entries chi_xz (= k) [chart 'k'] or
        d_x u_x (= u11) [chart 'u11'], and chi_yz = 0"""
        fix = self.collev <= 1
        fix[self.ic[(0, 1, 1)]] = True
        if chart == 'k':
            fix[self.ic[(1, 0, 1)]] = True
        elif chart == 'u11':
            fix[self.iu[0][(1, 0, 0)]] = True
        elif chart == 'P':
            fix[self.ic[(0, 2, 0)]] = True
        return fix


if __name__ == '__main__':
    # self-test 1: kernel / cokernel dimensions per level (guide Prop. 4.2: kernel n+5, cokernel (n-2)^2)
    import sys
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    S = JetSys(L)
    X = S.zero(); S.set_normal_form(X, 0.3, -0.7, 0.2, 1.1, 0.4)
    J = S.jacobian(X)
    print('stage', L, ':', S.n, 'unknowns,', S.m, 'equations,', len(S.bil), 'bilinear terms')
    for n in range(2, L + 1):
        An = J[np.ix_(S.rowlev == n, S.collev == n)]
        rk = np.linalg.matrix_rank(An)
        print('  level %d: %d unknowns, %d equations, rank %d, kernel %d (n+5 = %d), cokernel %d ((n-2)^2 = %d)'
              % (n, An.shape[1], An.shape[0], rk, An.shape[1] - rk, n + 5, An.shape[0] - rk, (n - 2) ** 2))
    # self-test 2: the complex exact solution chi = z + zeta^3, u = e_z + zeta^2 (1, i, 0), zeta = x + i y (guide Ex. 6.1)
    Xc = S.zero(complex)
    Xc[S.ic[(0, 0, 1)]] = 1; Xc[S.iu[2][(0, 0, 0)]] = 1
    from math import comb
    for j in range(4):       # zeta^3 = sum C(3,j) x^(3-j) (i y)^j
        Xc[S.ic[(3 - j, j, 0)]] += comb(3, j) * 1j ** j
    for j in range(3):
        cf = comb(2, j) * 1j ** j
        Xc[S.iu[0][(2 - j, j, 0)]] += cf
        Xc[S.iu[1][(2 - j, j, 0)]] += 1j * cf
    print('  complex example chi = z + zeta^3: max |residual| =', np.abs(S.residual(Xc)).max())
    # self-test 3: helical-symmetric vacuum field is skipped here (see search script)
