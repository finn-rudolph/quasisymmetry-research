"""Exact model of a conic arc: functions of l are elements sum c_{j,e} k^j w^e (e in {0,1}) of
F[k, 1/k, w] / (w^2 = W2*(2A - k^2 - k^-2)), with D k = w, D w = W2*(-k + k^-3), over a constant field F.
Plugged into qs.py (the literal re-implementation of the packet's definitions) in place of Taylor jets."""
from fractions import Fraction as Fr
import qs


class NF:
    """Q[x]/(x^deg - c): elements as lists of deg Fractions."""
    deg = 4
    c = Fr(1)
    __slots__ = ("v",)

    def __init__(self, v):
        v = [Fr(t) for t in v]
        self.v = v + [Fr(0)] * (self.deg - len(v))

    @classmethod
    def lift(cls, t):
        return t if isinstance(t, NF) else cls([Fr(t)])

    def __add__(self, o):
        o = NF.lift(o); return NF([a + b for a, b in zip(self.v, o.v)])
    __radd__ = __add__

    def __neg__(self): return NF([-a for a in self.v])
    def __sub__(self, o): return self + (-NF.lift(o))
    def __rsub__(self, o): return NF.lift(o) + (-self)

    def __mul__(self, o):
        if isinstance(o, Fun):
            return NotImplemented
        o = NF.lift(o)
        n = self.deg
        r = [Fr(0)] * (2 * n - 1)
        for i, a in enumerate(self.v):
            if a:
                for j, b in enumerate(o.v):
                    if b: r[i + j] += a * b
        for i in range(2 * n - 2, n - 1, -1):
            r[i - n] += r[i] * self.c
        return NF(r[:n])
    __rmul__ = __mul__

    def is_zero(self): return all(a == 0 for a in self.v)
    def __eq__(self, o): return (self - NF.lift(o)).is_zero()
    def __hash__(self): return hash(tuple(self.v))

    def inv(self):
        # solve self * y = 1 by Gaussian elimination on the multiplication matrix
        n = self.deg
        cols = []
        for j in range(n):
            e = NF([Fr(0)] * j + [Fr(1)])
            cols.append((self * e).v)
        M = [[cols[j][i] for j in range(n)] + [Fr(1) if i == 0 else Fr(0)] for i in range(n)]
        for col in range(n):
            p = next(i for i in range(col, n) if M[i][col] != 0)
            M[col], M[p] = M[p], M[col]
            pv = M[col][col]; M[col] = [t / pv for t in M[col]]
            for i in range(n):
                if i != col and M[i][col] != 0:
                    f = M[i][col]; M[i] = [a - f * b for a, b in zip(M[i], M[col])]
        return NF([M[i][n] for i in range(n)])

    def __truediv__(self, o): return self * NF.lift(o).inv()
    def __rtruediv__(self, o): return NF.lift(o) * self.inv()

    def __pow__(self, e):
        r = NF([1])
        for _ in range(e): r = r * self
        return r

    def __float__(self):
        x = float(self.c) ** (1.0 / self.deg)
        return sum(float(a) * x ** i for i, a in enumerate(self.v))

    def __repr__(self):
        return "NF(" + ", ".join(str(a) for a in self.v) + ")"


def s_is_zero(t):
    if isinstance(t, (NF, qs.MP)): return t.is_zero()
    return t == 0


class Fun:
    """sum c_{j,e} k^j w^e.  Class attributes A and W2 (= omega^2) are scalars of the constant field."""
    A = None
    W2 = None
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {key: c for key, c in (d or {}).items() if not s_is_zero(c)}

    @staticmethod
    def const(t): return Fun({(0, 0): t})

    @staticmethod
    def lift(t): return t if isinstance(t, Fun) else Fun.const(t)

    def __len__(self): return 10 ** 6

    def __add__(self, o):
        o = Fun.lift(o)
        r = dict(self.d)
        for key, c in o.d.items():
            r[key] = (r[key] + c) if key in r else c
        return Fun(r)
    __radd__ = __add__

    def __neg__(self): return Fun({key: -c for key, c in self.d.items()})
    def __sub__(self, o): return self + (-Fun.lift(o))
    def __rsub__(self, o): return Fun.lift(o) + (-self)

    def __mul__(self, o):
        if not isinstance(o, Fun):
            return Fun({key: c * o for key, c in self.d.items()})
        r = {}
        def acc(key, c):
            r[key] = (r[key] + c) if key in r else c
        for (j1, e1), c1 in self.d.items():
            for (j2, e2), c2 in o.d.items():
                c = c1 * c2; j = j1 + j2
                if e1 + e2 < 2:
                    acc((j, e1 + e2), c)
                else:
                    cw = c * Fun.W2
                    acc((j, 0), cw * Fun.A * 2); acc((j + 2, 0), -cw); acc((j - 2, 0), -cw)
        return Fun(r)
    __rmul__ = __mul__

    def der(self):
        r = {}
        def acc(key, c):
            r[key] = (r[key] + c) if key in r else c
        for (j, e), c in self.d.items():
            if e == 0:
                if j != 0: acc((j - 1, 1), c * j)
            else:
                cw = c * Fun.W2
                acc((j - 1, 0), cw * Fun.A * (2 * j)); acc((j + 1, 0), cw * (-(j + 1))); acc((j - 3, 0), cw * (1 - j))
        return Fun(r)

    def inv(self):
        assert len(self.d) == 1, "only monomials c*k^j are inverted"
        ((j, e), c), = self.d.items()
        assert e == 0
        return Fun({(-j, 0): 1 / c})

    def is_zero(self, upto=None): return not self.d

    def __repr__(self):
        return "Fun{" + ", ".join("k^%d w^%d: %r" % (j, e, c) for (j, e), c in sorted(self.d.items())) + "}"


def install():
    """make qs.py compute in this ring"""
    qs.const_ser = lambda t, N: Fun.const(t)
    _old = qs.as_const
    qs.as_const = lambda t: t if isinstance(t, NF) else _old(t)
    _oldz = qs.is_zero
    qs.is_zero = lambda t: t.is_zero() if isinstance(t, NF) else _oldz(t)
