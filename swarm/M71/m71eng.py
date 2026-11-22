"""M71 engine (second engine, K57): exact Cartesian computation for an odd harmonic potential near the x-axis.

Written for M71 (2026-11-22). Shares no code with swarm/M25 (linesys.py, realvars.py, tower.py, t13_stage6.py) or
swarm/M31 (qexp.py); the only common element is the model (the harmonic expansion of M25 Sec. 2.1), which is
re-derived here: chi = Re sum_{m odd} sum_j a_{m,j} |w|^(2j) c_m^(2j)(x) w^m, a_{m,j} = (-1)^j m!/(4^j j! (j+m)!),
w = y + i z.  Exact over Q (python-flint fmpq_mpoly).  Truncated polynomials in (x, y, z) are kept graded by total
degree (homogeneous components), so that a product never forms terms above the truncation degree.

Quantities (M25 Sec. 1): B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G, N = grad F x grad G, W = N.B,
T = N.grad H = det(grad F, grad G, grad H), D = N.grad W.
"""
from math import factorial, comb
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, Ordering, fmpq


def fq(v):
    v = Fr(v)
    return fmpq(v.numerator, v.denominator)


def a_coef(m, j):
    return Fr((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))


class Eng:
    """context: variables x, y, z followed by the parameters (jets)"""

    def __init__(self, params):
        self.names = ['x', 'y', 'z'] + list(params)
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.X, self.Y, self.Z = self.g['x'], self.g['y'], self.g['z']
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({tuple([0] * len(self.names)): 1})
        self.idx = {n: i for i, n in enumerate(self.names)}

    def v(self, n):
        return self.g[n]

    # ------------------------------------------------------------ graded truncated polynomials: dict deg -> poly
    def split(self, f, D):
        out = {}
        for m, c in f.to_dict().items():
            d = m[0] + m[1] + m[2]
            if d <= D:
                out.setdefault(d, {})[m] = c
        return {d: self.ctx.from_dict(v) for d, v in out.items()}

    def gadd(self, *fs):
        out = {}
        for f in fs:
            for d, p in f.items():
                out[d] = out[d] + p if d in out else p
        return {d: p for d, p in out.items() if not p.is_zero()}

    def gneg(self, f):
        return {d: -p for d, p in f.items()}

    def gsub(self, f, g):
        return self.gadd(f, self.gneg(g))

    def gscale(self, f, s):
        return {d: p * s for d, p in f.items()}

    def gmul(self, f, g, D):
        out = {}
        for d1, p1 in f.items():
            for d2, p2 in g.items():
                if d1 + d2 <= D:
                    t = p1 * p2
                    out[d1 + d2] = out[d1 + d2] + t if d1 + d2 in out else t
        return {d: p for d, p in out.items() if not p.is_zero()}

    def gder(self, f, i):
        out = {}
        for d, p in f.items():
            if d >= 1:
                q = p.derivative(i)
                if not q.is_zero():
                    out[d - 1] = q
        return out

    def ggrad(self, f):
        return [self.gder(f, i) for i in range(3)]

    def gdot(self, u, v, D):
        return self.gadd(*[self.gmul(a, b, D) for a, b in zip(u, v)])

    def gcross(self, u, v, D):
        return [self.gsub(self.gmul(u[1], v[2], D), self.gmul(u[2], v[1], D)),
                self.gsub(self.gmul(u[2], v[0], D), self.gmul(u[0], v[2], D)),
                self.gsub(self.gmul(u[0], v[1], D), self.gmul(u[1], v[0], D))]

    def glap(self, f):
        return self.gadd(self.gder(self.gder(f, 0), 0), self.gder(self.gder(f, 1), 1), self.gder(self.gder(f, 2), 2))

    def nterms(self, f):
        if isinstance(f, dict):
            return sum(len(p) for p in f.values())
        return len(f)

    # ------------------------------------------------------------ coefficient extraction
    def at(self, f, e):
        """coefficient of x^e0 y^e1 z^e2 of a graded poly, as a polynomial in the parameters"""
        d = sum(e)
        if d not in f:
            return self.zero
        return self.ctx.from_dict({(0, 0, 0) + m[3:]: c for m, c in f[d].to_dict().items() if m[:3] == tuple(e)})

    def line(self, f, n):
        """f(x, 0, 0) as a list of its x^i coefficients, i < n"""
        return [self.at(f, (i, 0, 0)) for i in range(n)]

    def comp10(self, f, i=0):
        """[x^i] of the w^1 coefficient f_{1,0} = (f_y - i f_z)/2 at y = z = 0: complex pair (re, im)"""
        al = self.at(f, (i, 1, 0))
        be = self.at(f, (i, 0, 1))
        return (al * fq(Fr(1, 2)), -be * fq(Fr(1, 2)))

    def comp30(self, f, i=0):
        """[x^i] of the w^3 coefficient f_{3,0} of a real cubic form in (y, z): f_{30} = (1/48)(d_y - i d_z)^3 f"""
        c = {e: self.at(f, (i,) + e) for e in ((3, 0), (2, 1), (1, 2), (0, 3))}
        # f = c30 y^3 + c21 y^2 z + c12 y z^2 + c03 z^3 ; (d_y - i d_z)^3 f / 48:
        # d_y^3 -> 6 c30 ; -3 i d_y^2 d_z -> -3 i * 2 c21 ; -3 d_y d_z^2 -> -3 * 2 c12 ; i d_z^3 -> i * 6 c03
        re = (6 * c[(3, 0)] - 6 * c[(1, 2)]) * fq(Fr(1, 48))
        im = (-6 * c[(2, 1)] + 6 * c[(0, 3)]) * fq(Fr(1, 48))
        return (re, im)

    # ------------------------------------------------------------ the potential
    def re_im_wpow(self, m):
        re, im = self.zero, self.zero
        for r in range(m + 1):
            term = comb(m, r) * self.Y ** (m - r) * self.Z ** r
            k = r % 4
            if k == 0:
                re += term
            elif k == 1:
                im += term
            elif k == 2:
                re -= term
            else:
                im -= term
        return re, im

    def chi(self, cs, D):
        """cs: m -> list of complex Taylor coefficients (re, im) of c_m(x) = sum_i C_i x^i (polynomials in the params);
        returns chi graded, truncated at total degree D (exactly harmonic when every c_m has degree <= D - m)"""
        rho2 = self.Y ** 2 + self.Z ** 2
        out = {}
        for m, coeffs in cs.items():
            wr, wi = self.re_im_wpow(m)
            deg = len(coeffs) - 1
            for j in range(0, deg // 2 + 1):
                a = fq(a_coef(m, j))
                for i in range(2 * j, deg + 1):
                    cr, ci = coeffs[i]
                    p = i - 2 * j
                    tot = p + 2 * j + m
                    if tot > D:
                        continue
                    f = factorial(i) // factorial(i - 2 * j)
                    term = (a * f) * self.X ** p * rho2 ** j * (cr * wr - ci * wi)
                    out[tot] = out[tot] + term if tot in out else term
        return {d: p for d, p in out.items() if not p.is_zero()}

    def fields(self, chi, D, verbose=None):
        """B, F, G, H, N, W, T, D (graded), for chi exact to total degree D: T, D exact to degree D - 4"""
        import time
        t0 = time.time()
        B = self.ggrad(chi)
        F = self.gdot(B, B, D - 1)
        gF = self.ggrad(F)
        G = self.gdot(B, gF, D - 2)
        gG = self.ggrad(G)
        H = self.gdot(B, gG, D - 3)
        gH = self.ggrad(H)
        N = self.gcross(gF, gG, D - 3)
        W = self.gdot(N, B, D - 3)
        gW = self.ggrad(W)
        if verbose:
            verbose('B F G H N W done %.1f s; sizes F %d G %d H %d N %s W %d' % (
                time.time() - t0, self.nterms(F), self.nterms(G), self.nterms(H), [self.nterms(n) for n in N],
                self.nterms(W)))
        T = self.gdot(N, gH, D - 4)
        Dd = self.gdot(N, gW, D - 4)
        if verbose:
            verbose('T %d D %d terms, %.1f s' % (self.nterms(T), self.nterms(Dd), time.time() - t0))
        return dict(B=B, F=F, G=G, H=H, N=N, W=W, T=T, D=Dd)


# ---------------------------------------------------------------- power series in x with polynomial coefficients
class Ser:
    """truncated power series sum_{i <= n} s_i x^i, coefficients polynomials of a flint context; complex series are
    pairs (re, im) of real series (lists)"""

    def __init__(self, eng, n):
        self.E, self.n = eng, n

    def zero(self):
        return [self.E.zero] * (self.n + 1)

    def const(self, c):
        s = self.zero()
        s[0] = c
        return s

    def add(self, *ss):
        return [sum(v, self.E.zero) for v in zip(*ss)]

    def sub(self, a, b):
        return [p - q for p, q in zip(a, b)]

    def scal(self, c, a):
        return [c * p for p in a]

    def mul(self, a, b):
        n = self.n
        return [sum((a[i] * b[k - i] for i in range(k + 1)), self.E.zero) for k in range(n + 1)]

    def der(self, a):
        return [a[i + 1] * (i + 1) for i in range(self.n)] + [self.E.zero]

    def integ(self, a):
        """antiderivative with zero constant term"""
        return [self.E.zero] + [a[i] * fq(Fr(1, i + 1)) for i in range(self.n)]

    def inv(self, a, inv0):
        """1/a given inv0 = 1/a[0] (a polynomial or constant)"""
        r = self.zero()
        r[0] = inv0
        for k in range(1, self.n + 1):
            r[k] = -inv0 * sum((a[i] * r[k - i] for i in range(1, k + 1)), self.E.zero)
        return r

    def from_jets(self, jets):
        """sum_j jets[j] x^j / j!  (jets beyond the list are 0)"""
        s = self.zero()
        for j, v in enumerate(jets):
            if j <= self.n:
                s[j] = v * fq(Fr(1, factorial(j)))
        return s

    def jets(self, a):
        return [a[j] * factorial(j) for j in range(self.n + 1)]

    # complex
    def cmul(self, a, b):
        return (self.sub(self.mul(a[0], b[0]), self.mul(a[1], b[1])), self.add(self.mul(a[0], b[1]), self.mul(a[1], b[0])))

    def cadd(self, a, b):
        return (self.add(a[0], b[0]), self.add(a[1], b[1]))

    def cconj(self, a):
        return (a[0], self.scal(-1, a[1]))

    def cexp(self, a):
        """exp of a complex series with zero constant term: exp(a) = sum a^k / k!"""
        assert a[0][0].is_zero() and a[1][0].is_zero()
        res = (self.const(self.E.one), self.zero())
        term = (self.const(self.E.one), self.zero())
        for k in range(1, self.n + 1):
            term = self.cmul(term, a)
            term = (self.scal(fq(Fr(1, k)), term[0]), self.scal(fq(Fr(1, k)), term[1]))
            res = self.cadd(res, term)
        return res
