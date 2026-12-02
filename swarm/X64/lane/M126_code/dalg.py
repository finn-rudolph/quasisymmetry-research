"""
Minimal exact differential algebra, written for this project because no CAS is installed.

P : sparse multivariate polynomial with rational coefficients.
    A monomial is a sorted tuple of (variable_name, exponent).  The variable 'I' is the
    imaginary unit and is reduced with I^2 = -1 after every product.
    A derivation d/ds is defined by a user rule  var -> P  (see set_derivation).
S : truncated power series in (z, zb) (zb is a formal conjugate variable) with coefficients in P.

Everything is exact (fractions.Fraction).  Numerical evaluation: P.ev(env) with complex floats.
"""
from fractions import Fraction

_drule = None          # function var -> P, the derivation on generators


def set_derivation(rule):
    global _drule
    _drule = rule


def _mono_mul(m1, m2):
    if not m1:
        return m2, 1
    if not m2:
        return m1, 1
    d = dict(m1)
    for v, e in m2:
        d[v] = d.get(v, 0) + e
    sign = 1
    if 'I' in d:
        e = d['I']
        if e >= 2:
            if (e // 2) % 2:
                sign = -1
            e = e % 2
            if e:
                d['I'] = e
            else:
                del d['I']
    for a, b in INV_PAIRS:
        if a in d and b in d:
            ea, eb = d[a], d[b]
            mn = ea if ea < eb else eb
            if ea == mn:
                del d[a]
            else:
                d[a] = ea - mn
            if eb == mn:
                del d[b]
            else:
                d[b] = eb - mn
    return tuple(sorted(d.items())), sign


INV_PAIRS = []      # pairs (a, b) of generator names with a*b = 1 (localisation), e.g. ('K0', 'u0')


class P:
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = d if d is not None else {}

    # ---- constructors
    @staticmethod
    def const(c):
        c = Fraction(c)
        return P({(): c}) if c != 0 else P()

    @staticmethod
    def var(name, e=1):
        return P({((name, e),): Fraction(1)})

    # ---- arithmetic
    def copy(self):
        return P(dict(self.d))

    def __add__(self, o):
        o = _toP(o)
        d = dict(self.d)
        for m, c in o.d.items():
            v = d.get(m, 0) + c
            if v == 0:
                d.pop(m, None)
            else:
                d[m] = v
        return P(d)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.d.items()})

    def __sub__(self, o):
        return self + (-_toP(o))

    def __rsub__(self, o):
        return _toP(o) - self

    def __mul__(self, o):
        if isinstance(o, S):
            return o.__rmul__(self)
        o = _toP(o)
        if not self.d or not o.d:
            return P()
        d = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m, sg = _mono_mul(m1, m2)
                v = d.get(m, 0) + sg * c1 * c2
                if v == 0:
                    d.pop(m, None)
                else:
                    d[m] = v
        return P(d)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __truediv__(self, c):
        c = Fraction(c)
        return P({m: v / c for m, v in self.d.items()})

    def is_zero(self):
        return not self.d

    def __eq__(self, o):
        return (self - _toP(o)).is_zero()

    def __hash__(self):
        return hash(frozenset(self.d.items()))

    # ---- structure
    def vars(self):
        s = set()
        for m in self.d:
            for v, _ in m:
                s.add(v)
        return s

    def degree_in(self, name):
        return max((dict(m).get(name, 0) for m in self.d), default=0)

    def coeff(self, name, e):
        """coefficient of name^e (as a polynomial in the remaining variables)"""
        d = {}
        for m, c in self.d.items():
            md = dict(m)
            if md.get(name, 0) == e:
                md.pop(name, None)
                d[tuple(sorted(md.items()))] = c
        return P(d)

    def conj(self, cmap):
        """formal complex conjugation: I -> -I, variables swapped according to cmap (name->name)"""
        d = {}
        for m, c in self.d.items():
            sg = 1
            nm = {}
            for v, e in m:
                if v == 'I':
                    if e % 2:
                        sg = -sg
                    nm['I'] = e
                else:
                    w = cmap.get(v, v)
                    nm[w] = nm.get(w, 0) + e
            key = tuple(sorted(nm.items()))
            d[key] = d.get(key, 0) + sg * c
        return P({m: c for m, c in d.items() if c != 0})

    def D(self):
        """derivation d/ds"""
        r = P()
        for m, c in self.d.items():
            for k, (v, e) in enumerate(m):
                if v == 'I':
                    continue
                dv = _drule(v)
                if dv.is_zero():
                    continue
                rest = list(m)
                if e == 1:
                    del rest[k]
                else:
                    rest[k] = (v, e - 1)
                r = r + P({tuple(rest): c * e}) * dv
        return r

    def subs(self, mp):
        """substitute polynomials for variables: mp: name -> P"""
        r = P()
        for m, c in self.d.items():
            t = P.const(c)
            for v, e in m:
                if v in mp:
                    t = t * (mp[v] ** e)
                else:
                    t = t * P.var(v, e)
            r = r + t
        return r

    def ev(self, env):
        """numerical evaluation; env: name -> complex. 'I' is 1j."""
        tot = 0j
        for m, c in self.d.items():
            t = complex(c.numerator) / c.denominator
            for v, e in m:
                t *= (1j if v == 'I' else env[v]) ** e
            tot += t
        return tot

    def nterms(self):
        return len(self.d)

    def __repr__(self):
        if not self.d:
            return '0'
        out = []
        for m, c in sorted(self.d.items()):
            mon = '*'.join(v if e == 1 else f'{v}^{e}' for v, e in m)
            if not mon:
                out.append(f'{c}')
            elif c == 1:
                out.append(mon)
            elif c == -1:
                out.append('-' + mon)
            else:
                out.append(f'{c}*{mon}')
        return ' + '.join(out).replace('+ -', '- ')


def _toP(x):
    if isinstance(x, P):
        return x
    return P.const(x)


I = P.var('I')

# ----------------------------------------------------------------------------------------
# truncated series in z, zb
# ----------------------------------------------------------------------------------------
NMAX = 3        # truncation degree (total degree in z, zb); set by the user


def set_order(n):
    global NMAX
    NMAX = n


class S:
    __slots__ = ('c',)

    def __init__(self, c=None):
        self.c = c if c is not None else {}

    @staticmethod
    def mono(i, j, p=1):
        p = _toP(p)
        return S({(i, j): p}) if (i + j <= NMAX and not p.is_zero()) else S()

    def __add__(self, o):
        o = _toS(o)
        c = dict(self.c)
        for k, v in o.c.items():
            w = c.get(k)
            w = v if w is None else w + v
            if w.is_zero():
                c.pop(k, None)
            else:
                c[k] = w
        return S(c)

    __radd__ = __add__

    def __neg__(self):
        return S({k: -v for k, v in self.c.items()})

    def __sub__(self, o):
        return self + (-_toS(o))

    def __rsub__(self, o):
        return _toS(o) - self

    def __mul__(self, o):
        o = _toS(o)
        c = {}
        for (i1, j1), v1 in self.c.items():
            for (i2, j2), v2 in o.c.items():
                if i1 + j1 + i2 + j2 > NMAX:
                    continue
                k = (i1 + i2, j1 + j2)
                t = v1 * v2
                w = c.get(k)
                w = t if w is None else w + t
                if w.is_zero():
                    c.pop(k, None)
                else:
                    c[k] = w
        return S(c)

    def __rmul__(self, o):
        return _toS(o) * self

    def dz(self):
        return S({(i - 1, j): v * i for (i, j), v in self.c.items() if i > 0})

    def dzb(self):
        return S({(i, j - 1): v * j for (i, j), v in self.c.items() if j > 0})

    def ds(self):
        c = {}
        for k, v in self.c.items():
            w = v.D()
            if not w.is_zero():
                c[k] = w
        return S(c)

    def part(self, n):
        return S({k: v for k, v in self.c.items() if k[0] + k[1] == n})

    def upto(self, n):
        return S({k: v for k, v in self.c.items() if k[0] + k[1] <= n})

    def get(self, i, j):
        return self.c.get((i, j), P())

    def ev(self, env, z):
        tot = 0j
        zb = z.conjugate()
        for (i, j), v in self.c.items():
            tot += v.ev(env) * z ** i * zb ** j
        return tot


def _toS(x):
    if isinstance(x, S):
        return x
    return S.mono(0, 0, x)
