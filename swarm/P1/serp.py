"""Truncated power series in two variables (x0, x1) over the prime field F_p (total degree <= n).

All operations are ring operations or divisions by elements checked to be non-zero mod p, so a result
computed here is the reduction mod p of the exact rational result (denominators coprime to p).
"""
import os
import numpy as np
from scipy.signal import convolve2d

P = int(os.environ.get('P1_PRIME', '67108859'))  # default: prime < 2^26 (checked in selftest)


def inv_mod(a, p=P):
    a %= p
    if a == 0:
        raise ZeroDivisionError('division by zero mod p')
    return pow(int(a), p - 2, p)


class Ser:
    __slots__ = ('a', 'n')
    mask_cache = {}

    def __init__(self, a, n):
        self.a = a
        self.n = n

    # constructors
    @staticmethod
    def mask(n):
        if n not in Ser.mask_cache:
            i = np.arange(n + 1)
            Ser.mask_cache[n] = (i[:, None] + i[None, :] <= n)
        return Ser.mask_cache[n]

    @staticmethod
    def const(c, n):
        a = np.zeros((n + 1, n + 1), dtype=np.int64)
        a[0, 0] = int(c) % P
        return Ser(a, n)

    @staticmethod
    def frac(num, den, n):
        return Ser.const(num % P * inv_mod(den) % P, n)

    @staticmethod
    def var(ax, n):
        a = np.zeros((n + 1, n + 1), dtype=np.int64)
        if ax == 0:
            a[1, 0] = 1
        else:
            a[0, 1] = 1
        return Ser(a, n)

    def _coerce(self, o):
        if isinstance(o, Ser):
            return o
        if isinstance(o, (int, np.integer)):
            return Ser.const(int(o), self.n)
        return NotImplemented

    def __add__(self, o):
        o = self._coerce(o)
        if o is NotImplemented:
            return o
        return Ser((self.a + o.a) % P, self.n)

    __radd__ = __add__

    def __neg__(self):
        return Ser((-self.a) % P, self.n)

    def __sub__(self, o):
        o = self._coerce(o)
        if o is NotImplemented:
            return o
        return Ser((self.a - o.a) % P, self.n)

    def __rsub__(self, o):
        o = self._coerce(o)
        return Ser((o.a - self.a) % P, self.n)

    def __mul__(self, o):
        if isinstance(o, (int, np.integer)):
            return Ser(self.a * (int(o) % P) % P, self.n)
        if not isinstance(o, Ser):
            return NotImplemented
        n = self.n
        c = convolve2d(self.a, o.a)[: n + 1, : n + 1] % P
        c[~Ser.mask(n)] = 0
        return Ser(c, n)

    __rmul__ = __mul__

    def __pow__(self, k):
        assert isinstance(k, (int, np.integer)) and k >= 0
        out = Ser.const(1, self.n)
        base = self
        k = int(k)
        while k:
            if k & 1:
                out = out * base
            k >>= 1
            if k:
                base = base * base
        return out

    def inv(self):
        n = self.n
        b = Ser.const(inv_mod(self.a[0, 0]), n)
        two = Ser.const(2, n)
        for _ in range(int(np.ceil(np.log2(n + 1))) + 1):
            b = b * (two - self * b)
        return b

    def __truediv__(self, o):
        if isinstance(o, (int, np.integer)):
            return self * inv_mod(int(o))
        return self * o.inv()

    def __rtruediv__(self, o):
        return self.inv() * o

    def sqrt(self, r0):
        """Square root with constant term r0 (r0^2 = a[0,0] mod p must hold)."""
        assert (r0 * r0 - int(self.a[0, 0])) % P == 0
        n = self.n
        b = Ser.const(r0, n)
        half = inv_mod(2)
        for _ in range(int(np.ceil(np.log2(n + 1))) + 2):
            b = (b + self * b.inv()) * half
        return b

    def d(self, ax):
        n = self.n
        a = np.zeros_like(self.a)
        k = np.arange(1, n + 1, dtype=np.int64)
        if ax == 0:
            a[:n, :] = self.a[1:, :] * k[:, None] % P
        else:
            a[:, :n] = self.a[:, 1:] * k[None, :] % P
        return Ser(a, n)

    def integ(self, ax):
        n = self.n
        a = np.zeros_like(self.a)
        kinv = np.array([inv_mod(k) for k in range(1, n + 1)], dtype=np.int64)
        if ax == 0:
            a[1:, :] = self.a[:n, :] * kinv[:, None] % P
        else:
            a[:, 1:] = self.a[:, :n] * kinv[None, :] % P
        a[~Ser.mask(n)] = 0
        return Ser(a, n)

    def is_zero(self, deg=None):
        deg = self.n if deg is None else deg
        return not np.any(self.a[Ser.mask(self.n) & (np.add.outer(np.arange(self.n + 1), np.arange(self.n + 1)) <= deg)])

    def maxdeg_nonzero_in(self, ax):
        """Largest exponent of variable ax with a non-zero coefficient (-1 if zero series)."""
        nz = np.argwhere(self.a)
        return int(nz[:, ax].max()) if len(nz) else -1


def selftest():
    import sympy
    assert sympy.isprime(P)
    n = 6
    x, y = Ser.var(0, n), Ser.var(1, n)
    f = Ser.const(3, n) + x * 2 + y * 5 + x * y
    g = f.inv()
    assert (f * g - 1).is_zero()
    h = (f * f).sqrt(3)
    assert (h - f).is_zero()
    assert ((x * x * y).d(0) - x * y * 2).is_zero()
    assert ((x * y * 2).integ(0) - x * x * y).is_zero()
    print('serp selftest ok, p =', P)


if __name__ == '__main__':
    selftest()
