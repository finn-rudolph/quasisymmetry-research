"""M25: the reduced real system.  Unknown functions k, h, g (free), a, s (state):
      a' = N1/(2k),         N1 = 4ks - 2k'a - 4kh + 4(k^2+h^2)a + (1+a^2)g      (definition of the strain s)
      s' = S1/(2 k^2 g),    S1 from R1 (the principal stage-5 ODE)
Ring Q[k0.., h0.., g0.., a0, s0] with denominators k0^i g0^j (class Fr)."""
import pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering


class Phase:
    def __init__(self, nk, nh, ng, R1src=None):
        self.names = ['k%d' % j for j in range(nk + 1)] + ['h%d' % j for j in range(nh + 1)] + ['g%d' % j for j in range(ng + 1)] + ['a0', 's0']
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        self.gens = self.ctx.gens()
        self.ix = {n: i for i, n in enumerate(self.names)}
        self.v = dict(zip(self.names, self.gens))
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({tuple([0] * len(self.names)): 1})
        self.next = {}
        for b, n in (('k', nk), ('h', nh), ('g', ng)):
            for j in range(n):
                self.next[self.ix['%s%d' % (b, j)]] = self.ix['%s%d' % (b, j + 1)]
        v = self.v
        k0, k1, h0, a0, g0, s0 = v['k0'], v['k1'], v['h0'], v['a0'], v['g0'], v['s0']
        self.k0, self.g0 = k0, g0
        self.N1 = 4*k0*s0 - 2*k1*a0 - 4*k0*h0 + 4*(k0**2 + h0**2)*a0 + (1 + a0**2)*g0
        self.S1 = None

    def Fr(self, num, ek=0, eg=0):
        return Fr(self, num, ek, eg)

    def D(self, f):
        """derivative of a Fr"""
        num, ek, eg = f.num, f.ek, f.eg
        P = self
        acc = P.zero
        if not num.is_zero():
            dg = num.degrees()
            for i, d in enumerate(dg):
                if d == 0:
                    continue
                n = P.names[i]
                if n == 'a0' or n == 's0':
                    continue
                if i not in P.next:
                    raise ValueError('jet exhausted ' + n)
                acc = acc + num.derivative(i) * P.gens[P.next[i]]
        dnum = Fr(P, acc)
        ia, isx = P.ix['a0'], P.ix['s0']
        da = num.derivative(ia)
        if not da.is_zero():
            dnum = dnum + Fr(P, da * P.N1, 1, 0) * fmpq(1, 2)
        ds = num.derivative(isx)
        if not ds.is_zero():
            assert P.S1 is not None
            dnum = dnum + Fr(P, ds * P.S1, 2, 1) * fmpq(1, 2)
        # quotient rule for the monomial denominator k0^ek g0^eg:  (num/den)' = num'/den - num (ek k1/k0 + eg g1/g0)/den
        out = Fr(P, dnum.num, dnum.ek + ek, dnum.eg + eg)
        if ek:
            out = out - Fr(P, num * P.v['k1'] * ek, ek + 1, eg)
        if eg:
            out = out - Fr(P, num * P.v['g1'] * eg, ek, eg + 1)
        return out


class Fr:
    """num / (k0^ek g0^eg)"""
    __slots__ = ('P', 'num', 'ek', 'eg')

    def __init__(self, P, num, ek=0, eg=0):
        self.P = P
        # normalise: cancel common powers of k0, g0
        if num.is_zero():
            ek = eg = 0
        else:
            ik, ig = P.ix['k0'], P.ix['g0']
            if ek > 0 or eg > 0:
                mk = min(m[ik] for m in num.monoms()) if ek > 0 else 0
                mg = min(m[ig] for m in num.monoms()) if eg > 0 else 0
                ck, cg = min(mk, ek), min(mg, eg)
                if ck or cg:
                    d = {}
                    for m, c in num.to_dict().items():
                        mm = list(m); mm[ik] -= ck; mm[ig] -= cg
                        d[tuple(mm)] = c
                    num = P.ctx.from_dict(d)
                    ek -= ck; eg -= cg
        self.num, self.ek, self.eg = num, ek, eg

    def __add__(self, o):
        P = self.P
        if not isinstance(o, Fr):
            o = Fr(P, P.one * o)
        ek, eg = max(self.ek, o.ek), max(self.eg, o.eg)
        n = self.num * P.k0**(ek - self.ek) * P.g0**(eg - self.eg) + o.num * P.k0**(ek - o.ek) * P.g0**(eg - o.eg)
        return Fr(P, n, ek, eg)

    def __neg__(self):
        return Fr(self.P, -self.num, self.ek, self.eg)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if isinstance(o, Fr):
            return Fr(self.P, self.num * o.num, self.ek + o.ek, self.eg + o.eg)
        return Fr(self.P, self.num * o, self.ek, self.eg)

    def __pow__(self, n):
        return Fr(self.P, self.num**n, self.ek * n, self.eg * n)

    def __repr__(self):
        return 'Fr(%d terms / k0^%d g0^%d)' % (len(self.num), self.ek, self.eg)


def subst_a(P, names_src, poly_src, amap):
    """poly_src: fmpq_mpoly in a ring with variable names names_src containing a1, a2, ...; amap: dict 'a1' -> Fr.
    other variables must exist in P with the same names.  Returns Fr."""
    groups = {}
    ia = [(n, names_src.index(n)) for n in amap]
    for m, c in poly_src.to_dict().items():
        key = tuple(m[i] for n, i in ia)
        mm = [0] * len(P.names)
        for i, e in enumerate(m):
            if e and names_src[i] not in amap:
                mm[P.ix[names_src[i]]] = e
        groups.setdefault(key, {})[tuple(mm)] = c
    out = Fr(P, P.zero)
    for key, dd in groups.items():
        t = Fr(P, P.ctx.from_dict(dd))
        for (n, i), e in zip(ia, key):
            if e:
                t = t * amap[n]**e
        out = out + t
    return out
