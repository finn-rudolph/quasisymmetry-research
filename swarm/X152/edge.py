"""Proof of the remaining indicial restrictions in spin.md.
Run SW_THREADS=1 swarm/sw run X152 swarm/X152/edge.py
"""
from powers import Powers, F, fmpq, fmpq_mpoly_ctx, Ordering, free_jets, differential_subtraction


def eliminate_speed(e, rows):
    p = rows['Q2']
    i = e.idx['b20']
    assert p.derivative(i) == 2
    return {k: e.subs(v, b20=e.g['b20']-p/2) for k, v in rows.items()}


def first_weights():
    e = Powers()
    J, n, h, R, b, t, A, C = e.J, e.n, e.h, e.R, e.b, e.t, e.A, e.C
    easy = F(1, 3)
    q = eliminate_speed(e, e.moderate(easy))
    assert q['C32'] == t*(2*R**2*b**2-2*R**2*b-4*R**2+R*b+6*R-2)/2
    for pair in (1, 2):
        for sign in (1, -1):
            r = eliminate_speed(e, e.moderate(easy, sign, pair))
            p, q = (r[k] % ((2*R-sign) if pair == 1 else (R*(b+1)-sign))
                    for k in ('C32', 'Q3'))
            if sign == 1:
                assert p == (t*(b*b+3*b*A-2*A)/4 if pair == 1 else -(R*t-t+C)/2)
            else:
                res = q.resultant(p, 'A' if pair == 1 else 'C')
                if pair == 1:
                    assert res == (b-4)*(2*b+1)*(b*b-2*b-12)*t**2/4
                else:
                    assert res == -2*t*R*(11*R-1)
        r = eliminate_speed(e, e.moderate(F(1, 2), -1, pair))
        p, q = (e.subs(r[k], R=-e.one/2 if pair == 1
                       else -2*e.one/3, b=e.one/2) for k in ('C32', 'Q3'))
        if pair == 1:
            assert p == t*(12*t*t-14*A-51)/16
            assert q == -3*t*(20*t*t+14*A-85)/16
        else:
            assert p == (5*t**3-25*t+3*C)/6
            assert q == -(35*t**3-175*t-3*C)/9
    # Negative-frequency inputs smaller than k^2, k^3, respectively.
    # W is the same differential consequence as in large.py.
    from large import consequence
    r, rows = e.r, e.rows
    w = consequence(r, rows)
    p = weight_parts(r, w, 3)[0]
    env = e.env(-1, R, e.one/2, J, t, A, C)
    v = e.evaluate(p, env)
    assert e.subs(v, A=e.zero, C=e.zero) == 0
    da, dc = (e.subs(v.derivative(e.idx[s]), A=e.zero, C=e.zero) for s in ('A', 'C'))
    assert da == t*(R-3)*(2*R-1)*J*n**2
    assert dc == 4*J*n*R
    print('Leading slow-spin tests and the negative orientation passed.')


def weight(s):
    if s.startswith('T'):
        return 1
    return dict(k=1, L=-1, a=2, b=2, c=3, d=3, a3=5, b3=5, c3=5, d3=5).get(s, 0)


def weight_parts(r, p, w):
    ds = tuple(weight(s) for s in r.names)
    ans = [{}, {}]
    for m, c in p.to_dict().items():
        j = int(w-sum(x*y for x, y in zip(m, ds)))
        assert j >= 0
        if j <= 1:
            ans[j][m] = c
    return tuple(r.R.from_dict(d) for d in ans)


class Edge:
    def __init__(self):
        r, rows = free_jets(4)
        raw = {'Q2': rows['Q2'], **differential_subtraction(r, rows)}
        assert raw['C42']-r.sub(raw['C42'], b3=r.z, d3=r.z) == (r.g['b3']-9*r.g['d3'])/5
        assert raw['C43']-r.sub(raw['C43'], a3=r.z, c3=r.z) == (-r.g['a3']+3*r.g['c3'])/5
        self.r = r
        self.parts = {k: weight_parts(r, p, 2 if k == 'Q2' else 2*int(k[1])-3)
                      for k, p in raw.items()}
        names = 'H J Z R F E X Y L0'.split()+r.names
        self.ring = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = g = dict(zip(names, self.ring.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.one, self.zero = self.ring.constant(1), self.ring.constant(0)
        self.H, self.J, self.Z, self.R, self.F = (g[s] for s in names[:5])
        self.n, self.h, self.P, self.T = (g[s] for s in ('n', 'h', 'P', 'T'))
        self.rels = [self.H**2, self.J**2+1, self.n*self.h-1, g['E']**2]

    def red(self, f):
        for p in self.rels:
            f %= p
        return f

    def sub(self, f, **kw):
        return self.red(f.compose(*(kw.get(s, x) for s, x in self.g.items())))

    def D(self, p):
        assert p.degrees()[self.idx['T9']] <= 0
        return self.red(sum((p.derivative(self.idx[s])*q for s, q in self.d.items()),
                            self.zero))

    def H0(self, p):
        return self.sub(p, H=self.zero)

    def pjets(self, f):
        high = max([0]+[i for i in range(1, 9) if f.degrees()[self.idx['P'+str(i)]] > 0])
        jv = self.first
        env = {}
        for j in range(1, high+1):
            if j > 1:
                jv = self.D(jv)
            env['P'+str(j)] = jv
        return self.sub(f, **env)

    def setup(self, free=False):
        g = self.g
        H, J, Z, n, P, T = self.H, self.J, self.Z, self.n, self.P, self.T
        env = dict(k=self.one, L=self.one, S=J+H*Z, b=-J*g['a'], d=-J*g['c'])
        self.d = dict(H=-P*H, Z=(P-2*J*n)*Z-2*T-H*n*Z**2)
        if free:
            # Here S is arbitrary and the first two pairs are negligible.
            env.update(S=g['S'], a=self.zero, b=self.zero, c=self.zero, d=self.zero)
            self.d['S'] = -n*(1+g['S']**2)-2*H*T
        for j in range(1, 10):
            for x in ('P', 'T'):
                s = x+str(j-1) if j > 1 else x
                self.d[s] = g[x+str(j)]-(P*g[s] if x == 'T' else 0)
        for a, m in [('a', 1), ('c', 2)]:
            self.d[a] = (J*m*n-P*weight(a))*g[a]
        raw = {}
        for k, pieces in self.parts.items():
            v = [f.compose(*(env.get(s, g[s]) for s in self.r.names)) for f in pieces]
            raw[k] = self.red(v[0]+H*v[1])
        f = raw['Q2']
        assert self.H0(f).derivative(self.idx['P1']) == 2*self.one/3
        self.first = self.H0(g['P1']-3*f/2)
        assert all(self.first.degrees()[self.idx['P'+str(i)]] <= 0 for i in range(1, 10))
        self.d['P'] = self.first
        self.first = self.pjets(g['P1']-3*f/2)
        self.d['P'] = self.first
        self.res = {k: self.pjets(q) for k, q in raw.items()}
        assert not self.res['Q2']
        self.remove_spin(g['S'] if free else J)

    def remove_spin(self, s):
        """Polynomial divisions of leading parts. Subtract the FULL derivatives."""
        g, T = self.g, self.T
        c = self.res['C32']
        rhs = [c]
        for _ in range(3):
            rhs.append(self.D(rhs[-1]))
        self.rem = {}
        for k, target in [('Q3', self.zero), ('C43', (-g['a3']+3*g['c3'])/5),
                          ('C42', (g['b3']-9*g['d3'])/5)]:
            p = self.res[k]
            if k == 'C42':
                p = self.red(p+4*s*T*self.h*g['T3']*c/5)
            for j in reversed(range(4)):
                v = 'T'+str(j+2)
                i = self.idx[v]
                u = self.H0(p)
                deg = int(u.degrees()[i])
                while deg > 0:
                    assert deg <= 2
                    a = u.derivative(i)
                    if deg == 2:
                        a = a.derivative(i)/2
                    z, rem = divmod(a, -4*T**2-self.one/4)
                    assert not rem
                    p = self.red(p-z*g[v]**(deg-1)*rhs[j])
                    u = self.H0(p)
                    assert u.degrees()[i] < deg
                    deg = int(u.degrees()[i])
            self.rem[k] = p
            assert self.H0(p) == target
        print('Leading remainders after Q2, C32', [self.H0(p) for p in self.rem.values()])

    def frozen(self, mode=0):
        g, n, h, J, R, F, T = self.g, self.n, self.h, self.J, self.R, self.F, self.T
        sub = dict(P=J*n*R, S=J, a=self.zero, c=self.zero)
        for j in range(1, 10):
            sub['T'+str(j)] = (J*n*R)**j*T
        if mode == 1:
            sub.update(a=J*n*F)
        if mode == 2:
            sub.update(c=J*n**2*F)
        w = self.sub(self.H0(self.first), **sub)
        assert w.derivative(self.idx['b20']) == -3*n**2
        sub['b20'] = self.red(g['b20']+w*h**2/3)
        G = self.sub(self.H0(self.res['C32']), **sub)
        rows = {k: self.sub(p.derivative(self.idx['H']), **sub) for k, p in self.rem.items()}
        B = rows['Q3']
        assert B.derivative(self.idx['c30']) == 12*n**2
        out = {}
        for k in ('C42', 'C43'):
            t = rows[k]
            out[k] = self.red(t-B*t.derivative(self.idx['c30'])*h**2/12)
        return G, tuple(out.values())

    def limits(self, free=False):
        n, h, J, R, F, T = self.n, self.h, self.J, self.R, self.F, self.T
        G, (a, b) = self.frozen()
        assert G == -T*(R-1)*(9*R+2*T**2-4)*n**2/4
        d = 4*(2*R-1)*(R-1)**2*n**3/5
        assert self.sub(a, T=self.zero) == d
        assert self.sub(b, T=self.zero) == -J*d/3
        for p in (a, b):
            assert not self.sub(p, R=self.one)
        d = 4*(T**2+1)*(32*T**2-1)*(2*T**2+5)**2*n**3/3645
        assert not (a-d) % (9*R+2*T**2-4)
        assert not (b+J*d/3) % (9*R+2*T**2-4)
        print('No matching first or second pair. Spin condition', G.factor())
        if free:
            return
        G, (a, b) = self.frozen(1)
        assert self.sub(G, R=self.one/2) == -T*(2*F-4*T**2-1)*n**2/16
        assert self.sub(a, R=self.one/2, T=self.zero) == -3*F*n**3/10
        assert self.sub(a, R=self.one/2, F=2*T**2+self.one/2) == -3*n**3/20
        G, (a, b) = self.frozen(2)
        assert self.sub(G, R=2*self.one/3) == -(3*F-T**3-T)*n**2/6
        sub = dict(R=2*self.one/3, F=(T**3+T)/3, Z=3*J*h*T/2)
        d = 4*(T**2+1)*(6*T**2+1)*n**3/135
        assert self.sub(a, **sub) == d
        assert self.sub(b, **sub) == -J*d/3
        print('Matching first pair impossible. Matching second pair requires T^2=-1/6.')


def main():
    first_weights()
    e = Edge()
    for free in (False, True):
        e.setup(free)
        e.limits(free)
    print('PASS. All b in (0,1/2] restricted as in spin.md.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
