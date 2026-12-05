"""Fork L (X86 late check): exact arithmetic over Q(r) and over Q(r)[symbols], truncated A-series.

QF: reduced rational function in one variable r (flint fmpq_poly numerator / monic denominator).
KP: polynomial in a few named symbols with QF coefficients; optional unit pairs (u, iu) with u * iu = 1 reduced.
Series: lists of length N + 1 of coefficients (A^0 .. A^N).
Written for this check; no lane code.
"""
from flint import fmpq_poly, fmpq
import sympy as sp


def P(coeffs):
    return fmpq_poly([fmpq(c) if not isinstance(c, fmpq) else c for c in coeffs])


class QF:
    __slots__ = ("n", "d")

    def __init__(self, n, d=None):
        if not isinstance(n, fmpq_poly):
            n = fmpq_poly([fmpq(n) if not isinstance(n, fmpq) else n])
        if d is None:
            self.n, self.d = n, fmpq_poly([1])
            return
        if not isinstance(d, fmpq_poly):
            d = fmpq_poly([d])
        assert d != 0
        if n == 0:
            self.n, self.d = fmpq_poly([]), fmpq_poly([1])
            return
        g = n.gcd(d)
        n, d = n // g, d // g
        lc = d.leading_coefficient()
        self.n, self.d = n / lc, d / lc

    def __bool__(self):
        return self.n != 0

    def __eq__(self, o):
        o = o if isinstance(o, QF) else QF(o)
        return self.n * o.d == o.n * self.d

    def __add__(self, o):
        if not isinstance(o, QF):
            o = QF(o)
        if not o:
            return self
        if not self:
            return o
        if self.d == o.d:
            return QF(self.n + o.n, self.d)
        return QF(self.n * o.d + o.n * self.d, self.d * o.d)

    __radd__ = __add__

    def __neg__(self):
        r = QF.__new__(QF)
        r.n, r.d = -self.n, self.d
        return r

    def __sub__(self, o):
        return self + (-(o if isinstance(o, QF) else QF(o)))

    def __rsub__(self, o):
        return QF(o) - self

    def __mul__(self, o):
        if not isinstance(o, QF):
            o = QF(o)
        if not self or not o:
            return QF(0)
        if self.d == 1 and o.d == 1:
            r = QF.__new__(QF)
            r.n, r.d = self.n * o.n, self.d
            return r
        return QF(self.n * o.n, self.d * o.d)

    __rmul__ = __mul__

    def inv(self):
        assert self.n != 0, "inverting zero"
        return QF(self.d, self.n)

    def __truediv__(self, o):
        return self * (o if isinstance(o, QF) else QF(o)).inv()

    def __repr__(self):
        return f"({self.n})/({self.d})"

    def sym(self, r=sp.Symbol("r")):
        def s(p):
            return sum(sp.Rational(int(c.p), int(c.q)) * r ** i for i, c in enumerate(p.coeffs()))
        return s(self.n) / s(self.d)

    @staticmethod
    def from_sym(e, r=sp.Symbol("r")):
        num, den = sp.fraction(sp.cancel(sp.together(e)))
        def p(x):
            pp = sp.Poly(x, r, domain="QQ")
            return fmpq_poly([fmpq(int(c.p), int(c.q)) for c in reversed(pp.all_coeffs())])
        return QF(p(num), p(den))


def r_poly_to_qf(p):
    return QF(p)


class KP:
    """sparse polynomial in symbols with QF coefficients"""
    __slots__ = ("t", "S")

    def __init__(self, S, t=None):
        self.S = S          # Symbols descriptor: (names tuple, unit pairs list of (i, j))
        self.t = t or {}

    @staticmethod
    def const(S, c):
        c = c if isinstance(c, QF) else QF(c)
        return KP(S, {(0,) * len(S[0]): c} if c else {})

    @staticmethod
    def gen(S, name):
        e = [0] * len(S[0])
        e[S[0].index(name)] = 1
        return KP(S, {tuple(e): QF(1)})

    def __bool__(self):
        return bool(self.t)

    def __add__(self, o):
        if not isinstance(o, KP):
            o = KP.const(self.S, o)
        out = dict(self.t)
        for e, c in o.t.items():
            v = out.get(e)
            v = c if v is None else v + c
            if v:
                out[e] = v
            else:
                out.pop(e, None)
        return KP(self.S, out)

    __radd__ = __add__

    def __neg__(self):
        return KP(self.S, {e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, KP) else KP.const(self.S, o)))

    def _red(self, e):
        e = list(e)
        for i, j in self.S[1]:
            k = min(e[i], e[j])
            e[i] -= k
            e[j] -= k
        return tuple(e)

    def __mul__(self, o):
        if not isinstance(o, KP):
            o = o if isinstance(o, QF) else QF(o)
            if not o:
                return KP(self.S)
            return KP(self.S, {e: c * o for e, c in self.t.items()})
        out = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = self._red(tuple(a + b for a, b in zip(e1, e2)))
                v = out.get(e)
                v = c1 * c2 if v is None else v + c1 * c2
                if v:
                    out[e] = v
                else:
                    out.pop(e, None)
        return KP(self.S, out)

    __rmul__ = __mul__

    def is_const(self):
        return all(not any(e) for e in self.t)

    def constval(self):
        assert self.is_const(), "not a constant"
        return self.t.get((0,) * len(self.S[0]), QF(0))

    def inv(self):
        return KP.const(self.S, self.constval().inv())

    def sym(self, r=sp.Symbol("r")):
        syms = [sp.Symbol(n) for n in self.S[0]]
        out = 0
        for e, c in self.t.items():
            m = c.sym(r)
            for s_, k in zip(syms, e):
                m *= s_ ** k
            out += m
        return out


class Series:
    def __init__(self, N, zero, one):
        self.N, self.zero, self.one = N, zero, one

    def const(self, x):
        return [x] + [self.zero] * self.N

    def add(self, a, b):
        return [x + y for x, y in zip(a, b)]

    def neg(self, a):
        return [-x for x in a]

    def scal(self, a, k):
        return [x * k for x in a]

    def mul(self, a, b):
        N = self.N
        out = []
        for j in range(N + 1):
            acc = self.zero
            for i in range(j + 1):
                if a[i] and b[j - i]:
                    acc = acc + a[i] * b[j - i]
            out.append(acc)
        return out

    def inv(self, a):
        i0 = a[0].inv()
        out = [i0]
        for j in range(1, self.N + 1):
            acc = self.zero
            for i in range(1, j + 1):
                if a[i] and out[j - i]:
                    acc = acc + a[i] * out[j - i]
            out.append(-(i0 * acc))
        return out

    def power(self, a, k, cache=None):
        out = self.const(self.one)
        for _ in range(k):
            out = self.mul(out, a)
        return out
