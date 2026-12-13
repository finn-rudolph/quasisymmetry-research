"""Minimal pure-Python stand-in for the python-flint API subset used by M23's engine (engine.py, engine_p.py,
engine_g0.py) and by M179's scripts.  Written because this session's sandbox hides the project interpreter
(.venv/bin/python -> ~/.local/share/uv); system Python 3.14 has no python-flint.

Sparse multivariate polynomials: dict packed-exponent -> coefficient.  Exponents of variable i are packed into a
16-bit field, variable 0 most significant, so integer order of keys is lex order (no field may exceed 65535).
Coefficients: exact rationals (fractions.Fraction) by default; set_modulus(p) switches to integers mod p.

Supported: fmpq, fmpq_mpoly_ctx.get(names, ordering).gens()/constant()/from_dict(), arithmetic (+ - * / by scalar,
** int), derivative(i), integral(i), degrees(), to_dict(), len(), bool, ==, is_zero(), divmod by a polynomial
(fast path for monomial - constant; general lex division otherwise), compose(*images), str().
"""
from fractions import Fraction
import heapq

BITS = 16
MASK = (1 << BITS) - 1
_MOD = None


def set_modulus(p):
    global _MOD
    _MOD = p


def modulus():
    return _MOD


def _sc(c):
    """normalize a scalar into the coefficient field."""
    if _MOD is None:
        return c if isinstance(c, Fraction) else Fraction(c)
    if isinstance(c, Fraction):
        return c.numerator * pow(c.denominator, -1, _MOD) % _MOD
    return int(c) % _MOD


def _inv(c):
    if _MOD is None:
        return 1 / Fraction(c)
    return pow(_sc(c), -1, _MOD)


class fmpq:
    """constructor only: returns a Fraction (or an int mod p)."""
    def __new__(cls, a, b=1):
        if _MOD is None:
            return Fraction(a, b)
        return _sc(a) * pow(b, -1, _MOD) % _MOD


class Ordering:
    lex = 'lex'
    deglex = 'deglex'
    degrevlex = 'degrevlex'


def _clean(d):
    if _MOD is None:
        return {k: v for k, v in d.items() if v}
    p = _MOD
    out = {}
    for k, v in d.items():
        v %= p
        if v:
            out[k] = v
    return out


class fmpq_mpoly_ctx:
    _cache = {}

    @classmethod
    def get(cls, names, ordering=None):
        key = tuple(names)
        if key not in cls._cache:
            cls._cache[key] = cls(key)
        return cls._cache[key]

    def __init__(self, names):
        self.names = list(names)
        self.n = n = len(names)
        self.shift = [BITS * (n - 1 - i) for i in range(n)]
        self.idx = {s: i for i, s in enumerate(names)}

    def nvars(self):
        return self.n

    def _p(self, d):
        o = object.__new__(fmpq_mpoly)
        o.ctx = self
        o.d = d
        return o

    def gens(self):
        return tuple(self._p({1 << s: _sc(1)}) for s in self.shift)

    def constant(self, c):
        c = _sc(c)
        return self._p({0: c} if c else {})

    def pack(self, exps):
        k = 0
        for e, s in zip(exps, self.shift):
            if e:
                assert 0 <= e <= MASK
                k |= int(e) << s
        return k

    def unpack(self, k):
        return tuple((k >> s) & MASK for s in self.shift)

    def from_dict(self, d):
        out = {}
        for m, c in d.items():
            k = m if isinstance(m, int) else self.pack(m)
            out[k] = out.get(k, 0) + _sc(c)
        return self._p(_clean(out))

    def from_str(self, s):
        return parse(s, self)


class fmpq_mpoly:
    __slots__ = ('ctx', 'd')

    def __init__(self, val=None, ctx=None):
        if isinstance(val, str):
            p = parse(val, ctx)
            self.ctx, self.d = p.ctx, p.d
        elif val is None:
            self.ctx, self.d = ctx, {}
        else:
            self.ctx, self.d = ctx, ({0: _sc(val)} if _sc(val) else {})

    # ---------------------------------------------------------------- arithmetic
    def _coerce(self, o):
        if isinstance(o, fmpq_mpoly):
            return o.d
        c = _sc(o)
        return {0: c} if c else {}

    def __add__(self, o):
        od = self._coerce(o)
        d = dict(self.d)
        for k, v in od.items():
            d[k] = d.get(k, 0) + v
        return self.ctx._p(_clean(d))

    __radd__ = __add__

    def __neg__(self):
        if _MOD is None:
            return self.ctx._p({k: -v for k, v in self.d.items()})
        return self.ctx._p({k: _MOD - v for k, v in self.d.items()})

    def __sub__(self, o):
        od = self._coerce(o)
        d = dict(self.d)
        for k, v in od.items():
            d[k] = d.get(k, 0) - v
        return self.ctx._p(_clean(d))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, fmpq_mpoly):
            c = _sc(o)
            if not c:
                return self.ctx._p({})
            return self.ctx._p(_clean({k: v * c for k, v in self.d.items()}))
        a, b = self.d, o.d
        if len(a) < len(b):
            a, b = b, a
        out = {}
        get = out.get
        for kb, cb in b.items():
            for ka, ca in a.items():
                k = ka + kb
                out[k] = get(k, 0) + ca * cb
        return self.ctx._p(_clean(out))

    __rmul__ = __mul__

    def __truediv__(self, o):
        assert not isinstance(o, fmpq_mpoly), 'division by polynomial: use divmod'
        return self * _inv(o)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        r = self.ctx.constant(1)
        b = self
        while n:
            if n & 1:
                r = r * b
            n >>= 1
            if n:
                b = b * b
        return r

    def __eq__(self, o):
        if isinstance(o, fmpq_mpoly):
            return self.d == o.d
        return self.d == self._coerce(o)

    def __ne__(self, o):
        return not self.__eq__(o)

    __hash__ = None

    def __bool__(self):
        return bool(self.d)

    def __len__(self):
        return len(self.d)

    def is_zero(self):
        return not self.d

    # ---------------------------------------------------------------- calculus
    def derivative(self, i):
        if isinstance(i, str):
            i = self.ctx.idx[i]
        s = self.ctx.shift[i]
        unit = 1 << s
        out = {}
        for k, c in self.d.items():
            e = (k >> s) & MASK
            if e:
                out[k - unit] = c * e
        return self.ctx._p(_clean(out))

    def integral(self, i):
        if isinstance(i, str):
            i = self.ctx.idx[i]
        s = self.ctx.shift[i]
        unit = 1 << s
        out = {}
        for k, c in self.d.items():
            e = (k >> s) & MASK
            out[k + unit] = c * _inv(e + 1)
        return self.ctx._p(_clean(out))

    def degrees(self):
        if not self.d:
            return tuple(-1 for _ in self.ctx.shift)  # flint: -1 for the zero polynomial
        orall = 0
        for k in self.d:
            orall |= k
        out = []
        for s in self.ctx.shift:
            if (orall >> s) & MASK:
                out.append(max((k >> s) & MASK for k in self.d))
            else:
                out.append(0)
        return tuple(out)

    def to_dict(self):
        up = self.ctx.unpack
        return {up(k): (c if _MOD is None else c) for k, c in self.d.items()}

    def coefficient_of(self, i, e):
        """coefficient of var_i^e as a polynomial (var_i removed)."""
        s = self.ctx.shift[i]
        out = {}
        for k, c in self.d.items():
            if (k >> s) & MASK == e:
                out[k - (e << s)] = c
        return self.ctx._p(out)

    # ---------------------------------------------------------------- division
    def __divmod__(self, g):
        gd = g.d
        if len(gd) == 2 and 0 in gd:
            # g = a x^m + c0: x^m == -c0/a
            m = max(gd)
            a, c0 = gd[m], gd[0]
            r = _sc(-c0) * _inv(a)
            if _MOD is not None:
                r %= _MOD
            sup = [(s, (m >> s) & MASK) for s in self.ctx.shift if (m >> s) & MASK]
            out = {}
            for k, c in self.d.items():
                e = min(((k >> s) & MASK) // f for s, f in sup)
                if e:
                    k2 = k - e * m
                    out[k2] = out.get(k2, 0) + c * (r ** e if _MOD is None else pow(r, e, _MOD))
                else:
                    out[k] = out.get(k, 0) + c
            return None, self.ctx._p(_clean(out))
        return _divide(self, g)

    # ---------------------------------------------------------------- substitution
    def compose(self, *imgs, ctx=None):
        assert len(imgs) == self.ctx.n
        tctx = ctx if ctx is not None else imgs[0].ctx
        pw = {}

        def power(i, e):
            key = (i, e)
            if key not in pw:
                pw[key] = imgs[i] if e == 1 else power(i, e - 1) * imgs[i]
            return pw[key]
        out = tctx._p({})
        acc = {}
        shifts = self.ctx.shift
        for k, c in self.d.items():
            term = None
            for i, s in enumerate(shifts):
                e = (k >> s) & MASK
                if e:
                    f = power(i, e)
                    term = f if term is None else term * f
            if term is None:
                acc[0] = acc.get(0, 0) + c
            else:
                for kk, cc in term.d.items():
                    acc[kk] = acc.get(kk, 0) + cc * c
        out.d = _clean(acc)
        return out

    def subs(self, vals):
        ctx = self.ctx
        gens = ctx.gens()
        imgs = [ctx.constant(vals[n]) if n in vals else g for n, g in zip(ctx.names, gens)]
        return self.compose(*imgs)

    def __str__(self):
        if not self.d:
            return '0'
        names = self.ctx.names
        terms = []
        for k in sorted(self.d, reverse=True):
            c = self.d[k]
            exps = self.ctx.unpack(k)
            mon = '*'.join(n if e == 1 else '%s^%d' % (n, e) for n, e in zip(names, exps) if e)
            cs = str(c)
            if mon:
                terms.append(mon if cs == '1' else ('-' + mon if cs == '-1' else cs + '*' + mon))
            else:
                terms.append(cs)
        return ' + '.join(terms).replace('+ -', '- ')

    __repr__ = __str__


def _divide(p, g):
    """division with remainder in lex order (packed-key order)."""
    gd = g.d
    lt = max(gd)
    lc_inv = _inv(gd[lt])
    rest = [(k - lt, c) for k, c in gd.items() if k != lt]   # k - lt may be 'negative' fieldwise; added later
    shifts = [(s, (lt >> s) & MASK) for s in p.ctx.shift if (lt >> s) & MASK]
    work = dict(p.d)
    heap = [-k for k in work]
    heapq.heapify(heap)
    quo, rem = {}, {}
    while heap:
        k = -heapq.heappop(heap)
        c = work.pop(k, None)
        if c is None:
            continue
        if _MOD is not None:
            c %= _MOD
        if not c:
            continue
        if all(((k >> s) & MASK) >= f for s, f in shifts):
            qk = k - lt
            qc = c * lc_inv
            quo[qk] = quo.get(qk, 0) + qc
            for dk, gc in rest:
                kk = qk + lt + dk
                if kk in work:
                    work[kk] = work[kk] - qc * gc
                else:
                    work[kk] = -qc * gc
                    heapq.heappush(heap, -kk)
        else:
            rem[k] = c
    return p.ctx._p(_clean(quo)), p.ctx._p(_clean(rem))


# -------------------------------------------------------------------- parser for flint-style strings
def parse(s, ctx):
    s = s.replace(' ', '')
    if s in ('', '0'):
        return ctx._p({})
    idx = ctx.idx
    shifts = ctx.shift
    out = {}
    i, n = 0, len(s)
    while i < n:
        sign = 1
        if s[i] in '+-':
            sign = -1 if s[i] == '-' else 1
            i += 1
        j = i
        while j < n and s[j] not in '+-':
            j += 1
        term = s[i:j]
        i = j
        coef = Fraction(sign)
        key = 0
        for f in term.split('*'):
            if f[0].isdigit():
                coef *= Fraction(f)
            else:
                if '^' in f:
                    nm, e = f.split('^')
                    e = int(e)
                else:
                    nm, e = f, 1
                key += e << shifts[idx[nm]]
        out[key] = out.get(key, 0) + _sc(coef)
    return ctx._p(_clean(out))
