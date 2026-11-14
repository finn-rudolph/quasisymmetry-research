"""Dual-number truncated power series over F_p: a + eps*b, eps^2 = 0 (same API as P1's serp.Ser).
Used to get exact first derivatives of symmetric (GS) jets and of P1's matrix along a parameter."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import Ser, P, inv_mod


class DSer:
    __slots__ = ('a', 'b', 'n')

    def __init__(self, a, b, n):
        self.a, self.b, self.n = a, b, n

    @staticmethod
    def lift(s):
        return DSer(s.a.copy(), np.zeros_like(s.a), s.n)

    @staticmethod
    def const(c, n, dc=0):
        x = Ser.const(c, n)
        return DSer(x.a, Ser.const(dc, n).a, n)

    def val(self):
        return Ser(self.a, self.n)

    def der(self):
        return Ser(self.b, self.n)

    def _c(self, o):
        if isinstance(o, DSer):
            return o
        if isinstance(o, Ser):
            return DSer.lift(o)
        if isinstance(o, (int, np.integer)):
            return DSer.const(int(o), self.n)
        return NotImplemented

    def __add__(self, o):
        o = self._c(o)
        return DSer((self.a + o.a) % P, (self.b + o.b) % P, self.n)
    __radd__ = __add__

    def __neg__(self):
        return DSer((-self.a) % P, (-self.b) % P, self.n)

    def __sub__(self, o):
        o = self._c(o)
        return DSer((self.a - o.a) % P, (self.b - o.b) % P, self.n)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if isinstance(o, (int, np.integer)):
            k = int(o) % P
            return DSer(self.a * k % P, self.b * k % P, self.n)
        o = self._c(o)
        A, B, A2, B2 = Ser(self.a, self.n), Ser(self.b, self.n), Ser(o.a, self.n), Ser(o.b, self.n)
        return DSer((A * A2).a, ((A * B2) + (B * A2)).a, self.n)
    __rmul__ = __mul__

    def __pow__(self, k):
        out = DSer.const(1, self.n)
        for _ in range(int(k)):
            out = out * self
        return out

    def inv(self):
        Ai = Ser(self.a, self.n).inv()
        return DSer(Ai.a, (-(Ai * Ser(self.b, self.n) * Ai)).a, self.n)

    def __truediv__(self, o):
        if isinstance(o, (int, np.integer)):
            return self * inv_mod(int(o))
        return self * self._c(o).inv()

    def __rtruediv__(self, o):
        return self.inv() * o

    def sqrt(self, r0):
        S = Ser(self.a, self.n).sqrt(r0)
        return DSer(S.a, (Ser(self.b, self.n) * (S * 2).inv()).a, self.n)

    def d(self, ax):
        return DSer(Ser(self.a, self.n).d(ax).a, Ser(self.b, self.n).d(ax).a, self.n)

    def integ(self, ax):
        return DSer(Ser(self.a, self.n).integ(ax).a, Ser(self.b, self.n).integ(ax).a, self.n)

    def is_zero(self, deg=None):
        return Ser(self.a, self.n).is_zero(deg) and Ser(self.b, self.n).is_zero(deg)
