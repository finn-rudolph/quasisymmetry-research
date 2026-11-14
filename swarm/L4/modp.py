"""Small exact (mod p) toolkit: truncated power series in d variables as coefficient vectors, operator matrices,
row reduction.  p < 2^27 so that int64 products of residues and sums of < 500 of them do not overflow... we
reduce after every matmul, and matmuls are done in chunks of 64 columns (see mm)."""
import itertools, numpy as np
from fractions import Fraction

P = 67108837          # prime, = 1 mod 4 (checked in __main__); 2^26 - 27


def inv(a, p=None):
    p = p or P
    return pow(int(a) % p, p - 2, p)


def res(q, p=None):
    p = p or P
    q = Fraction(q)
    return q.numerator % p * inv(q.denominator, p) % p


def sqrt_m1(p=None):
    p = p or P
    for g in range(2, 200):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


def mm(A, B, p=None):
    """A @ B mod p without int64 overflow: entries < 2^26, so chunk the inner dimension by 2^11 terms."""
    p = p or P
    A = A % p; B = B % p
    out = np.zeros((A.shape[0],) + B.shape[1:], dtype=np.int64)
    step = 2048
    for k in range(0, A.shape[1], step):
        out = (out + (A[:, k:k + step] @ B[k:k + step]) % p) % p
    return out


class Series:
    """Truncated power series in d variables, total degree <= M, as int64 vectors mod p."""

    def __init__(self, d, M, p=None):
        self.d, self.M, self.p = d, M, p or P
        self.mons = [m for deg in range(M + 1) for m in itertools.product(range(deg + 1), repeat=d) if sum(m) == deg]
        self.mons = sorted(set(self.mons), key=lambda m: (sum(m), m))
        self.idx = {m: i for i, m in enumerate(self.mons)}
        self.n = len(self.mons)
        self.deg = np.array([sum(m) for m in self.mons])
        # pairs for multiplication
        self._pairs = None

    def zero(self):
        return np.zeros(self.n, dtype=np.int64)

    def const(self, c):
        v = self.zero(); v[0] = res(c, self.p) if not isinstance(c, (int, np.integer)) else c % self.p
        return v

    def var(self, k):
        v = self.zero(); m = [0] * self.d; m[k] = 1; v[self.idx[tuple(m)]] = 1
        return v

    def pairs(self):
        if self._pairs is None:
            I, J, K = [], [], []
            for a, ma in enumerate(self.mons):
                for b, mb in enumerate(self.mons):
                    if sum(ma) + sum(mb) > self.M:
                        break
                    I.append(a); J.append(b); K.append(self.idx[tuple(x + y for x, y in zip(ma, mb))])
            self._pairs = (np.array(I), np.array(J), np.array(K))
        return self._pairs

    def mul(self, a, b):
        I, J, K = self.pairs()
        prod = (a[I] * b[J]) % self.p
        out = np.zeros(self.n, dtype=np.int64)
        np.add.at(out, K, prod)
        return out % self.p

    def mulmat(self, a):
        """matrix of multiplication by series a (acting on coefficient vectors)."""
        I, J, K = self.pairs()
        Mx = np.zeros((self.n, self.n), dtype=np.int64)
        Mx[K, J] = a[I] % self.p          # out K gets a[I] * v[J]; (K, J) pairs are unique for fixed I? no: sum
        # (K,J) determine I uniquely, so plain assignment is correct
        return Mx

    def dmat(self, k):
        Dm = np.zeros((self.n, self.n), dtype=np.int64)
        for j, m in enumerate(self.mons):
            if m[k] > 0:
                mm_ = list(m); mm_[k] -= 1
                Dm[self.idx[tuple(mm_)], j] = m[k] % self.p
        return Dm

    def d_(self, a, k):
        out = self.zero()
        for j, m in enumerate(self.mons):
            if m[k] > 0 and a[j]:
                mm_ = list(m); mm_[k] -= 1
                out[self.idx[tuple(mm_)]] = a[j] * m[k] % self.p
        return out

    def inv_series(self, a):
        """1/a for a[0] != 0 (Newton-free: geometric series)."""
        a0 = inv(a[0], self.p)
        u = a * a0 % self.p; u[0] = 0                  # a = a[0] (1 + u)
        out = self.const(1); term = self.const(1)
        mu = (-u) % self.p
        for _ in range(self.M):
            term = self.mul(term, mu); out = (out + term) % self.p
        return out * a0 % self.p

    def from_poly(self, expr, syms, shift):
        """sympy polynomial in syms, expanded about the point `shift` (rationals)."""
        import sympy as sp
        e = sp.Poly(sp.expand(expr.subs({s: s + c for s, c in zip(syms, shift)}, simultaneous=True)), *syms)
        v = self.zero()
        for mon, c in e.terms():
            if sum(mon) <= self.M:
                v[self.idx[tuple(mon)]] = res(Fraction(int(sp.numer(c)), int(sp.denom(c))), self.p)
        return v


def nullspace(M, p=None):
    """basis (columns) of the right kernel of M mod p."""
    p = p or P
    r, piv, R = rref(M, p, full=True)
    free = [c for c in range(M.shape[1]) if c not in set(piv)]
    V = np.zeros((M.shape[1], len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        V[f, k] = 1
        for j, pc in enumerate(piv):
            V[pc, k] = (-R[j, f]) % p
    return V


def rank(M, p=None):
    return rref(M, p)[0]


def rref(M, p=None, full=False):
    """Row-reduce mod p (copy). Returns rank, pivot columns (and the reduced matrix if full)."""
    p = p or P
    M = M.copy() % p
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
        M[r] = M[r] * inv(M[r, c], p) % p
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - (M[others, c][:, None] * M[r][None, :]) % p) % p
        piv.append(c)
        r += 1
    return (r, piv, M) if full else (r, piv)


if __name__ == "__main__":
    import sympy as sp
    assert sp.isprime(P) and P % 4 == 1, P
    i = sqrt_m1(); assert i * i % P == P - 1
    S = Series(2, 6)
    a = S.const(3); a = (a + S.var(0)) % P
    b = S.inv_series(a)
    assert S.mul(a, b)[0] == 1 and not S.mul(a, b)[1:].any()
    Mx = S.mulmat(a)
    assert (mm(Mx, b[:, None])[:, 0] == S.mul(a, b)).all()
    print("modp ok, P =", P)
