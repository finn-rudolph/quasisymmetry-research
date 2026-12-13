"""Projection over K=C(u)^alg and the finite-spin checks of algebraic.md.
Run SW_THREADS=1 swarm/sw run X152 swarm/X152/algebraic.py
"""
from collections import defaultdict
from flint import fmpq_mpoly_ctx, Ordering
from check import free_jets
from powers import support


def weight(s):
    if s.startswith('T'):
        return 1+int(s[1:] or 0)
    return int(s == 'S')


class Germ:
    def __init__(self):
        r, f = free_jets(3)
        self.r, self.raw = r, f
        names = ['U', 'V', 'H', 'J', 'X', 'Y']+r.names
        self.ring = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = g = dict(zip(names, self.ring.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.U, self.V, self.H, self.J, self.X, self.Y = list(g.values())[:6]
        self.n, self.h, self.k, self.L = (g[s] for s in ['n', 'h', 'k', 'L'])
        self.one, self.zero = self.ring.constant(1), self.ring.constant(0)
        self.rels = [self.J**2+1, self.n*self.h-1, self.k*self.L-1]
        self.project()

    def red(self, p):
        for q in self.rels:
            p %= q
        return p

    def sub(self, p, **kw):
        return self.red(p.compose(*(kw.get(k, v) for k, v in self.g.items())))

    def D(self, p):
        assert p.degrees()[self.idx['P9']] <= 0
        return self.red(sum((p.derivative(self.idx[k])*v for k, v in self.d.items()),
                            self.zero))

    def coeff(self, p, j):
        i = self.idx['H']
        return self.ring.from_dict({m[:i]+(0,)+m[i+1:]: c
                                    for m, c in p.to_dict().items() if m[i] == j})

    def evaluate(self, key, d):
        r, p = self.r, self.raw[key]
        f = defaultdict(dict)
        for m, c in p.to_dict().items():
            u = d-sum(weight(s)*int(v) for s, v in zip(r.names, m))
            assert u >= 0
            f[u][m] = c
        return self.red(sum((self.H**u*r.R.from_dict(dd).compose(
            *(self.env[s] for s in r.names)) for u, dd in f.items()), self.zero))

    def project(self):
        U, V, H, n, h, L, g = self.U, self.V, self.H, self.n, self.h, self.L, self.g
        self.env = dict(g)
        self.d = dict(U=U*(U-V)+2*n*L**2*H+n**2*(1-L**4)*H**2,
                      H=-H*V, k=H*self.k*g['P'], L=-H*L*g['P'])
        for j in range(9):
            self.d['P'+str(j) if j else 'P'] = H*g['P'+str(j+1)]
        for a, b, j in (('a', 'b', 1), ('c', 'd', 2)):
            self.d[a], self.d[b] = -H*n*j*g[b], H*n*j*g[a]
        self.env['S'] = -U*h
        r = self.r
        assert self.raw['Q2'].derivative(r.idx['T2']) == 8*(r.g['T']+r.n*r.L**2)/3
        for p in self.raw.values():
            assert all(p.degrees()[r.idx['T'+str(j)]] <= 0 for j in range(6, 10))
        w = r.n*r.L**2
        for j in range(6):
            k = 'T'+str(j) if j else 'T'
            self.env[k] = self.red(-H**(j+1)*w.compose(*(g[s] for s in r.names)))
            if j < 5:
                w = r.D(w)
        self.env['T'] += self.one
        self.env['T1'] += V
        a = -3*self.evaluate('Q2', 4)/8
        self.d['V'] = self.red(a-2*V*V)
        self.env['T2'] += a
        assert not self.evaluate('Q2', 4)
        for j in range(2, 5):
            a = self.red(self.D(a)+(j+1)*V*a)
            self.env['T'+str(j+1)] += a
        self.C = self.evaluate('C32', 6)
        self.Q = self.evaluate('Q3', 8)
        assert not self.coeff(self.C, 0) and not self.coeff(self.Q, 0)

    def leading(self):
        U, V, H, J, n, h, N = self.U, self.V, self.H, self.J, self.n, self.h, self.n*self.L**2
        P = self.g['P']
        c, q = self.coeff(self.C, 1), self.coeff(self.Q, 1)
        assert self.C.degrees()[1] == c.degrees()[1] == 3
        assert self.Q.degrees()[1] == q.degrees()[1] == 4
        assert c == U*(18*U**3-56*U**2*V+26*U*V**2-5*U-6*V**3-13*V)/2
        assert q == -h*U**2*(16*U**4-304*U**3*V+354*U**2*V**2-13*U**2
                             -234*U*V**3-69*U*V+60*V**4-26*V**2)/2
        result = c.resultant(q, 'V')
        assert result
        print('Exact V degrees and leading resultant', result.factor())
        assert self.sub(c, V=U) == -9*U**2*(U**2+1)
        assert self.sub(self.coeff(self.C, 2), U=self.zero, V=self.zero) == -5*N
        for p, a, b in [(c, 3, 1), (q*n, 31, -7)]:
            for i, m in enumerate((a, b)):
                assert self.sub(p.derivative(i), U=J, V=J) == 9*J*m/2
        dv = self.d['V']
        tail = dv-(U**2/2+5*U*V/2-3*V**2+4*P*H*U**3+3*N*H/2)
        for m in tail.to_dict():
            i, j, d = m[:3]
            assert d >= 1 and i+j <= 2 and 2*d+i+j > 2
        # Pole of U, alpha=2. This is an exact check on all monomials.
        terms = {}
        for m, a in self.C.to_dict().items():
            deg = m[0]+m[1]-m[2]
            assert deg <= 3
            if deg == 3:
                terms[m] = a
        s = self.sub(self.ring.from_dict(terms), H=self.one, U=2*V)
        assert s == -2*(608*P*V+17)*V**4
        assert s % (32*P*V+3) == 80*V**4
        print('Pole alpha=2 fails. Jacobian at U=V=J has rows (3,1), (31,-7) up to units.')

    def series(self, p, u, v):
        """Substitute U,V by building their powers in the truncated ring."""
        if not p:
            return self.zero
        d = defaultdict(dict)
        for m, c in p.to_dict().items():
            d[int(m[0]), int(m[1])][(0, 0)+m[2:]] = c

        def powers(t, i):
            a = [self.one]
            for _ in range(i):
                a.append(self.red(a[-1]*t))
            return a

        up = powers(u, max(k[0] for k in d))
        vp = powers(v, max(k[1] for k in d))
        return sum((self.red(self.red(up[i]*vp[j])*self.ring.from_dict(g))
                    for (i, j), g in d.items()), self.zero)

    def implicit(self):
        J, H, n, k, L, g = self.J, self.H, self.n, self.k, self.L, self.g
        self.rels.insert(0, H**5)
        u = v = J
        K = g['I2']**2-3*J*g['b11']
        B = 64*g['b20']-32*g['b02']+16*g['pp']+37
        for j in (1, 2, 3):
            def val(p, d):
                return self.coeff(self.series(p, u, v), d)
            c, q = val(self.C, j+1), val(self.Q, j+1)
            a = self.red(J*(7*c+n*q)/234)
            b = self.red(2*J*c/9-3*a)
            u, v = u+H**j*a, v+H**j*b
            assert not val(self.C, j+1) and not val(self.Q, j+1)
            du = val(self.d['U']-self.D(u), j)
            dv = val(self.d['V']-self.D(v), j)
            if j == 1:
                assert a == -g['P'] and b == -2*g['P']-2*J*n*L**2
                assert not du and not dv
            if j == 2:
                assert du == (B*k**2-84*K)/468 and dv == -3*du
                print('Second-order residual gives', du.factor())
            if j == 3:
                t = self.sub(3*du+dv, b20=g['b02']/2-g['pp']/4-37*self.one/64+21*L**2*K/16)
                assert t == J*g['a']/6+19*L**2*n*K/16-185*n/192
                print('Third-order compatibility', t)
        self.rels.pop(0)

    def ordinary(self):
        """z finite nonzero, T unbounded at u infinity."""
        r = self.r
        S, n, k, a = r.get('S n k a')
        for key, deg in [('Q2', 6), ('Q3', 10), ('C32', 8)]:
            f = r.z
            for (_, t, s, p, c), v in support(r, self.raw[key]).items():
                if c:
                    continue
                assert 2*t+s+5*p <= deg
                if 2*t+s+5*p == deg:
                    f += v
            q = r.sub(f, T=-n*k**2*S**2/2)
            if key == 'Q2':
                assert q == n*S*(n**3*k**4*S**5-4*a)/6
            if key == 'Q3':
                assert q == r.red((n**3*k**4*S**5-2*a)**2*r.L**2/8)
        r0 = self.raw['Q3']
        assert r.coeff(r0, a=2) == r.L**2/2
        assert not r.coeff(r0, b=2) and not r.coeff(r0, a=1, b=1)
        print('Finite nonzero z at clock infinity excludes growing T and first oscillator.')


def main():
    e = Germ()
    e.leading()
    e.implicit()
    e.ordinary()
    print('PASS. Algebraicity obstruction and bounded-end calculation through level four.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
