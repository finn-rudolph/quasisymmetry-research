"""V(B) jets mod p (M8).  V(B) = {zeta : div zeta = 0, (sym grad zeta) B = 0}  (P1's kernel = V(B)/Killing).

Base point 0 (local coordinates).  B is any polynomial vector field (only its direction matters; the equations are
LINEAR in B, so the jet matrix is linear in the Taylor coefficients of B).

Level L: columns = Taylor coefficients of zeta_c (c = 0,1,2) of degree <= L; rows = Taylor coefficients of
  E_i = sum_j (d_i zeta_j + d_j zeta_i) B_j   (i = 0,1,2)   and   D = sum_j d_j zeta_j,   degree <= L-1.
(C4's linV system, 480 x 495 at L = 8.)  P1's M_N corresponds to L = N + 2 (zeta-degree = h-degree + 1).

All arithmetic mod P (P < 2^26 so that sums of products fit int64, as in P1's serp.py).
"""
import os
import itertools
import numpy as np

P = int(os.environ.get('M8_PRIME', '67108859'))


def inv_mod(a, p=None):
    p = P if p is None else p
    a = int(a) % p
    if a == 0:
        raise ZeroDivisionError('division by zero mod p')
    return pow(a, p - 2, p)


def monos(L):
    return [m for d in range(L + 1) for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


# ---------------------------------------------------------------- truncated series in 3 variables, mod P
class S3:
    """Dense truncated power series in (x, y, z), total degree <= n, coefficients mod P."""
    __slots__ = ('a', 'n')
    _mask = {}

    def __init__(self, a, n):
        self.a = a
        self.n = n

    @staticmethod
    def mask(n):
        if n not in S3._mask:
            i = np.arange(n + 1)
            S3._mask[n] = (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= n
        return S3._mask[n]

    @staticmethod
    def const(c, n):
        a = np.zeros((n + 1,) * 3, dtype=np.int64)
        a[0, 0, 0] = int(c) % P
        return S3(a, n)

    @staticmethod
    def var(ax, n):
        a = np.zeros((n + 1,) * 3, dtype=np.int64)
        idx = [0, 0, 0]
        idx[ax] = 1
        a[tuple(idx)] = 1
        return S3(a, n)

    def _co(self, o):
        if isinstance(o, S3):
            return o
        return S3.const(int(o), self.n)

    def __add__(self, o):
        o = self._co(o)
        return S3((self.a + o.a) % P, self.n)

    __radd__ = __add__

    def __neg__(self):
        return S3((-self.a) % P, self.n)

    def __sub__(self, o):
        o = self._co(o)
        return S3((self.a - o.a) % P, self.n)

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        if not isinstance(o, S3):
            return S3(self.a * (int(o) % P) % P, self.n)
        n = self.n
        out = np.zeros_like(self.a)
        nz = np.argwhere(self.a)
        for (i, j, k) in nz:
            c = int(self.a[i, j, k])
            out[i:, j:, k:] = (out[i:, j:, k:] + c * o.a[:n + 1 - i, :n + 1 - j, :n + 1 - k]) % P
        out[~S3.mask(n)] = 0
        return S3(out, n)

    __rmul__ = __mul__

    def inv(self):
        b = S3.const(inv_mod(self.a[0, 0, 0]), self.n)
        for _ in range(int(np.ceil(np.log2(self.n + 1))) + 1):
            b = b * (2 - self * b)
        return b

    def sqrt(self, r0):
        assert (r0 * r0 - int(self.a[0, 0, 0])) % P == 0
        b = S3.const(r0, self.n)
        h = inv_mod(2)
        for _ in range(int(np.ceil(np.log2(self.n + 1))) + 2):
            b = (b + self * b.inv()) * h
        return b

    def d(self, ax):
        n = self.n
        a = np.zeros_like(self.a)
        k = np.arange(1, n + 1, dtype=np.int64)
        sl_to = [slice(None)] * 3
        sl_from = [slice(None)] * 3
        sl_to[ax] = slice(0, n)
        sl_from[ax] = slice(1, n + 1)
        shape = [1, 1, 1]
        shape[ax] = n
        a[tuple(sl_to)] = self.a[tuple(sl_from)] * k.reshape(shape) % P
        return S3(a, n)

    def comp(self, X):
        """Composition self(X[0], X[1], X[2]) with X series without constant term... general: Horner in 3 vars."""
        n = self.n
        out = S3.const(0, n)
        # powers
        pw = []
        for ax in range(3):
            row = [S3.const(1, n)]
            for _ in range(n):
                row.append(row[-1] * X[ax])
            pw.append(row)
        for (i, j, k) in np.argwhere(self.a):
            out = out + pw[0][i] * pw[1][j] * pw[2][k] * int(self.a[i, j, k])
        return out


def q(x):
    from fractions import Fraction
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


# ---------------------------------------------------------------- V(B) jet matrix
class Layout:
    def __init__(self, L):
        self.L = L
        self.cm = monos(L)
        self.rm = monos(L - 1)
        self.nc1 = len(self.cm)
        self.nr1 = len(self.rm)
        self.ncol = 3 * self.nc1
        self.nrow = 4 * self.nr1
        self.cidx = {m: i for i, m in enumerate(self.cm)}
        tab = -np.ones((L + 1,) * 3, dtype=np.int64)
        for i, m in enumerate(self.rm):
            tab[m] = i
        self.rtab = tab
        self.coldeg = np.array([sum(m) for m in self.cm] * 3)

    def col(self, c, m):
        return c * self.nc1 + self.cidx[tuple(m)]


def bmonos(Bc, m):
    """nonzero monomials of degree <= m of the coefficient array Bc: (exps (K,3), vals (K,))."""
    n = Bc.shape[0] - 1
    i = np.arange(n + 1)
    deg = i[:, None, None] + i[None, :, None] + i[None, None, :]
    sel = (deg <= m) & (Bc != 0)
    ex = np.argwhere(sel)
    return ex, Bc[sel]


def build(B, L, lay=None):
    """B: list of 3 coefficient arrays (shape (n+1,)^3, n >= L-1) or S3.  Returns int64 matrix (nrow x ncol)."""
    lay = lay or Layout(L)
    Ba = [b.a if isinstance(b, S3) else b for b in B]
    assert Ba[0].shape[0] >= L, 'B needs degree >= L-1'
    M = np.zeros((lay.nrow, lay.ncol), dtype=np.int64)
    cache = {}

    def bm(c, m):
        if (c, m) not in cache:
            cache[(c, m)] = bmonos(Ba[c], m)
        return cache[(c, m)]

    def add(eq, sig, c_B, fac, col, m):
        ex, va = bm(c_B, m)
        if len(va) == 0:
            return
        tg = ex + np.array(sig)
        r = lay.rtab[tg[:, 0], tg[:, 1], tg[:, 2]]
        ok = r >= 0
        rows = eq * lay.nr1 + r[ok]
        M[rows, col] = (M[rows, col] + fac * va[ok]) % P

    for c in range(3):
        for al in lay.cm:
            d = sum(al)
            if d == 0:
                continue
            col = lay.col(c, al)
            m = L - d          # max degree of B monomials that can land in rows of degree <= L-1
            for i in range(3):
                if al[i] == 0:
                    continue
                sig = list(al)
                sig[i] -= 1
                # E_i  +=  al_i x^sig B_c
                add(i, sig, c, al[i], col, m)
                # E_c  +=  al_i x^sig B_i      (the (d_j zeta_c) B_j term with j = i)
                add(c, sig, i, al[i], col, m)
            if al[c] > 0:
                sig = list(al)
                sig[c] -= 1
                r = lay.rtab[tuple(sig)]
                if r >= 0:
                    M[3 * lay.nr1 + r, col] = (M[3 * lay.nr1 + r, col] + al[c]) % P
    return M, lay


# ---------------------------------------------------------------- linear algebra mod P
def rref(M):
    M = M % P
    nrow, ncol = M.shape
    r, piv = 0, []
    for c in range(ncol):
        if r == nrow:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r] = M[r] * inv_mod(int(M[r, c])) % P
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - M[others, c][:, None] * M[r][None, :]) % P
        piv.append(c)
        r += 1
    return r, piv, M


def rank(M):
    return rref(M.copy())[0]


def kernel(M):
    """basis of the right kernel (columns of returned array), mod P."""
    r, piv, R = rref(M.copy())
    ncol = M.shape[1]
    free = [c for c in range(ncol) if c not in set(piv)]
    K = np.zeros((ncol, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        K[f, j] = 1
        for i, pc in enumerate(piv):
            K[pc, j] = (-R[i, f]) % P
    return K


def left_kernel(M):
    return kernel(M.T.copy()).T


def proj_dims(M, lay, kmax=None):
    """dim of the projection of ker M onto K-jets (columns of degree <= K), K = 0..kmax."""
    order = np.argsort(-lay.coldeg, kind='stable')
    r, piv, _ = rref(M[:, order].copy())
    free = sorted(set(range(M.shape[1])) - set(piv))
    fd = lay.coldeg[order][free]
    kmax = lay.L if kmax is None else kmax
    return [int(np.sum(fd <= K)) for K in range(kmax + 1)], M.shape[1] - r


# ---------------------------------------------------------------- strain at the base point
SYM = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def strain_rows(lay):
    """6 x ncol functionals: S_ij(0) = (d_j zeta_i + d_i zeta_j)/2 (times 2, harmless)."""
    R = np.zeros((6, lay.ncol), dtype=np.int64)
    for k, (i, j) in enumerate(SYM):
        ej = [0, 0, 0]
        ej[j] = 1
        ei = [0, 0, 0]
        ei[i] = 1
        R[k, lay.col(i, ej)] += 1
        R[k, lay.col(j, ei)] += 1
    return R % P


def strain_space(B0):
    """basis (2 x 6, in SYM coordinates of S) of {S symmetric: S B0 = 0, tr S = 0}, and a complement (4 x 6)."""
    # constraints on s = (S00,S01,S02,S11,S12,S22)
    b = [int(v) % P for v in B0]
    Cn = np.zeros((4, 6), dtype=np.int64)
    # (S b)_0 = S00 b0 + S01 b1 + S02 b2
    Cn[0, [0, 1, 2]] = [b[0], b[1], b[2]]
    Cn[1, [1, 3, 4]] = [b[0], b[1], b[2]]
    Cn[2, [2, 4, 5]] = [b[0], b[1], b[2]]
    Cn[3, [0, 3, 5]] = [1, 1, 1]
    K = kernel(Cn)        # 6 x 2
    assert K.shape[1] == 2
    # complement: standard basis vectors not in span(K) -> choose 4 of them greedily
    comp = []
    cur = K.T.copy()
    for e in range(6):
        v = np.zeros(6, dtype=np.int64)
        v[e] = 1
        trial = np.vstack([cur, v])
        if rank(trial) > cur.shape[0]:
            cur = trial
            comp.append(v)
        if len(comp) == 4:
            break
    return K.T % P, np.array(comp)


def sym_to_G(s):
    """symmetric 3x3 from SYM coordinates."""
    G = np.zeros((3, 3), dtype=np.int64)
    for k, (i, j) in enumerate(SYM):
        G[i, j] = s[k]
        G[j, i] = s[k]
    return G % P


def deg1_vector(lay, G):
    """column vector whose degree-1 block is zeta_i = sum_j G_ij x_j."""
    v = np.zeros(lay.ncol, dtype=np.int64)
    for i in range(3):
        for j in range(3):
            ej = [0, 0, 0]
            ej[j] = 1
            v[lay.col(i, ej)] = G[i, j] % P
    return v


def split_strain(M, lay, B0):
    """Column basis change: returns (A2, As) with A2 = M on the complement W (all columns except degree 1,
    plus degree-1 directions with strain in the complement C4 or antisymmetric), As = M e1, M e2 (n x 2)."""
    Sb, Cb = strain_space(B0)
    deg1 = [lay.col(i, e) for i in range(3) for e in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]
    keep = [c for c in range(lay.ncol) if c not in set(deg1)]
    W = []
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        G = np.zeros((3, 3), dtype=np.int64)
        G[i, j] = 1
        G[j, i] = P - 1
        W.append(deg1_vector(lay, G))
    for c4 in Cb:
        W.append(deg1_vector(lay, sym_to_G(c4)))
    Wm = np.array(W).T % P                          # ncol x 7
    A2 = np.hstack([M[:, keep], (M @ Wm) % P]) % P
    E = np.array([deg1_vector(lay, sym_to_G(s)) for s in Sb]).T % P
    As = (M @ E) % P
    return A2, As, Sb
