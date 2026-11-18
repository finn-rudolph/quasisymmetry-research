"""M35: pointwise engine at an axis-type point (the crossing), for the finite statement (AX_p).

The engine of pline.py runs over a base of truncated power series in X = x - x0 whose coefficients are polynomials
(over F_p or Q) in the unknown Taylor coefficients of the ADAPTED line data at the crossing (theorem.md Sec. 4, 5):
    a(X)   = a1 X + a_2 X^2 + ...                     a1 = g0/2 - 2 hh + 2 s0,   hh = h0 + (p0 + l0)/2
    s^(X)  = s0 + s_1 X + ...
    m_v(X) = 1 + p X + (nr_2 + i ni_2) X^2 + ...,     p = -1 + i (-a1 - h0)        (K(x0) = k(x0) = 1)
    profiles: P~^(n)(psi_c) = p_n, l^(n)(psi_c) = l_n  (p0, l0 parameters, p_n, l_n unknowns for n >= 1).
Parameters (numbers): h0, g0, s0, p0, l0.  The Killing jets are nr_n = ni_n = 0 (n >= 2), s0 = 0, s_n = 0, with a_n, p_n,
l_n free.  At a = 0 all pivots (K, 1 + a^2) are units of the series ring: the engine is polynomial.
Stage L (order of the jets): conditions of level n (E4: n = 4, E6, E8, ...) to X-order L - 1 - n."""
import sys, os, time
from fractions import Fraction
from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx, fmpq, Ordering
from pline import CP, Ser, LineSystem

HERE = os.path.dirname(os.path.abspath(__file__))


class XS:
    """truncated power series: c[0..prec-1] (trailing zeros dropped), valid modulo X^prec"""
    __slots__ = ('SB', 'c', 'prec')

    def __init__(self, SB, c, prec):
        c = list(c[:max(prec, 0)])
        while c and c[-1].is_zero():
            c.pop()
        self.SB, self.c, self.prec = SB, c, prec

    def is_zero(self):
        return not self.c

    def __add__(self, o):
        n = max(len(self.c), len(o.c))
        z = self.SB.z
        return XS(self.SB, [(self.c[i] if i < len(self.c) else z) + (o.c[i] if i < len(o.c) else z) for i in range(n)], min(self.prec, o.prec))

    def __sub__(self, o):
        n = max(len(self.c), len(o.c))
        z = self.SB.z
        return XS(self.SB, [(self.c[i] if i < len(self.c) else z) - (o.c[i] if i < len(o.c) else z) for i in range(n)], min(self.prec, o.prec))

    def __neg__(self):
        return XS(self.SB, [-x for x in self.c], self.prec)

    def __mul__(self, o):
        if isinstance(o, XS):
            pr = min(self.prec, o.prec)
            if not self.c or not o.c or pr <= 0:
                return XS(self.SB, [], pr)
            n = min(pr, len(self.c) + len(o.c) - 1)
            out = [None] * n
            for i, x in enumerate(self.c):
                if i >= n:
                    break
                if x.is_zero():
                    continue
                for k, y in enumerate(o.c):
                    if i + k >= n:
                        break
                    if y.is_zero():
                        continue
                    t = x * y
                    out[i + k] = t if out[i + k] is None else out[i + k] + t
            z = self.SB.z
            return XS(self.SB, [z if t is None else t for t in out], pr)
        if isinstance(o, Fraction):
            o = self.SB.scal(o)
        return XS(self.SB, [x * o for x in self.c], self.prec)

    __rmul__ = __mul__

    def der(self):
        return XS(self.SB, [self.c[i] * i for i in range(1, len(self.c))], self.prec - 1)

    def integ(self):
        return XS(self.SB, [self.SB.z] + [self.c[i] * self.SB.scal(Fraction(1, i + 1)) for i in range(len(self.c))], self.prec + 1)

    def coef(self, i):
        return self.c[i] if i < len(self.c) else self.SB.z

    def degrees(self):
        return ()


class SerBase:
    no_temp = True

    def __init__(self, names, p=None, prec=10):
        self.p = p
        self.names = list(names)
        if p:
            self.ctx = nmod_mpoly_ctx.get(self.names, p, Ordering.degrevlex)
        else:
            self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        self.gen = dict(zip(self.names, self.ctx.gens()))
        self.z = self.ctx.from_dict({})
        self.o = self.ctx.from_dict({tuple([0] * len(self.names)): 1})
        self.prec = prec
        self.zero = XS(self, [], 10 ** 6)
        self.one = XS(self, [self.o], 10 ** 6)

    def scal(self, x):
        x = Fraction(x)
        if self.p:
            return (x.numerator * pow(x.denominator, -1, self.p)) % self.p
        return fmpq(x.numerator, x.denominator)

    def num(self, x):
        return self.o * self.scal(x)

    def ser(self, coeffs, prec=None):
        return XS(self, coeffs, self.prec if prec is None else prec)

    def red(self, f):
        return f

    def D(self, f):
        return f.der()

    def iszero(self, f):
        return f.is_zero()

    def nterms(self, f):
        return sum(len(x) for x in f.c)

    def inv(self, f):
        """1/f for a series whose constant term is a non-zero NUMBER"""
        c0 = f.coef(0)
        assert c0.total_degree() <= 0 and not c0.is_zero(), 'pivot is not a unit of the series ring'
        c0 = c0.coeffs()[0]
        i0 = pow(int(c0), -1, self.p) if self.p else 1 / c0
        n = f.prec
        b = [self.o * i0]
        for m in range(1, n):
            s = self.z
            for k in range(1, m + 1):
                if k < len(f.c) and not f.c[k].is_zero():
                    s = s + f.c[k] * b[m - k]
            b.append(-s * i0)
        return XS(self, b, n)

    def exp(self, f):
        """exp(f), f(0) = 0:  E' = f' E"""
        assert f.coef(0).is_zero()
        df = f.der()
        n = f.prec
        e = [self.o]
        for m in range(1, n):
            s = self.z
            for k in range(m):
                if k < len(df.c) and not df.c[k].is_zero():
                    s = s + df.c[k] * e[m - 1 - k]
            e.append(s * self.scal(Fraction(1, m)))
        return XS(self, e, n)

    def ratio(self, f, g):
        """the number c with f = c g (asserted)"""
        a, b = f.coef(0), g.coef(0)
        assert a.total_degree() <= 0 and b.total_degree() <= 0 and not b.is_zero()
        a = a.coeffs()[0] if not a.is_zero() else 0
        b = b.coeffs()[0]
        c = Fraction(int(a) * pow(int(b), -1, self.p) % self.p) if self.p else Fraction(int(a.p), int(a.q)) / Fraction(int(b.p), int(b.q))
        assert (f - g * c).is_zero(), 'not proportional'
        return c

    def var(self, n):
        return self._vars[n]


def crossing(L, par, p=65521, nmax=None, s0zero=False, n2zero=False, vac=False, extra_zero=(), verbose=True, extra_names=()):
    """engine at the crossing for stage L.  par: dict h0, g0, s0, p0, l0 (Fractions).  Returns (SB, LineSystem, info)."""
    T = L                                   # series precision of the line data
    sym = [k for k in ('h0', 'g0', 's0', 'p0', 'l0') if par.get(k) == 'sym']
    names = list(sym) + ['a%d' % n for n in range(2, T + 1)] + ['s%d' % n for n in range(1, T)]
    names += ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)]
    NPR = T // 2 + 5
    if not vac:
        names += ['p%d' % n for n in range(1, NPR + 1)] + ['l%d' % n for n in range(1, NPR + 1)]
    names += list(extra_names)          # e.g. saturation variables for the driver; not used by the engine
    SB = SerBase(names, p=p, prec=T)
    g = SB.gen
    z, o = SB.z, SB.o
    N = lambda x: x if not isinstance(x, (int, Fraction)) else SB.num(x)      # numbers or ring elements
    dead = set(extra_zero)
    if n2zero:
        dead |= {'nr2', 'ni2'}
    def U(n):
        return z if n in dead else g[n]
    def P_(k):
        return g[k] if k in sym else SB.num(Fraction(par[k]))
    h0, s0, p0, l0 = [P_(k) for k in ('h0', 's0', 'p0', 'l0')]
    if par.get('g0') == 'line':             # the exceptional line 16 hh + g0 = 0 of part (ii-b)
        g0 = -(h0 * 16 + p0 * 8 + l0 * 8) if not vac else -(h0 * 16)
    else:
        g0 = P_('g0')
    if vac:
        p0 = l0 = z
    if s0zero:
        s0 = z
    half_ = SB.scal(Fraction(1, 2))
    hh = h0 + (p0 + l0) * half_
    a1 = g0 * half_ - hh * 2 + s0 * 2
    pim = -a1 - h0
    a = SB.ser([z, a1] + [U('a%d' % n) for n in range(2, T + 1)], T + 1)
    sg = SB.ser([s0] + [U('s%d' % n) for n in range(1, T)], T)
    mr = SB.ser([o, N(-1)] + [U('nr%d' % n) for n in range(2, T + 1)], T + 1)
    mi = SB.ser([z, pim] + [U('ni%d' % n) for n in range(2, T + 1)], T + 1)
    one = SB.ser([o], T + 1)
    dpsi = -a.integ()
    def prof(letter, c0, k):
        if vac:
            return SB.ser([], T)
        co = [c0] + [U('%s%d' % (letter, n)) for n in range(1, NPR + 1)]
        out = SB.ser([co[k]], T + 1)
        pw = one; f = 1
        for n in range(1, T // 2 + 2):
            pw = pw * dpsi; f *= n
            if k + n < len(co):
                out = out + pw * XS(SB, [co[k + n] * SB.scal(Fraction(1, f))], T + 1)
        return out
    KP = 6
    lser = [prof('l', l0, k) for k in range(KP)]
    Q = SB.inv(one + a * a)
    da = a.der()
    # lambda = -a l_0 - i a'/(1 - i a) - m'/m ;  -i a'/(1 - i a) = (a a' - i a') Q
    mm = SB.inv(mr * mr + mi * mi)
    dmr, dmi = mr.der(), mi.der()
    pir = (dmr * mr + dmi * mi) * mm
    pii = (dmi * mr - dmr * mi) * mm
    k = -(a * lser[0]) + a * da * Q - pir
    h = -(da * Q) - pii
    cc2 = SB.exp((a * lser[0]).integ() * (-2)) if not vac else one
    ib2 = (mr * mr + mi * mi) * Q * SB.inv(cc2)            # 1/b^2 = |m|^2 / (c^2 (1 + a^2))
    Pser = [prof('p', p0, kk) * ib2 for kk in range(KP)]
    K = k - a * Pser[0]
    half = Fraction(1, 2)
    q = (sg - h - da * half + K * a - (one - a * a) * (Pser[0] + lser[0]) * half) * half
    SB.K0, SB.k0, SB.h0, SB.a0, SB.Qv = K, k, h, a, Q
    SB.KI = SB.inv(K)
    SB.psi0 = dpsi
    SB._vars = {'q0': q}
    SB.Pk = lambda j: Pser[j]
    SB.lk = lambda j: lser[j]
    LS = LineSystem(SB, verbose=verbose, verify=False)
    nmax = nmax or (L - 1 if (L - 1) % 2 == 0 else L - 2)
    for n in range(1, nmax + 1):
        LS.solve(n)
    return SB, LS, dict(a1=a1, pim=pim, hh=hh, names=names)


def conditions(SB, LS, L):
    """list of (level n, name, X-order, polynomial) for the conditions visible at stage L"""
    out = []
    for nm, c in LS.cond.items():
        n = int(nm[1:nm.index('_')])
        for r in range(0, L - n):
            assert r < c.prec, (nm, r, c.prec)
            f = c.coef(r)
            if not f.is_zero():
                out.append((n, nm, r, f))
    return out


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    par = dict(h0=1, g0=6, s0=0, p0=Fraction(1, 2), l0=Fraction(-1, 3))
    t0 = time.time()
    SB, LS, info = crossing(L, par, verbose=True)
    cs = conditions(SB, LS, L)
    print('stage', L, ': %d conditions' % len(cs), '(%.1f s)' % (time.time() - t0))
    for n, nm, r, f in cs:
        print('  %s [X^%d]: %d terms, degree %d' % (nm, r, len(f), f.total_degree()))
