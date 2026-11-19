# Last updated 2026-11-19 17:40 by M59
"""lseries.py: local intersection data of two plane curves at an algebraic point, by a smooth branch.

Field K = k[a] / (q(a)), k = Q (Fractions) or F_p (ints), q irreducible over k (degree 1 allowed: K = k).
  jets(D, eta, N):   the coefficients of x^j s^b (j, b <= N) of D(eta + x, s) in K (D: dict (a, b) -> integer);
  branch_order(F, G, N): F, G dicts (j, b) -> K element (local coordinates (x, s) at the point, both vanishing there).
      If F has a non-zero coefficient at x^0 s^1 (F smooth, s = phi(x) on its branch), returns ord_x G(x, phi(x))
      computed mod x^(N+1) (N + 1 if it vanishes to that order); this is the local intersection multiplicity
      i(F, G) when it is <= N, and a lower bound N + 1 otherwise.  None if F's s-linear coefficient is zero.
Facts used: for F smooth at the point with dF/ds != 0, F = (s - phi(x)) * unit in K[[x, s]], so
i(F, G) = dim K[[x, s]] / (s - phi, G) = ord_x G(x, phi(x)); and G(x, phi) mod x^(N+1) depends only on phi mod x^(N+1)
and on the coefficients of G with j + b <= N... (every monomial x^j s^b with b >= 1 has order >= j + b on the branch,
since phi = O(x)), so truncating F and G to j, b <= N is exact for this computation."""
from fractions import Fraction


class Field:
    def __init__(self, q, p=None):
        """q: coefficients of the minimal polynomial (low -> high, leading coefficient non-zero); p: None for Q"""
        self.p = p
        self.n = len(q) - 1
        lc = self.c(q[-1])
        self.q = [self.mul0(self.c(x), self.inv0(lc)) for x in q]      # monic

    # base field
    def c(self, x):
        if self.p is None:
            return Fraction(x)
        x = Fraction(x)
        return x.numerator % self.p * pow(x.denominator, -1, self.p) % self.p

    def mul0(self, x, y):
        return x * y if self.p is None else x * y % self.p

    def add0(self, x, y):
        return x + y if self.p is None else (x + y) % self.p

    def inv0(self, x):
        return 1 / x if self.p is None else pow(x, -1, self.p)

    # K elements: lists of length n
    def zero(self):
        return [self.c(0)] * self.n

    def one(self):
        return [self.c(1)] + [self.c(0)] * (self.n - 1)

    def gen(self):
        e = self.zero()
        if self.n == 1:
            e[0] = self.mul0(-1, self.q[0])
        else:
            e[1] = self.c(1)
        return e

    def const(self, x):
        e = self.zero()
        e[0] = self.c(x)
        return e

    def add(self, u, v):
        return [self.add0(x, y) for x, y in zip(u, v)]

    def neg(self, u):
        return [self.mul0(-1, x) for x in u]

    def sub(self, u, v):
        return self.add(u, self.neg(v))

    def iszero(self, u):
        return all(x == 0 for x in u)

    def mul(self, u, v):
        n = self.n
        r = [self.c(0)] * (2 * n - 1)
        for i, x in enumerate(u):
            if x == 0:
                continue
            for j, y in enumerate(v):
                if y:
                    r[i + j] = self.add0(r[i + j], self.mul0(x, y))
        for k in range(2 * n - 2, n - 1, -1):          # reduce by the monic q
            c = r[k]
            if c:
                for i in range(n):
                    r[k - n + i] = self.add0(r[k - n + i], self.mul0(-1, self.mul0(c, self.q[i])))
                r[k] = self.c(0)
        return r[:n]

    def scal(self, x, u):
        x = self.c(x)
        return [self.mul0(x, y) for y in u]

    def inv(self, u):
        """inverse by solving the n x n linear system (multiplication matrix) over the base field"""
        n = self.n
        cols = []
        e = self.one()
        for i in range(n):
            cols.append(self.mul(u, e))
            e = self.mul(e, self.gen()) if n > 1 else e
        # matrix M with M[:, i] = u * a^i; solve M y = 1
        M = [[cols[i][r] for i in range(n)] + [self.c(1) if r == 0 else self.c(0)] for r in range(n)]
        for col in range(n):
            piv = next(r for r in range(col, n) if M[r][col] != 0)
            M[col], M[piv] = M[piv], M[col]
            ivp = self.inv0(M[col][col])
            M[col] = [self.mul0(ivp, x) for x in M[col]]
            for r in range(n):
                if r != col and M[r][col] != 0:
                    f = M[r][col]
                    M[r] = [self.add0(x, self.mul0(-1, self.mul0(f, y))) for x, y in zip(M[r], M[col])]
        return [M[r][n] for r in range(n)]


def jets(Kf, D, eta, N):
    """{(j, b): K} coefficients of x^j s^b in D(eta + x, s), j, b <= N (Horner in K[x] / (x^(N+1)) for each s-power)"""
    bys = {}
    for (a, b), c in D.items():
        if b <= N:
            bys.setdefault(b, {})[a] = c
    out = {}
    for b, row in bys.items():
        amax = max(row)
        acc = [Kf.zero() for _ in range(N + 1)]
        for a in range(amax, -1, -1):
            # acc = acc * (eta + x) + c_a
            new = [Kf.mul(acc[j], eta) for j in range(N + 1)]
            for j in range(1, N + 1):
                new[j] = Kf.add(new[j], acc[j - 1])
            if a in row:
                new[0] = Kf.add(new[0], Kf.const(row[a]))
            acc = new
        for j in range(N + 1):
            if not Kf.iszero(acc[j]):
                out[(j, b)] = acc[j]
    return out


def branch_order(Kf, F, G, N):
    if (0, 1) not in F or Kf.iszero(F[(0, 1)]):
        return None
    assert (0, 0) not in F and (0, 0) not in G, 'the curves must pass through the point'

    def smul(u, v):                  # truncated series product in K[[x]] / (x^(N+1))
        r = [Kf.zero() for _ in range(N + 1)]
        for i, x in enumerate(u):
            if Kf.iszero(x):
                continue
            for j in range(N + 1 - i):
                if not Kf.iszero(v[j]):
                    r[i + j] = Kf.add(r[i + j], Kf.mul(x, v[j]))
        return r

    def evaluate(H, phi):
        """H(x, phi(x)) mod x^(N+1)"""
        bmax = max(b for (j, b) in H)
        pw = [[Kf.one()] + [Kf.zero() for _ in range(N)]]
        for b in range(1, bmax + 1):
            pw.append(smul(pw[-1], phi))
        r = [Kf.zero() for _ in range(N + 1)]
        for (j, b), c in H.items():
            for k in range(N + 1 - j):
                if not Kf.iszero(pw[b][k]):
                    r[j + k] = Kf.add(r[j + k], Kf.mul(c, pw[b][k]))
        return r
    ia = Kf.inv(F[(0, 1)])
    Fr = {k: v for k, v in F.items() if k != (0, 1)}
    phi = [Kf.zero() for _ in range(N + 1)]
    for _ in range(N + 1):                       # phi = -(1/a01) * sum_(others) F_jb x^j phi^b; one order per step
        val = evaluate(Fr, phi)
        phi = [Kf.neg(Kf.mul(ia, v)) for v in val]
    chk = evaluate(F, phi)
    assert all(Kf.iszero(v) for v in chk), 'branch series does not solve F'
    g = evaluate(G, phi)
    return next((k for k, v in enumerate(g) if not Kf.iszero(v)), N + 1)
