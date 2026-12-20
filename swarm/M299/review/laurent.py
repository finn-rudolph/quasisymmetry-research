"""M299 referee. A small truncated-Laurent-series class over a flint polynomial coefficient ring with rules.

Ser(val, cf, prec): sum_j cf[j] l^(val+j) + O(l^prec)   (prec = absolute precision).
"""
from flint import fmpq_mpoly_ctx, fmpq


class Coef:
    def __init__(self, names, rules_fn):
        self.ctx = fmpq_mpoly_ctx.get(names, "degrevlex")
        self.g = dict(zip(names, self.ctx.gens()))
        self.zero, self.one = self.ctx.constant(0), self.ctx.constant(1)
        self.rules = rules_fn(self.g)

    def red(self, f):
        while True:
            prev = f
            for r in self.rules:
                f = f % r
            if f == prev:
                return f


class Ser:
    __slots__ = ("val", "cf", "prec", "C")

    def __init__(self, C, val, cf, prec):
        self.C = C
        cf = list(cf)[: max(0, prec - val)]
        self.val, self.cf, self.prec = val, cf, prec

    @staticmethod
    def const(C, x, prec):
        return Ser(C, 0, [x], prec)

    def coeff(self, j):
        if j >= self.prec:
            raise ValueError(f"coefficient l^{j} beyond precision {self.prec}")
        i = j - self.val
        return self.cf[i] if 0 <= i < len(self.cf) else self.C.zero

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser.const(self.C, self.C.ctx.constant(o) if isinstance(o, (int, fmpq)) else o, 10**9)
        v = min(self.val, o.val)
        p = min(self.prec, o.prec)
        return Ser(self.C, v, [self.C.red(self.coeff(j) + o.coeff(j)) if j < p else None for j in range(v, p)], p)

    __radd__ = __add__

    def __neg__(self):
        return Ser(self.C, self.val, [-x for x in self.cf], self.prec)

    def __sub__(self, o):
        return self + (-o)

    def scale(self, x):
        return Ser(self.C, self.val, [self.C.red(x * y) for y in self.cf], self.prec)

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return self.scale(self.C.ctx.constant(o) if isinstance(o, (int, fmpq)) else o)
        v = self.val + o.val
        p = min(self.prec + o.val, o.prec + self.val)
        out = []
        for j in range(v, p):
            acc = self.C.zero
            for a in range(len(self.cf)):
                b = j - v - a
                if 0 <= b < len(o.cf):
                    acc += self.cf[a] * o.cf[b]
            out.append(self.C.red(acc))
        return Ser(self.C, v, out, p)

    __rmul__ = __mul__

    def __pow__(self, e):
        out = Ser.const(self.C, self.C.one, 10**9)
        for _ in range(e):
            out = out * self
        return out

    def D(self):
        out = [self.C.red((self.val + j) * x) for j, x in enumerate(self.cf)]
        return Ser(self.C, self.val - 1, out, self.prec - 1)

    def shift(self, s):
        return Ser(self.C, self.val + s, self.cf, self.prec + s)

    def inv(self, lead_inv):
        """1/self; lead_inv = inverse of the leading coefficient (checked)."""
        a0 = self.cf[0]
        assert self.C.red(a0 * lead_inv - 1) == 0
        rel = self.prec - self.val
        b = [lead_inv]
        for j in range(1, rel):
            acc = self.C.zero
            for m in range(1, j + 1):
                if m < len(self.cf):
                    acc += self.cf[m] * b[j - m]
            b.append(self.C.red(-lead_inv * acc))
        return Ser(self.C, -self.val, b, -self.val + rel)
