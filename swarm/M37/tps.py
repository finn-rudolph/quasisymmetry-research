"""M37 tps: truncated power series in (x, y, z) (total degree <= d), dense coefficient vectors, for float / complex /
object (mpmath, Fraction) coefficients.  Used to differentiate invariants of a jet along the axis (field line through 0).
"""
import numpy as np


class Ring:
    def __init__(self, d, dtype=float):
        self.d = d
        self.dtype = dtype
        self.mons = [(i, j, k) for t in range(d + 1) for i in range(t, -1, -1) for j in range(t - i, -1, -1) for k in [t - i - j]]
        self.idx = {m: a for a, m in enumerate(self.mons)}
        self.n = len(self.mons)
        self.deg = np.array([sum(m) for m in self.mons])
        I, J, K = [], [], []
        for a, ma in enumerate(self.mons):
            for b, mb in enumerate(self.mons):
                if self.deg[a] + self.deg[b] <= d:
                    I.append(a); J.append(b); K.append(self.idx[(ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])])
        self.I, self.J, self.K = np.array(I), np.array(J), np.array(K)
        # derivative tables
        self.dtab = []
        for c in range(3):
            src, dst, fac = [], [], []
            for a, m in enumerate(self.mons):
                if m[c] > 0:
                    mm = list(m); mm[c] -= 1
                    src.append(a); dst.append(self.idx[tuple(mm)]); fac.append(m[c])
            self.dtab.append((np.array(src), np.array(dst), np.array(fac)))

    def zero(self):
        if self.dtype is object:
            v = np.empty(self.n, dtype=object); v[:] = 0
            return v
        return np.zeros(self.n, dtype=self.dtype)

    def const(self, c):
        v = self.zero(); v[0] = c
        return v

    def mul(self, x, y):
        out = self.zero()
        np.add.at(out, self.K, x[self.I] * y[self.J])
        return out

    def diff(self, x, c):
        src, dst, fac = self.dtab[c]
        out = self.zero()
        out[dst] = x[src] * fac
        return out          # exact for degree <= d-1; the top degree of the result is lost (truncation)

    def inv(self, x):
        """1/x by Newton iteration on the series (x[0] != 0)"""
        y = self.const(1 / x[0])
        two = self.const(2)
        for _ in range(int(np.ceil(np.log2(self.d + 1))) + 1):
            y = self.mul(y, two - self.mul(x, y))
        return y

    def sqrt(self, x, s0=None):
        """sqrt(x) with constant term s0 (default: principal sqrt of x[0])"""
        if s0 is None:
            s0 = x[0] ** 0.5 if self.dtype is not object else x[0].sqrt() if hasattr(x[0], 'sqrt') else x[0] ** 0.5
        y = self.const(s0)
        half = 1 / (s0 * 0 + 2)
        for _ in range(int(np.ceil(np.log2(self.d + 1))) + 1):
            y = (y + self.mul(x, self.inv(y))) * half
        return y

    def from_poly(self, coeffs):
        """coeffs: dict {(i,j,k): c}; monomials of degree > d are dropped"""
        v = self.zero()
        for m, c in coeffs.items():
            if sum(m) <= self.d:
                v[self.idx[m]] += c
        return v


class Vec:
    """helpers for 3-vectors / 3x3 matrices of series"""
    def __init__(self, R):
        self.R = R

    def dot(self, a, b):
        R = self.R
        return R.mul(a[0], b[0]) + R.mul(a[1], b[1]) + R.mul(a[2], b[2])

    def cross(self, a, b):
        R = self.R
        return [R.mul(a[1], b[2]) - R.mul(a[2], b[1]), R.mul(a[2], b[0]) - R.mul(a[0], b[2]), R.mul(a[0], b[1]) - R.mul(a[1], b[0])]

    def scal(self, f, a):
        return [self.R.mul(f, c) for c in a]

    def matvec(self, M, a):
        R = self.R
        return [R.mul(M[i][0], a[0]) + R.mul(M[i][1], a[1]) + R.mul(M[i][2], a[2]) for i in range(3)]

    def grad(self, f):
        return [self.R.diff(f, c) for c in range(3)]

    def dirder(self, a, f):
        """(a . grad) f"""
        R = self.R
        return R.mul(a[0], R.diff(f, 0)) + R.mul(a[1], R.diff(f, 1)) + R.mul(a[2], R.diff(f, 2))

    def det(self, a, b, c):
        return self.dot(a, self.cross(b, c))
