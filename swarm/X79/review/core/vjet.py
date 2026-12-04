"""X79 referee: independent Cartesian engine for strain jets V_n(B).

V_n(B) = degree-n polynomial vector fields v (3 components, 3 variables) with
  div v = 0  and  (Dv + Dv^T) B = 0   through degree n-1,
for B given by its Taylor series at the centre (mod p). Written from scratch;
nothing from the lane except (optionally) the GS series c[j,k] of brief/axis_seed.py.

dimV(n)          = dim V_n
dimW(n, k=3)     = dim of the image of V_n in k-jets
"""
import numpy as np
from math import comb
from flint import nmod_mat


class Ring:
    """truncated polynomials in 3 variables, degree <= N, mod p (dense, graded order)"""
    def __init__(self, N, p):
        self.N, self.p = N, p
        mons = []
        for d in range(N + 1):
            for i in range(d, -1, -1):
                for j in range(d - i, -1, -1):
                    mons.append((i, j, d - i - j))
        self.mons = mons
        self.idx = {m: k for k, m in enumerate(mons)}
        self.n = len(mons)
        self.deg = np.array([sum(m) for m in mons])
        self.cnt = [comb(d + 3, 3) for d in range(N + 1)]   # number of monomials of degree <= d
        # shift table: tab[a][b] = index of mons[a]+mons[b] (only for deg a + deg b <= N)
        self.tab = []
        for a in mons:
            da = sum(a)
            m = self.cnt[N - da]
            self.tab.append(np.array([self.idx[(a[0] + b[0], a[1] + b[1], a[2] + b[2])] for b in mons[:m]], dtype=np.int64))

    def zero(self):
        return np.zeros(self.n, dtype=np.int64)

    def const(self, c):
        z = self.zero(); z[0] = c % self.p; return z

    def var(self, i, c0=0):
        z = self.zero(); z[0] = c0 % self.p
        e = [0, 0, 0]; e[i] = 1; z[self.idx[tuple(e)]] = 1
        return z

    def mul(self, a, b):
        p = self.p; out = self.zero()
        for i in np.nonzero(a)[0]:
            t = self.tab[i]
            out[t] = (out[t] + int(a[i]) * b[:len(t)]) % p
        return out

    def inv(self, a):
        p = self.p
        assert a[0] % p
        c0 = pow(int(a[0]), -1, p)
        # Newton: x <- x(2 - a x)
        x = self.const(c0)
        prec = 1
        while prec <= self.N:
            ax = self.mul(a, x)
            two = (-ax) % p; two[0] = (two[0] + 2) % p
            x = self.mul(x, two)
            prec *= 2
        assert (self.mul(a, x) == self.const(1)).all()
        return x

    def compose1(self, coef, s):
        """sum_m coef[m] s^m, s with zero constant term"""
        assert s[0] % self.p == 0
        out = self.zero(); pw = self.const(1)
        for m, c in enumerate(coef):
            if m:
                pw = self.mul(pw, s)
                if not pw.any():
                    break
            if c % self.p:
                out = (out + (c % self.p) * pw) % self.p
        return out

    def diff(self, a, i):
        out = self.zero()
        for k in np.nonzero(a)[0]:
            m = self.mons[k]
            if m[i]:
                e = list(m); e[i] -= 1
                out[self.idx[tuple(e)]] = (out[self.idx[tuple(e)]] + m[i] * int(a[k])) % self.p
        return out


def strain_matrix(B, R, n):
    """matrix (rows: 4 equations x monomials deg <= n-1; cols: 3 comps x monomials deg <= n) mod p.
    B: list of 3 arrays in ring R (R.N >= n-1)."""
    p = R.p
    nr = R.cnt[n - 1]; nc = R.cnt[n]
    M = np.zeros((4 * nr, 3 * nc), dtype=np.int64)
    Bt = [b[:nr] for b in B]
    for i in range(3):
        for a in range(nc):
            m = R.mons[a]
            col = i * nc + a
            # derivatives d_k x^m
            for k in range(3):
                if m[k] == 0:
                    continue
                e = list(m); e[k] -= 1; j = R.idx[tuple(e)]
                coef = m[k]
                # div: d_i v_i
                if k == i:
                    M[0 * nr + j, col] = (M[0 * nr + j, col] + coef) % p
                # strain row i: B_k d_k v_i  (B . grad v_i)
                t = R.tab[j]; t = t[t < nr]; L = len(t)
                M[(1 + i) * nr + t, col] = (M[(1 + i) * nr + t, col] + coef * Bt[k][:L]) % p
                # strain row k: B_i d_k v_i   (sum_l B_l d_k v_l, term l = i)
                M[(1 + k) * nr + t, col] = (M[(1 + k) * nr + t, col] + coef * Bt[i][:L]) % p
    return M, nr, nc


def rank(M, p):
    if M.shape[1] == 0 or M.shape[0] == 0:
        return 0
    return nmod_mat(M.tolist(), p).rank()


def dims(B, R, n, ks=(3,)):
    """dim V_n and dims of images of V_n in k-jets"""
    M, nr, nc = strain_matrix(B, R, n)
    r = rank(M, R.p)
    dV = 3 * nc - r
    out = dict(n=n, dimV=dV)
    for k in ks:
        hi = [i * nc + a for i in range(3) for a in range(nc) if R.deg[a] > k]
        rh = rank(M[:, hi], R.p)
        out[f'dimW{k}'] = dV - (len(hi) - rh)
    return out


def axis_strain_delta(B, R, n, toroidal=1):
    """two-row test of axis/strain_test.md in Cartesian form at a centre where B(0) is along e_toroidal (index 1):
    delta_n = dim of the image of V_n under v -> (d_x v_x(0), d_z v_x(0) + d_x v_z(0))."""
    M, nr, nc = strain_matrix(B, R, n)
    p = R.p
    E = np.zeros((2, 3 * nc), dtype=np.int64)
    ix = R.idx[(1, 0, 0)]; iz = R.idx[(0, 0, 1)]
    E[0, 0 * nc + ix] = 1
    E[1, 0 * nc + iz] = 1; E[1, 2 * nc + ix] = 1
    r = rank(M, p); r2 = rank(np.vstack([M, E]), p)
    return dict(n=n, dimV=3 * nc - r, delta=r2 - r)
