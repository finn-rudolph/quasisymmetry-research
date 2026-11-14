"""M12 library: 3-variable truncated power series mod p and the extended (class (c)) linearised flatness matrix
at an ARBITRARY background jet (s-dependence allowed), from ext_sym.pkl (no background relations used).

Unknowns (columns): dE, dF (monomials psi^i s^j t^k, degree <= N), dL = dLambda (psi^i s^j), dc (psi^i s^j).
Rows: the five second-order Ricci numerators (pp, ps, pt, ss, st) to degree N-2, Raychaudhuri (tt) to N-1.
Arithmetic mod P (prime < 2^26, from env M12_PRIME or P1_PRIME, default 67108859).
"""
import os, pickle, itertools
import numpy as np
import sympy as sp

P = int(os.environ.get('M12_PRIME', os.environ.get('P1_PRIME', '67108859')))


def inv_mod(a):
    a %= P
    if a == 0:
        raise ZeroDivisionError('division by zero mod p')
    return pow(int(a), P - 2, P)


class S3:
    """Truncated power series in (psi, s, t) mod P, total degree <= n; a[i,j,k] = coefficient of psi^i s^j t^k."""
    __slots__ = ('a', 'n')
    _mask = {}

    def __init__(self, a, n):
        self.a, self.n = a, n

    @staticmethod
    def mask(n):
        if n not in S3._mask:
            i = np.arange(n + 1)
            S3._mask[n] = (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= n
        return S3._mask[n]

    @staticmethod
    def zero(n):
        return S3(np.zeros((n + 1,) * 3, dtype=np.int64), n)

    @staticmethod
    def const(c, n):
        z = S3.zero(n); z.a[0, 0, 0] = int(c) % P
        return z

    def _co(self, o):
        if isinstance(o, S3):
            return o
        if isinstance(o, (int, np.integer)):
            return S3.const(int(o), self.n)
        if isinstance(o, sp.Rational):
            return S3.const(int(o.p) * inv_mod(int(o.q)), self.n)
        raise TypeError(type(o))

    def __add__(self, o):
        o = self._co(o); return S3((self.a + o.a) % P, self.n)
    __radd__ = __add__

    def __neg__(self):
        return S3((-self.a) % P, self.n)

    def __sub__(self, o):
        o = self._co(o); return S3((self.a - o.a) % P, self.n)

    def __rsub__(self, o):
        o = self._co(o); return S3((o.a - self.a) % P, self.n)

    def __mul__(self, o):
        if isinstance(o, (int, np.integer)):
            return S3(self.a * (int(o) % P) % P, self.n)
        o = self._co(o)
        n = self.n
        c = np.zeros_like(self.a)
        nz = np.argwhere(self.a)
        for (i, j, k) in nz:
            if i + j + k > n:
                continue
            c[i:, j:, k:] = (c[i:, j:, k:] + int(self.a[i, j, k]) * o.a[:n + 1 - i, :n + 1 - j, :n + 1 - k]) % P
        c[~S3.mask(n)] = 0
        return S3(c, n)
    __rmul__ = __mul__

    def __pow__(self, k):
        out = S3.const(1, self.n)
        for _ in range(int(k)):
            out = out * self
        return out

    def d(self, ax):
        """derivative along axis ax (0: psi, 1: s, 2: t); degree drops by one."""
        n = self.n
        b = np.zeros_like(self.a)
        idx = np.arange(1, n + 1)
        sl = [slice(None)] * 3
        sl[ax] = slice(1, None)
        shp = [1, 1, 1]; shp[ax] = n
        tmp = self.a[tuple(sl)] * idx.reshape(shp) % P
        sl2 = [slice(None)] * 3; sl2[ax] = slice(0, n)
        b[tuple(sl2)] = tmp
        b[~S3.mask(n)] = 0
        return S3(b, n)

    def trunc(self, m):
        b = self.a.copy(); b[~S3.mask(m)] = 0
        return S3(b, self.n)

    def is_zero(self, m=None):
        m = self.n if m is None else m
        return not np.any(self.a[S3.mask(m)])


def monos3(N):
    return [(i, j, d - i - j) for d in range(N + 1) for i in range(d + 1) for j in range(d - i + 1)]


def monos2(N):
    return [(i, d - i) for d in range(N + 1) for i in range(d + 1)]


DER = {'': (0, 0, 0), '_p': (1, 0, 0), '_s': (0, 1, 0), '_t': (0, 0, 1), '_pp': (2, 0, 0), '_ps': (1, 1, 0),
       '_pt': (1, 0, 1), '_ss': (0, 2, 0), '_st': (0, 1, 1), '_tt': (0, 0, 2)}


def jets_from(funcs):
    """funcs: dict name -> S3 (E, F, b, W, C) -> dict of all jet symbols up to order 2."""
    out = {}
    for nm, f in funcs.items():
        for suf, al in DER.items():
            g = f
            for ax in range(3):
                for _ in range(al[ax]):
                    g = g.d(ax)
            out[nm + suf] = g
    return out


_SYM = None


def load_sym(path='swarm/M12/ext_sym.pkl'):
    global _SYM
    if _SYM is None:
        dat = pickle.load(open(path, 'rb'))
        keys = sorted(dat['lin'].keys())
        syms = sorted({str(x) for k in keys for x in dat['lin'][k].free_symbols})
        exprs = []
        for k in keys:
            e = dat['lin'][k]
            # clear rational coefficients: keep as sympy Rational -> handled by S3._co via lambdify? use integer form
            exprs.append(e)
        fl = sp.lambdify([sp.Symbol(nm) for nm in syms], exprs, modules=[{}], cse=True)
        _SYM = (dat, keys, syms, fl)
    return _SYM


def coeff_series(jets):
    dat, keys, syms, fl = load_sym()
    vals = fl(*[jets[nm] for nm in syms])
    n = jets['E'].n
    out = []
    for v in vals:
        if not isinstance(v, S3):
            v = S3.const(int(v), n) if not isinstance(v, sp.Rational) else S3.const(0, n)._co(v)
        out.append(v)
    return keys, out


def build(jets, N, unknowns=('E', 'F', 'L', 'c'), eqs=range(6), dmax=None):
    """Extended matrix at the background jets. Returns (M, meta, rowmeta)."""
    keys, cs = coeff_series(jets)
    if dmax is None:
        dmax = {m: (N - 1 if m == 5 else N - 2) for m in eqs}
    rowmap, rowmeta, nrow = {}, [], 0
    for m in eqs:
        rm = -np.ones((N + 2,) * 3, dtype=np.int64)
        for mono in monos3(dmax[m]):
            rm[mono] = nrow; nrow += 1; rowmeta.append((m, mono))
        rowmap[m] = rm
    meta = []
    for u in unknowns:
        if u in ('E', 'F'):
            meta += [(u, mo) for mo in monos3(N)]
        else:
            meta += [(u, (i, j, 0)) for (i, j) in monos2(N)]
    colidx = {mt: ci for ci, mt in enumerate(meta)}
    M = np.zeros((nrow, len(meta)), dtype=np.int64)
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) if k else 1
    umap = {'E': 'E', 'F': 'F', 'W': 'L', 'C': 'c'}
    for (m, jn), cser in zip(keys, cs):
        if m not in rowmap:
            continue
        u = umap[jn[0]]
        if u not in unknowns:
            continue
        al = DER[jn[1:]]
        rm = rowmap[m]
        for mt in meta:
            if mt[0] != u:
                continue
            nu = mt[1]
            if nu[0] < al[0] or nu[1] < al[1] or nu[2] < al[2]:
                continue
            s0 = (nu[0] - al[0], nu[1] - al[1], nu[2] - al[2])
            A = dmax[m] - sum(s0)
            if A < 0:
                continue
            fac = ff(nu[0], al[0]) * ff(nu[1], al[1]) * ff(nu[2], al[2]) % P
            blk = cser.a[:A + 1, :A + 1, :A + 1]
            rows = rm[s0[0]:s0[0] + A + 1, s0[1]:s0[1] + A + 1, s0[2]:s0[2] + A + 1]
            ok = (rows >= 0) & (blk != 0)
            if not ok.any():
                continue
            ci = colidx[mt]
            M[rows[ok], ci] = (M[rows[ok], ci] + fac * blk[ok]) % P
    return M, meta, rowmeta


def rref(M):
    """row reduce mod P; returns (rank, pivot columns, reduced matrix)."""
    M = M.copy() % P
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
        oth = np.nonzero(M[:, c])[0]
        oth = oth[oth != r]
        if len(oth):
            M[oth] = (M[oth] - M[oth, c][:, None] * M[r][None, :]) % P
        piv.append(c); r += 1
    return r, piv, M


def rank(M):
    if M.shape[0] == 0 or M.shape[1] == 0:
        return 0
    return rref(M)[0]


def kernel(M):
    nr, nc = M.shape
    r, piv, R = rref(M)
    ps = set(piv)
    free = [c for c in range(nc) if c not in ps]
    K = np.zeros((len(free), nc), dtype=np.int64)
    for a, f in enumerate(free):
        K[a, f] = 1
        for i, pc in enumerate(piv):
            K[a, pc] = (-R[i, f]) % P
    return K


def frac(x):
    from fractions import Fraction
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


def seed_background(N, name='A', n_extra=3):
    """Background jets (s-independent) from P1's Solov'ev seed, as S3 series of degree N + n_extra."""
    import sys
    sys.path.insert(0, 'swarm/P1')
    import serp
    assert serp.P == P, 'prime mismatch with P1 serp'
    from seed import solovev_seed
    from rigid_rank import SEEDS
    n = N + n_extra
    bg = solovev_seed(n, *SEEDS[name], verbose=False)

    def lift(ser):  # 2D (psi, t) -> 3D (psi, s, t)
        z = S3.zero(n)
        z.a[:, 0, :] = ser.a[:n + 1, :n + 1]
        z.a[~S3.mask(n)] = 0
        return z
    funcs = {'E': lift(bg['E']), 'F': lift(bg['F']), 'b': lift(bg['b']), 'W': lift(bg['w']), 'C': lift(bg['C'])}
    return funcs


def random_background(n, rng, structured=True, s_dep=True):
    """Random jets. structured: b = b(psi,t), C = C(psi,s), W_t = b_psi + P(psi) (class (c) relations)."""
    def rnd(dims):
        z = S3.zero(n)
        a = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
        for ax in range(3):
            if ax not in dims:
                sl = [slice(None)] * 3; sl[ax] = slice(1, None)
                a[tuple(sl)] = 0
        a[~S3.mask(n)] = 0
        z.a = a
        return z
    allv = (0, 1, 2) if s_dep else (0, 2)
    E, F = rnd(allv), rnd(allv)
    if structured:
        b = rnd((0, 2)); C = rnd((0, 1) if s_dep else (0,))
        Pp = rnd((0,))
        # W = w(psi,t) + Lambda(psi,s), w_t = b_psi + P  ->  w = int_0^t (b_psi + P) dt + w0(psi)
        wt = b.d(0) + Pp
        w = S3.zero(n)
        for k in range(n):
            w.a[:, :, k + 1] = wt.a[:, :, k] * inv_mod(k + 1) % P
        w = w + rnd((0,))
        W = w + (rnd((0, 1)) if s_dep else S3.zero(n))
        W.a[~S3.mask(n)] = 0
    else:
        b = rnd((0, 2)); C = rnd((0, 1)); W = rnd((0, 1, 2))
    return {'E': E, 'F': F, 'b': b, 'W': W, 'C': C}
