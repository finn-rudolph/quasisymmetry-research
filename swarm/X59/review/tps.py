"""Truncated power series in s with exact rational coefficients (referee's own helper for X59).

A series is a list c[0..N] of Fractions meaning sum c[j] s^j + O(s^(N+1)). Differentiation lowers the order by one.
"""
from fractions import Fraction as Fr


class S:
    def __init__(self, c, n):
        self.n = n
        c = [Fr(a) for a in c][: n + 1]
        self.c = c + [Fr(0)] * (n + 1 - len(c))

    @staticmethod
    def const(a, n):
        return S([a], n)

    def _co(self, o):
        if isinstance(o, S):
            return o
        return S.const(o, self.n)

    def __add__(self, o):
        o = self._co(o)
        n = min(self.n, o.n)
        return S([self.c[j] + o.c[j] for j in range(n + 1)], n)

    __radd__ = __add__

    def __neg__(self):
        return S([-a for a in self.c], self.n)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        if not isinstance(o, S):
            o = Fr(o)
            return S([a * o for a in self.c], self.n)
        n = min(self.n, o.n)
        c = [Fr(0)] * (n + 1)
        for i in range(n + 1):
            ai = self.c[i]
            if ai == 0:
                continue
            for j in range(n + 1 - i):
                c[i + j] += ai * o.c[j]
        return S(c, n)

    __rmul__ = __mul__

    def inv(self):
        a0 = self.c[0]
        assert a0 != 0
        n = self.n
        b = [Fr(0)] * (n + 1)
        b[0] = 1 / a0
        for k in range(1, n + 1):
            s = sum(self.c[i] * b[k - i] for i in range(1, k + 1))
            b[k] = -s / a0
        return S(b, n)

    def __truediv__(self, o):
        if not isinstance(o, S):
            return self * (1 / Fr(o))
        return self * o.inv()

    def __rtruediv__(self, o):
        return self._co(o) * self.inv()

    def __pow__(self, k):
        assert isinstance(k, int) and k >= 0
        r = S.const(1, self.n)
        for _ in range(k):
            r = r * self
        return r

    def d(self):
        if self.n == 0:
            raise ValueError("order exhausted")
        return S([j * self.c[j] for j in range(1, self.n + 1)], self.n - 1)

    def integ(self, a0=0):
        return S([Fr(a0)] + [self.c[j] / (j + 1) for j in range(self.n + 1)], self.n + 1)

    def trunc(self, n):
        return S(self.c[: n + 1], n)

    def is_zero(self):
        return all(a == 0 for a in self.c)

    def __repr__(self):
        return f"S({[str(a) for a in self.c]}, n={self.n})"
