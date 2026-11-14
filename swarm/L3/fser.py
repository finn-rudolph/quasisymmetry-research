"""Float (or mpmath-free float64) versions of P1's series class, of gs_seed and of build_matrix, for real-valued
checks (singular values) along real families.  Same interfaces as serp.Ser / gs_seed.gs_seed / rigid_rank.build_matrix.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from scipy.signal import convolve2d
from rigid_rank import ALPHA, monos


class FSer:
    __slots__ = ('a', 'n')
    _mask = {}

    def __init__(self, a, n):
        self.a, self.n = a, n

    @staticmethod
    def mask(n):
        if n not in FSer._mask:
            i = np.arange(n + 1)
            FSer._mask[n] = (i[:, None] + i[None, :] <= n)
        return FSer._mask[n]

    @staticmethod
    def const(c, n):
        a = np.zeros((n + 1, n + 1)); a[0, 0] = float(c); return FSer(a, n)

    @staticmethod
    def var(ax, n):
        a = np.zeros((n + 1, n + 1)); a[(1, 0) if ax == 0 else (0, 1)] = 1.0; return FSer(a, n)

    def _c(self, o):
        return o if isinstance(o, FSer) else FSer.const(o, self.n)

    def __add__(self, o): return FSer(self.a + self._c(o).a, self.n)
    __radd__ = __add__
    def __neg__(self): return FSer(-self.a, self.n)
    def __sub__(self, o): return FSer(self.a - self._c(o).a, self.n)
    def __rsub__(self, o): return FSer(self._c(o).a - self.a, self.n)

    def __mul__(self, o):
        if not isinstance(o, FSer):
            return FSer(self.a * float(o), self.n)
        n = self.n
        c = convolve2d(self.a, o.a)[: n + 1, : n + 1]
        c[~FSer.mask(n)] = 0
        return FSer(c, n)
    __rmul__ = __mul__

    def __pow__(self, k):
        out = FSer.const(1, self.n)
        for _ in range(int(k)):
            out = out * self
        return out

    def inv(self):
        b = FSer.const(1.0 / self.a[0, 0], self.n)
        for _ in range(int(np.ceil(np.log2(self.n + 1))) + 2):
            b = b * (2 - self * b)
        return b

    def __truediv__(self, o):
        return self * (1.0 / o) if not isinstance(o, FSer) else self * o.inv()

    def __rtruediv__(self, o):
        return self.inv() * o

    def sqrt(self, r0):
        b = FSer.const(r0, self.n)
        for _ in range(int(np.ceil(np.log2(self.n + 1))) + 4):
            b = (b + self * b.inv()) * 0.5
        return b

    def d(self, ax):
        n = self.n; a = np.zeros_like(self.a); k = np.arange(1, n + 1)
        if ax == 0: a[:n, :] = self.a[1:, :] * k[:, None]
        else: a[:, :n] = self.a[:, 1:] * k[None, :]
        return FSer(a, n)

    def integ(self, ax):
        n = self.n; a = np.zeros_like(self.a); k = 1.0 / np.arange(1, n + 1)
        if ax == 0: a[1:, :] = self.a[:n, :] * k[:, None]
        else: a[:, 1:] = self.a[:, :n] * k[None, :]
        a[~FSer.mask(n)] = 0
        return FSer(a, n)

    def maxabs(self, deg=None):
        deg = self.n if deg is None else deg
        m = FSer.mask(self.n) & (np.add.outer(np.arange(self.n + 1), np.arange(self.n + 1)) <= deg)
        return float(np.max(np.abs(self.a[m])))


def poly_in(coefs, X, n, start=0):
    out = FSer.const(0, n)
    for k in reversed(range(len(coefs))):
        out = out * X + coefs[k]
    for _ in range(start):
        out = out * X
    return out


def compose(c, A, Zs):
    n, m = A.n, c.n
    Zp = [FSer.const(1, n)]
    for _ in range(m):
        Zp.append(Zp[-1] * Zs)
    out = FSer.const(0, n)
    for i in reversed(range(m + 1)):
        inner = FSer.const(0, n)
        for j in range(m + 1 - i):
            if c.a[i, j]:
                inner = inner + Zp[j] * c.a[i, j]
        out = out * A + inner
    return out


def gs_seed_float(n, R0, Z0, fco, gco, pco, qco, f0):
    s0 = R0 * R0
    m = n + 2
    a, z = FSer.var(0, m), FSer.var(1, m)
    sig = a + s0
    f = poly_in(fco, a, m, start=1); g = poly_in(gco, a, m)
    Phi = f + g * z
    for _ in range(m // 2 + 3):
        rhs = -(sig * Phi.d(0).d(0) * 4) - sig * poly_in(pco, Phi, m) - poly_in(qco, Phi, m)
        Phi = f + g * z + rhs.integ(1).integ(1)
    Phi_a, Phi_z = Phi.d(0), Phi.d(1)
    psi = FSer.var(0, n); one = FSer.const(1, n)

    def Fp_of(Ph):
        I = FSer.const(0, n)
        for k in reversed(range(len(qco))):
            I = I * Ph + qco[k] / (k + 1)
        I = I * Ph
        return (FSer.const(f0 * f0, n) + I * 2).sqrt(f0)

    a1 = 2 * R0 * fco[0]
    rho = FSer.const(0, n)
    for _ in range(n + 2):
        A = rho * (2 * R0) + rho * rho
        rho = rho + (psi - poly_in(fco, A, n, start=1)) * (1.0 / a1)
    gamma = [one * R0 + rho, FSer.const(0, n), one * Z0]

    def Bfield(X):
        sg = X[0] * X[0] + X[1] * X[1]; isg = sg.inv()
        A = sg - s0; Zs = X[2] - Z0
        Pa, Pz = compose(Phi_a, A, Zs), compose(Phi_z, A, Zs)
        Fp = Fp_of(compose(Phi, A, Zs))
        return [-(Pz * X[0] + Fp * X[1]) * isg, (Fp * X[0] - Pz * X[1]) * isg, Pa * 2]

    X = list(gamma)
    for _ in range(n + 1):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Xp = [X[i].d(0) for i in range(3)]; Xt = [X[i].d(1) for i in range(3)]
    u = [-X[1], X[0], FSer.const(0, n)]
    dot = lambda p, q: p[0] * q[0] + p[1] * q[1] + p[2] * q[2]
    gpp, gps, gpt = dot(Xp, Xp), dot(Xp, u), dot(Xp, Xt)
    gss, gst, gtt = dot(u, u), dot(u, Xt), dot(Xt, Xt)
    E = gss * gtt - gst * gst; F = -(gps * gtt - gpt * gst)
    b, C, w = gtt, gst, gpt
    Pser = w.d(1) - b.d(0)
    zero = FSer.const(0, n)
    return {'E': E, 'E_p': E.d(0), 'E_s': zero, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': zero, 'E_pt': E.d(0).d(1),
            'E_ss': zero, 'E_st': zero, 'E_tt': E.d(1).d(1),
            'F': F, 'F_p': F.d(0), 'F_s': zero, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': zero, 'F_pt': F.d(0).d(1),
            'F_ss': zero, 'F_st': zero, 'F_tt': F.d(1).d(1),
            'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
            'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pser, 'P_p': Pser.d(0)}


def build_matrix_float(bg, N, lin_fun, lin_keys):
    args = lin_fun(bg)
    cols = monos(N); ncol = 2 * len(cols)
    rowmaps, nrow = {}, 0
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in range(6)}
    for m in range(6):
        rm = -np.ones((N + 1, N + 1, N + 1), dtype=np.int64)
        for mono in monos(dmax[m]):
            rm[mono] = nrow; nrow += 1
        rowmaps[m] = rm
    M = np.zeros((nrow, ncol))
    ff = lambda a, k: float(np.prod([a - r for r in range(k)])) if k else 1.0
    for (m, jn), cser in zip(lin_keys, args):
        comp = 0 if jn[0] == 'E' else 1
        al = ALPHA[jn[1:]]
        ca = cser.a if isinstance(cser, FSer) else None
        for ci, (i, j, k) in enumerate(cols):
            if i < al[0] or j < al[1] or k < al[2]:
                continue
            fac = ff(i, al[0]) * ff(j, al[1]) * ff(k, al[2])
            i0, j0, k0 = i - al[0], j - al[1], k - al[2]
            A = dmax[m] - (i0 + j0 + k0)
            if A < 0:
                continue
            rows = rowmaps[m][i0:i0 + A + 1, j0, k0:k0 + A + 1]
            if ca is None:
                blk = np.zeros((A + 1, A + 1)); blk[0, 0] = float(cser)
            else:
                blk = ca[:A + 1, :A + 1]
            ok = rows >= 0
            M[rows[ok], comp * len(cols) + ci] += fac * blk[ok]
    return M, cols
