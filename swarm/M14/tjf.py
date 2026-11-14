"""Float version of the (u, n) jet system (M14): residual and exact Jacobian of all levels 0..M, for Gauss-Newton.

Unknown vector: u_0 (3), then X_l = (u_{l+1}, n_l) for l = 0..M, same ordering as tj.Cols([-1, 0, .., M]).
Equations: tj.Rows(range(0, M + 1)) ordering (Ea, Eb, Ec at degree l, Ed at degree l-1).
"""
import itertools
import numpy as np


def hom(d):
    if d < 0:
        return []
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


class Layout:
    def __init__(self, M):
        self.M = M
        self.N = M + 2
        self.cols = []
        for c in range(3):
            self.cols.append(('u', c, (0, 0, 0)))
        for l in range(0, M + 1):
            for c in range(3):
                for m in hom(l + 1):
                    self.cols.append(('u', c, m))
            for c in range(3):
                for m in hom(l):
                    self.cols.append(('n', c, m))
        self.rows = []
        for l in range(0, M + 1):
            for m in hom(l):
                self.rows.append(('A', 0, m))
            for i in range(3):
                for m in hom(l):
                    self.rows.append(('B', i, m))
            for m in hom(l):
                self.rows.append(('C', 0, m))
            for i in range(3):
                for m in hom(l - 1):
                    self.rows.append(('D', i, m))
        N = self.N
        i = np.arange(N + 1)
        self.deg = i[:, None, None] + i[None, :, None] + i[None, None, :]
        self.mask = self.deg <= N
        # index arrays for fast read/write
        self.cu = [(k, c, m) for k, (w, c, m) in enumerate(self.cols) if w == 'u']
        self.cn = [(k, c, m) for k, (w, c, m) in enumerate(self.cols) if w == 'n']

    def to_arrays(self, x):
        N = self.N
        u = np.zeros((3, N + 1, N + 1, N + 1))
        n = np.zeros((3, N + 1, N + 1, N + 1))
        for k, c, m in self.cu:
            u[(c,) + m] = x[k]
        for k, c, m in self.cn:
            n[(c,) + m] = x[k]
        return u, n

    def from_arrays(self, u, n):
        x = np.zeros(len(self.cols))
        for k, c, m in self.cu:
            x[k] = u[(c,) + m]
        for k, c, m in self.cn:
            x[k] = n[(c,) + m]
        return x


def mul(a, b, mask):
    """truncated product of dense coefficient arrays (degree <= N)."""
    N = a.shape[0] - 1
    out = np.zeros_like(a)
    for (i, j, k) in np.argwhere(a != 0):
        out[i:, j:, k:] += a[i, j, k] * b[:N + 1 - i, :N + 1 - j, :N + 1 - k]
    out[~mask] = 0
    return out


def dif(a, ax):
    N = a.shape[0] - 1
    out = np.zeros_like(a)
    k = np.arange(1, N + 1, dtype=float)
    sl_to = [slice(None)] * 3
    sl_from = [slice(None)] * 3
    sl_to[ax] = slice(0, N)
    sl_from[ax] = slice(1, N + 1)
    shape = [1, 1, 1]
    shape[ax] = N
    out[tuple(sl_to)] = a[tuple(sl_from)] * k.reshape(shape)
    return out


def shift(a, m, mask):
    N = a.shape[0] - 1
    out = np.zeros_like(a)
    i, j, k = m
    out[i:, j:, k:] = a[:N + 1 - i, :N + 1 - j, :N + 1 - k]
    out[~mask] = 0
    return out


def equations(lay, u, n):
    mk = lay.mask
    du = [[dif(u[i], j) for j in range(3)] for i in range(3)]
    dn = [[dif(n[i], j) for j in range(3)] for i in range(3)]
    Ea = mul(n[0], n[0], mk) + mul(n[1], n[1], mk) + mul(n[2], n[2], mk)
    Ea[0, 0, 0] -= 1
    Eb = [0.5 * sum(mul(du[i][j] + du[j][i], n[j], mk) for j in range(3)) for i in range(3)]
    Ec = du[0][0] + du[1][1] + du[2][2]
    Ed = [sum(mul(u[j], dn[i][j], mk) - mul(n[j], du[i][j], mk) for j in range(3)) for i in range(3)]
    return Ea, Eb, Ec, Ed


def extract(lay, Ea, Eb, Ec, Ed):
    v = np.zeros(len(lay.rows))
    for k, (e, i, m) in enumerate(lay.rows):
        if e == 'A':
            v[k] = Ea[m]
        elif e == 'B':
            v[k] = Eb[i][m]
        elif e == 'C':
            v[k] = Ec[m]
        else:
            v[k] = Ed[i][m]
    return v


def residual(lay, x):
    u, n = lay.to_arrays(x)
    return extract(lay, *equations(lay, u, n))


def jacobian(lay, x):
    u, n = lay.to_arrays(x)
    mk = lay.mask
    N = lay.N
    du = [[dif(u[i], j) for j in range(3)] for i in range(3)]
    dn = [[dif(n[i], j) for j in range(3)] for i in range(3)]
    Su = [[0.5 * (du[i][c] + du[c][i]) for c in range(3)] for i in range(3)]
    Z = np.zeros((N + 1,) * 3)
    Jm = np.zeros((len(lay.rows), len(lay.cols)))
    for k, (w, c, m) in enumerate(lay.cols):
        if w == 'u':
            Ea = Z
            Eb = [Z.copy() for _ in range(3)]
            Ed = [Z.copy() for _ in range(3)]
            Ec = Z.copy()
            for j in range(3):
                if m[j] == 0:
                    continue
                mm = list(m)
                mm[j] -= 1
                mm = tuple(mm)
                cf = m[j]
                Eb[j] += 0.5 * cf * shift(n[c], mm, mk)
                Eb[c] += 0.5 * cf * shift(n[j], mm, mk)
                Ed[c] -= cf * shift(n[j], mm, mk)
                if j == c:
                    Ec[mm] += cf
            for i in range(3):
                Ed[i] += shift(dn[i][c], m, mk)
        else:
            Ea = 2 * shift(n[c], m, mk)
            Eb = [shift(Su[i][c], m, mk) for i in range(3)]
            Ec = Z
            Ed = [Z.copy() for _ in range(3)]
            for j in range(3):
                if m[j] == 0:
                    continue
                mm = list(m)
                mm[j] -= 1
                Ed[c] += m[j] * shift(u[j], tuple(mm), mk)
            for i in range(3):
                Ed[i] -= shift(du[i][c], m, mk)
        Jm[:, k] = extract(lay, Ea, Eb, Ec, Ed)
    return Jm


def invariants(lay, x):
    """twist, |kappa|, div n, strain S0, grad tau, grad div n at 0 (floats)."""
    u, n = lay.to_arrays(x)
    dn = np.array([[dif(n[i], j) for j in range(3)] for i in range(3)])   # dn[i,j] = d_j n_i (arrays)
    n0 = n[:, 0, 0, 0]
    D0 = dn[:, :, 0, 0, 0]
    curl = np.array([D0[2, 1] - D0[1, 2], D0[0, 2] - D0[2, 0], D0[1, 0] - D0[0, 1]])
    tw = n0 @ curl
    kap = D0 @ n0
    dv = np.trace(D0)
    G = np.array([[u[i][tuple(np.eye(3, dtype=int)[j])] for j in range(3)] for i in range(3)])
    S0 = 0.5 * (G + G.T)
    return tw, np.linalg.norm(kap), dv, S0
