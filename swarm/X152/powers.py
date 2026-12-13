"""Exact weighted extractions for the Puiseux torsion calculation in spin.md."""
from fractions import Fraction as F
from collections import defaultdict
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from check import free_jets


def support(r, p):
    """Exponents of z,T,S and the two pairs. P jets and profiles have weight zero."""
    s = defaultdict(dict)
    for m, c in p.to_dict().items():
        a = {k: int(v) for k, v in zip(r.names, m) if v}
        t = sum(a[k] for k in a if k.startswith('T'))
        z = F(a.get('k', 0)-a.get('L', 0), 2)
        assert z.denominator == 1
        label = (z, t, a.get('S', 0), a.get('a', 0)+a.get('b', 0),
                 a.get('c', 0)+a.get('d', 0))
        s[label][m] = c
    return {k: r.R.from_dict(d) for k, d in s.items()}


def speed_degree(r, m):
    return (m[r.idx["k"]]-m[r.idx["L"]])//2+m[r.idx["a"]]+m[r.idx["b"]]


def speed_part(r, p, d):
    return r.R.from_dict({m: c for m, c in p.to_dict().items() if speed_degree(r, m) == d})


def differential_subtraction(r, rows):
    """Cancel speed-degree s-1 by linear combinations of derivatives of Q2."""
    orig = r.d['S']
    r.d['S'] = -r.n*(1+r.g['S']**2)
    f = [speed_part(r, rows['Q2'], 1)]
    for _ in range(6):
        f.append(r.D(f[-1]))
    divisors = {}
    for label in rows:
        if label in ('Q2', 'Q4'):
            continue
        p = speed_part(r, rows[label], int(label[1])-1)
        ds = []
        for j in reversed(range(1, 8)):
            var = 'P'+str(j)
            i = r.idx[var]
            while p and p.degrees()[i] > 0:
                h = int(p.degrees()[i])
                q = r.red(r.coeff(p, **{var: h})*r.g[var]**(h-1)*3*r.L**2/2)
                ds.append((j-1, q))
                p = r.red(p-f[j-1]*q)
                assert not p or p.degrees()[i] < h
        assert not p
        divisors[label] = ds
    r.d['S'] = orig
    q = [rows['Q2']]
    for _ in range(max(i for a in divisors.values() for i, p in a)):
        q.append(r.D(q[-1]))
    return {label: r.red(rows[label]-sum(q[i]*p for i, p in ds))
            for label, ds in divisors.items()}


def rate(m, b, x, y):
    z, t, s, a, c = m
    return z+b*t+max(0, (b-1)/2)*s+a*x+c*y


def large(b):
    return (5*b-1)/2, 4*b-1, {'Q2': 3*b-1, 'C32': 4*b-1, 'Q3': 5*b-2}


def small(b):
    x = max(1, 2*b)
    return x, x+b, {'Q2': x, 'C32': x+b, 'Q3': x+b}


class Powers:
    def __init__(self):
        r, f = free_jets(3)
        self.r = r
        self.unreduced = f
        self.rows = {'Q2': f['Q2'], **differential_subtraction(r, f)}
        self.s = {k: support(r, p) for k, p in self.rows.items()}
        self.raw = {k: support(r, p) for k, p in f.items()}
        names = 'J R b s t A C n h E'.split()+[v for v in r.names if v.startswith(
            ('b0', 'b1', 'b2', 'c0', 'c1', 'c2', 'c3', 'I', 'pp')) and v != 'c3']
        self.ring = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ring.gens()))
        self.idx = {k: i for i, k in enumerate(names)}
        self.J, self.R, self.b, self.S, self.t, self.A, self.C, self.n, self.h, self.E = (
            list(self.g.values())[:10])
        self.one, self.zero = self.ring.constant(1), self.ring.constant(0)
        for k, terms in self.raw.items():
            for m in terms:
                x, y, u = large(F(1))
                assert rate(m, F(1), x, y) <= u[k]
                # A linear inequality on b>=1 is checked at 1 and in its recession direction.
                x1, y1, u1 = large(F(2))
                assert rate(m, F(2), x1, y1)-rate(m, F(1), x, y) <= u1[k]-u[k]
                assert m[3] <= (2 if k == 'Q3' else 1)
                assert not (m[3] and m[4])
        for k, terms in self.s.items():
            for m in terms:
                for b in (F(0), F(1, 2), F(1)):
                    x, y, u = small(b)
                    assert rate(m, b, x, y) <= u[k]

    def red(self, q):
        return q % (self.J**2+1) % (self.n*self.h-1) % self.E**2

    def subs(self, q, **kw):
        return self.red(q.compose(*(kw.get(k, x) for k, x in self.g.items())))

    def env(self, sign, R, b, tilt, spin, a, c):
        J, n = self.J, self.n
        e = {k: self.g.get(k, self.zero) for k in self.r.names}
        e.update(k=self.one, L=self.one, P=J*n*R, T=spin, S=tilt,
                 a=a, b=-J*sign*a, c=c, d=-J*sign*c)
        for i in range(1, 10):
            e['T'+str(i)] = self.red(spin*(2*J*n*b*R)**i)
        return e

    def evaluate(self, q, env):
        return self.red(q.compose(*(env[s] for s in self.r.names)))

    def face(self, b, env, high=False):
        """Choose the common face along the open interval by one interior value.

        Every exponent difference is affine and nonpositive by the endpoint bounds.
        The symbolic rate in the leading derivatives is kept in env.
        """
        x, y, u = (large if high else small)(b)
        rows = {}
        for k, terms in (self.raw if high else self.s).items():
            q = sum((v for m, v in terms.items() if rate(m, b, x, y) == u[k]), self.r.z)
            rows[k] = self.evaluate(q, env)
        return rows

    def moderate(self, b, sign=1, pair=0):
        J, n, h = self.J, self.n, self.h
        env = self.env(sign, self.R, self.b, J, self.t,
                       J*n*self.A if pair == 1 else self.zero,
                       J*n*n*self.C if pair == 2 else self.zero)
        rows = self.face(b, env)
        return {k: self.red(q*h**(3 if k == 'Q3' else 2)) for k, q in rows.items()}
