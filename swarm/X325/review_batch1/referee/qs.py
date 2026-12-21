"""Literal re-implementation of the blind-packet definitions (QS.Pressure.*), for the referee's own
sanity checks.  Functions of l are truncated Taylor series at a base point (exact arithmetic);
Poly = polynomials in (u, v) with such coefficients.  Products of Poly are truncated at total
degree DEG, which is harmless for the parts of degree <= 4 that the rows P4/P5 read.
"""
from fractions import Fraction as Fr

DEG = 5


# ---------------------------------------------------------------- scalars: sparse polynomials over Q
class MP:
    """Sparse multivariate polynomial over Q in named symbols: dict {((name,exp),...) sorted: Fr}."""
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = d if d is not None else {}

    @staticmethod
    def const(x):
        x = Fr(x)
        return MP({(): x} if x != 0 else {})

    @staticmethod
    def sym(name):
        return MP({((name, 1),): Fr(1)})

    @staticmethod
    def lift(x):
        return x if isinstance(x, MP) else MP.const(x)

    def __add__(self, o):
        o = MP.lift(o)
        r = dict(self.d)
        for k, v in o.d.items():
            w = r.get(k, 0) + v
            if w == 0:
                r.pop(k, None)
            else:
                r[k] = w
        return MP(r)

    __radd__ = __add__

    def __neg__(self):
        return MP({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-MP.lift(o))

    def __rsub__(self, o):
        return MP.lift(o) + (-self)

    def __mul__(self, o):
        if not isinstance(o, MP):
            o = Fr(o)
            if o == 0:
                return MP()
            return MP({k: v * o for k, v in self.d.items()})
        r = {}
        for k1, v1 in self.d.items():
            d1 = dict(k1)
            for k2, v2 in o.d.items():
                if k2 == ():
                    k = k1
                elif k1 == ():
                    k = k2
                else:
                    dd = dict(d1)
                    for nm, e in k2:
                        dd[nm] = dd.get(nm, 0) + e
                    k = tuple(sorted(dd.items()))
                w = r.get(k, 0) + v1 * v2
                if w == 0:
                    r.pop(k, None)
                else:
                    r[k] = w
        return MP(r)

    __rmul__ = __mul__

    def __truediv__(self, o):
        return self * (Fr(1) / Fr(o))

    def is_zero(self):
        return not self.d

    def as_const(self):
        if not self.d:
            return Fr(0)
        if set(self.d) == {()}:
            return self.d[()]
        raise ValueError("not a constant: %r" % self)

    def __repr__(self):
        if not self.d:
            return "0"
        out = []
        for k in sorted(self.d):
            mon = "*".join(nm if e == 1 else "%s^%d" % (nm, e) for nm, e in k)
            c = self.d[k]
            out.append(("%s*%s" % (c, mon)) if mon else str(c))
        return " + ".join(out)


def is_zero(x):
    return x.is_zero() if isinstance(x, MP) else x == 0


def as_const(x):
    return x.as_const() if isinstance(x, MP) else Fr(x)


# ---------------------------------------------------------------- Taylor series in t = l - l*
class Ser:
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = list(c)

    def __len__(self):
        return len(self.c)

    def __add__(self, o):
        if not isinstance(o, Ser):
            return Ser([self.c[0] + o] + self.c[1:])
        n = min(len(self.c), len(o.c))
        return Ser([self.c[i] + o.c[i] for i in range(n)])

    __radd__ = __add__

    def __neg__(self):
        return Ser([-x for x in self.c])

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser([x * o for x in self.c])
        n = min(len(self.c), len(o.c))
        a, b = self.c, o.c
        out = []
        for m in range(n):
            s = 0
            for i in range(m + 1):
                x, y = a[i], b[m - i]
                if is_zero(x) or is_zero(y):
                    continue
                s = s + x * y
            out.append(s)
        return Ser(out)

    __rmul__ = __mul__

    def der(self):
        return Ser([(i + 1) * self.c[i + 1] for i in range(len(self.c) - 1)])

    def inv(self):
        a0 = as_const(self.c[0])
        assert a0 != 0
        n = len(self.c)
        out = [Fr(1) / a0]
        for m in range(1, n):
            s = 0
            for i in range(1, m + 1):
                s = s + self.c[i] * out[m - i]
            out.append(-s * (Fr(1) / a0))
        return Ser(out)

    def sqrt(self, r0):
        """square root with constant term r0 (r0^2 must equal c[0])."""
        r0 = Fr(r0)
        assert r0 * r0 == as_const(self.c[0])
        n = len(self.c)
        out = [r0]
        for m in range(1, n):
            s = self.c[m]
            for i in range(1, m):
                s = s - out[i] * out[m - i]
            out.append(s * (Fr(1) / (2 * r0)))
        return Ser(out)

    def is_zero(self, upto=None):
        cs = self.c if upto is None else self.c[:upto]
        return all(is_zero(x) for x in cs)

    def __repr__(self):
        return "Ser(%s)" % (self.c,)


def const_ser(x, N):
    return Ser([x] + [Fr(0)] * (N - 1))


# ---------------------------------------------------------------- Poly = MvPolynomial (Fin 2) (R -> R)
def p_clean(p):
    return {e: s for e, s in p.items() if not s.is_zero()}


def p_add(a, b):
    r = dict(a)
    for e, s in b.items():
        r[e] = (r[e] + s) if e in r else s
    return p_clean(r)


def p_neg(a):
    return {e: -s for e, s in a.items()}


def p_sub(a, b):
    return p_add(a, p_neg(b))


def p_mul(a, b):
    r = {}
    for (i1, j1), s1 in a.items():
        for (i2, j2), s2 in b.items():
            if i1 + j1 + i2 + j2 > DEG:
                continue
            e = (i1 + i2, j1 + j2)
            t = s1 * s2
            r[e] = (r[e] + t) if e in r else t
    return p_clean(r)


def p_sum(ps):
    r = {}
    for p in ps:
        r = p_add(r, p)
    return r


def p_pow(a, n, N):
    r = scalar(1, N)
    for _ in range(n):
        r = p_mul(r, a)
    return r


def axial(f):
    return p_clean({(0, 0): f})


def scalar(r, N):
    return axial(const_ser(r, N))


def U_(N):
    return {(1, 0): const_ser(Fr(1), N)}


def V_(N):
    return {(0, 1): const_ser(Fr(1), N)}


def q_(N):
    return p_add(p_mul(U_(N), U_(N)), p_mul(V_(N), V_(N)))


def coeff(f, i, j):
    return f.get((i, j))  # None = the zero function


def degreePart(f, m):
    return {e: s for e, s in f.items() if e[0] + e[1] == m}


def through(f, m):
    return {e: s for e, s in f.items() if e[0] + e[1] <= m}


def du(f):
    return {(i - 1, j): s * Fr(i) for (i, j), s in f.items() if i > 0}


def dv(f):
    return {(i, j - 1): s * Fr(j) for (i, j), s in f.items() if j > 0}


def R(f, N):
    return p_sub(p_mul(U_(N), dv(f)), p_mul(V_(N), du(f)))


def D(f):
    return p_clean({e: s.der() for e, s in f.items()})


def integralV(f):
    return {(i, j + 1): s * (Fr(1) / (j + 1)) for (i, j), s in f.items()}


# ---------------------------------------------------------------- data
class Profiles:
    def __init__(self, b, n, I2, I4, I6, j2, j4, pp, pp2, pp4):
        self.b, self.n, self.I2, self.I4, self.I6 = b, n, I2, I4, I6
        self.j2, self.j4, self.pp, self.pp2, self.pp4 = j2, j4, pp, pp2, pp4


class Data:
    def __init__(self, prof, k, tau, sigma, ma, mb, N):
        self.r, self.k, self.tau, self.sigma, self.ma, self.mb, self.N = prof, k, tau, sigma, ma, mb, N

    def without(self, j):
        ma = {key: v for key, v in self.ma.items() if key[0] != j}
        mb = {key: v for key, v in self.mb.items() if key[0] != j}
        return Data(self.r, self.k, self.tau, self.sigma, ma, mb, self.N)


# ---------------------------------------------------------------- PressureSources
def strength(r, N):
    p = p_add(scalar(1, N), U_(N))
    for m in range(2, 6):
        for j in range(m + 1):
            t = p_mul(p_mul(scalar(r.b(m - j, j), N), p_pow(U_(N), m - j, N)), p_pow(V_(N), j, N))
            p = p_add(p, t)
    return p


def invStrengthSq(r, N):
    w = p_sub(strength(r, N), scalar(1, N))
    tot = {}
    for a in range(6):
        tot = p_add(tot, p_mul(scalar(Fr((-1) ** a * (a + 1)), N), p_pow(w, a, N)))
    return through(tot, 5)


def angular(r, N):
    q = q_(N)
    return p_sum([scalar(r.I2, N), p_mul(scalar(r.I4, N), q), p_mul(scalar(r.I6, N), p_mul(q, q))])


def speed(r, N):
    q = q_(N)
    return p_sum([scalar(r.n, N), p_mul(scalar(r.j2, N), q), p_mul(scalar(r.j4, N), p_mul(q, q))])


def pressureSlope(r, N):
    q = q_(N)
    return p_sum([scalar(r.pp, N), p_mul(scalar(r.pp2, N), q), p_mul(scalar(r.pp4, N), p_mul(q, q))])


def zser(N):
    return const_ser(Fr(0), N)


def cf(s, i, j, N):
    c = coeff(s, i, j)
    return c if c is not None else zser(N)


def mean2(s, N):
    return p_mul(scalar(Fr(1, 2), N), axial(cf(s, 2, 0, N) + cf(s, 0, 2, N)))


def mean4(s, N):
    return p_mul(scalar(Fr(1, 8), N), p_sum([
        p_mul(scalar(3, N), axial(cf(s, 4, 0, N))), axial(cf(s, 2, 2, N)),
        p_mul(scalar(3, N), axial(cf(s, 0, 4, N)))]))


def combined(r, N):
    q = q_(N)
    inv = invStrengthSq(r, N)
    h2 = p_sub(scalar(1, N), p_mul(scalar(r.pp / 2, N), q))
    mu2 = mean2(p_mul(inv, h2), N)
    h4 = p_add(h2, p_mul(p_mul(scalar(Fr(1, 4), N),
                               p_sub(scalar(2 * r.j2 * r.I2 - r.pp2, N), p_mul(scalar(r.pp, N), mu2))),
                         p_pow(q, 2, N)))
    mu4 = mean4(p_mul(inv, h4), N)
    return p_add(h4, p_mul(p_mul(scalar(Fr(1, 6), N),
                                 p_sub(p_sub(scalar(2 * r.j2 * r.I4 + 4 * r.j4 * r.I2 - r.pp4, N),
                                             p_mul(scalar(r.pp, N), mu4)), p_mul(scalar(r.pp2, N), mu2))),
                           p_pow(q, 3, N)))


def longitudinal(r, N):
    global DEG
    old = DEG
    DEG = max(DEG, 6)
    try:
        res = through(p_sub(combined(r, N), p_mul(p_mul(speed(r, N), q_(N)), angular(r, N))), 6)
    finally:
        DEG = old
    return res


def density(r, N):
    return through(p_mul(invStrengthSq(r, N), combined(r, N)), 5)


def angularInverse(f, N):
    f1, f2, f3, f4 = (degreePart(f, i) for i in (1, 2, 3, 4))
    R3 = lambda g: R(R(R(g, N), N), N)
    out = p_neg(R(f1, N))
    out = p_sub(out, p_mul(scalar(Fr(1, 4), N), R(f2, N)))
    out = p_sub(out, p_mul(scalar(Fr(1, 9), N), p_add(p_mul(scalar(10, N), R(f3, N)), R3(f3))))
    out = p_sub(out, p_mul(scalar(Fr(1, 64), N), p_add(p_mul(scalar(20, N), R(f4, N)), R3(f4))))
    return out


def particular(r, N):
    q = q_(N)
    s = density(r, N)
    f = p_mul(pressureSlope(r, N),
              p_sub(p_sub(p_sub(s, scalar(1, N)), p_mul(mean2(s, N), q)), p_mul(mean4(s, N), p_mul(q, q))))
    ninv = Fr(1) / as_const(r.n)
    return through(p_mul(p_sub(scalar(ninv, N), p_mul(scalar(r.j2 * ninv * ninv, N), q)),
                         angularInverse(f, N)), 4)


def harmonic(m, N):
    if m == 0:
        return (scalar(1, N), {})
    z = harmonic(m - 1, N)
    return (p_sub(p_mul(U_(N), z[0]), p_mul(V_(N), z[1])), p_add(p_mul(V_(N), z[0]), p_mul(U_(N), z[1])))


def transported(d, j):
    N = d.N
    tot = {}
    for m in range(1, j + 1):
        if j % 2 == m % 2:
            h = harmonic(m, N)
            a = d.ma.get((j, m), zser(N))
            b = d.mb.get((j, m), zser(N))
            term = p_mul(p_pow(q_(N), (j - m) // 2, N), p_add(p_mul(axial(a), h[0]), p_mul(axial(b), h[1])))
            tot = p_add(tot, term)
    return tot


def radial(d):
    tot = particular(d.r, d.N)
    for j in range(1, 5):
        tot = p_add(tot, transported(d, j))
    return tot


# ---------------------------------------------------------------- PressureShape
def dot(a, b):
    return p_sum([p_mul(a[0], b[0]), p_mul(a[1], b[1]), p_mul(a[2], b[2])])


def det(a, b, c):
    aN, aL, aT = a
    bN, bL, bT = b
    cN, cL, cT = c
    return p_sum([p_mul(p_sub(p_mul(aL, bT), p_mul(aT, bL)), cN),
                  p_mul(p_sub(p_mul(aT, bN), p_mul(aN, bT)), cL),
                  p_mul(p_sub(p_mul(aN, bL), p_mul(aL, bN)), cT)])


def Xu(X):
    return (du(X[0]), du(X[1]), du(X[2]))


def Xv(X):
    return (dv(X[0]), dv(X[1]), dv(X[2]))


def Xl(d, X):
    k, tau = axial(d.k), axial(d.tau)
    Nn, L, T = X
    return (p_sub(p_add(D(Nn), p_mul(k, T)), p_mul(tau, L)),
            p_add(D(L), p_mul(tau, Nn)),
            p_sub(p_add(scalar(1, d.N), D(T)), p_mul(k, Nn)))


class Ctx:
    """caches of the l-independent source polynomials for a data set"""

    def __init__(self, d):
        self.d = d
        N = d.N
        self.speed = speed(d.r, N)
        self.density = density(d.r, N)
        self.angular = angular(d.r, N)
        self.longitudinal = longitudinal(d.r, N)
        self.radial = radial(d)


def W(cx, X):
    d = cx.d
    F = Xl(d, X)
    s = cx.speed
    return tuple(p_add(F[i], p_mul(s, R(X[i], d.N))) for i in range(3))


def Pu(cx, X):
    N = cx.d.N
    return p_sub(dot(W(cx, X), Xu(X)),
                 p_mul(cx.density, p_sub(p_mul(U_(N), cx.radial), p_mul(V_(N), cx.angular))))


def Pv(cx, X):
    N = cx.d.N
    return p_sub(dot(W(cx, X), Xv(X)),
                 p_mul(cx.density, p_add(p_mul(V_(N), cx.radial), p_mul(U_(N), cx.angular))))


def euler(cx, X):
    N = cx.d.N
    return p_add(p_mul(U_(N), Pu(cx, X)), p_mul(V_(N), Pv(cx, X)))


def longResidual(cx, X):
    return p_sub(dot(W(cx, X), Xl(cx.d, X)), p_mul(cx.density, cx.longitudinal))


def jacResidual(cx, X):
    return p_sub(det(Xu(X), Xv(X), Xl(cx.d, X)), cx.density)


def terminal(cx, X, m):
    N = cx.d.N
    return p_mul(scalar(Fr(1, m + 1), N), degreePart(p_sub(du(Pv(cx, X)), dv(Pu(cx, X))), m - 1))


def column(cx, X, m, i):
    N = cx.d.N
    ii = m - 1 - i if m - 1 - i >= 0 else 0  # truncated natural subtraction
    return cf(terminal(cx, X, m), ii, i, N)


def leading(d):
    N = d.N
    kinv = d.k.inv()
    return (p_mul(axial(kinv), U_(N)),
            p_mul(axial(d.k), p_add(p_mul(axial(d.sigma), U_(N)), V_(N))),
            {})


def beforeFree(cx, m, X):
    d = cx.d
    N = d.N
    t = p_mul(scalar(Fr(1, m), N), degreePart(euler(cx, X), m))
    Y = (X[0], X[1], p_sub(X[2], t))
    a = p_mul(axial((2 * d.k).inv()), degreePart(longResidual(cx, Y), m))
    Z = (p_add(Y[0], a), Y[1], Y[2])
    b = p_mul(axial(d.k), integralV(degreePart(jacResidual(cx, Z), m - 1)))
    return (Z[0], p_sub(Z[1], b), Z[2])


def free(cx, m, X):
    d = cx.d
    col = column(cx, X, m, 1)
    den = (d.k * (Fr(m) * (m - 1) * as_const(d.r.n))).inv()
    return col * Fr(m + 1) * den


def advance(cx, m, X):
    N = cx.d.N
    Y = beforeFree(cx, m, X)
    f = free(cx, m, Y)
    return (Y[0], p_add(Y[1], p_mul(axial(f), p_pow(U_(N), m, N))), Y[2])


def shape(cx, m, cache=None):
    if cache is None:
        cache = cx.__dict__.setdefault("_shape", {})
    if m in cache:
        return cache[m]
    if m == 0:
        res = ({}, {}, {})
    elif m == 1:
        res = leading(cx.d)
    else:
        res = advance(cx, m, shape(cx, m - 1, cache))
    cache[m] = res
    return res


# ---------------------------------------------------------------- PressureRows
def C(cx, m, i):
    return column(cx, shape(cx, m), m, i)


def Q(cx, m):
    return C(cx, m, 0) * (Fr(m - 1) * as_const(cx.d.r.n))


def riccati(d):
    """LHS - RHS of RiccatiOn as a series."""
    r = d.r
    kSq = d.k * d.k
    return (2 * d.tau + kSq * d.sigma.der() + (kSq.inv() + kSq * (1 + d.sigma * d.sigma)) * r.n) - 2 * r.I2
