"""Equations and Hilbert bounds for a pole of the two quadrupole components.

Work over Q up to the homogeneous rank tests. The latter are lower bounds
on ranks from finite fields, not assumptions of good reduction.
"""
import itertools
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
from qslib import singular as sg

from balance import Balance
from rates import build
from check import free_jets


def piece(r, f, weights, d):
    ii = [(r.idx[x], w) for x, w in weights.items()]
    return r.R.from_dict({m: q for m, q in f.to_dict().items()
                          if sum(m[i]*w for i, w in ii) == d})


class Principal(Balance):
    weights = dict(Y=1, p=1, G=2, Gi=-2, A=1, W=1, W1=2, a=3, b=3, c=5, d=5)
    depth = 1

    def __init__(self):
        r, q = build()
        self.r = r
        self.r0, free = free_jets(4)
        g = r.g
        A, Y, x, p, G, gi, n, k = r.get("A Y X p G Gi n k")
        self.E, self.I = E, I = r.get("A4 A5")
        self.raw = {'A': r.d['A'], 'H': r.d['W1'],
                    'f': r.red(q*k*k*gi/4),
                    'v': r.red((r.D(q)+6*A*q)*k*k*gi/4)}
        self.flow = {s: self.scale(q, 1+self.weights.get(s, 0))
                     for s, q in r.d.items()
                     if s[0] not in ('A', 'W') or s in ('A', 'W', 'W1')}
        self.high = {}
        self.sub = {}
        for s, deg in [('A', 2), ('H', 3), ('f', 4), ('v', 5)]:
            dil = self.scale(self.raw[s], deg)
            self.high[s] = r.coeff(dil, A4=0)
            self.sub[s] = r.coeff(dil, A4=1, a=0, b=0, c=0, d=0)
        r.rules[:0] = [E**2, I**2+1]
        P, T = p-E*x, Y-E*n*r.L**2
        self.env = dict(g)
        self.env.update(S=-x*r.h, P=P, T=T, a3=r.z, b3=r.z, c3=r.z, d3=r.z)
        for i in range(1, 8):
            P, T = self.D(P), self.D(T)
            self.env['P'+str(i)] = P
            self.env['T'+str(i)] = T
        for s, deg in [('C43', 7), ('C42', 8)]:
            f = self.r0.sub(free[s], a3=self.r0.z, b3=self.r0.z,
                            c3=self.r0.z, d3=self.r0.z)
            dil = self.lift(f, deg+1)
            assert not r.coeff(dil, A4=0)
            self.high[s] = r.coeff(dil, A4=1)*(n if s == 'C42' else r.one)
        r.rules.pop(0)
        self.C = fmpq_mpoly_ctx.get('p y a w h j z'.split())
        self.q1, self.q2 = [self.project(s) for s in (1, 2)]
        print('Radial weights and projected flows passed.')

    def lift(self, f, d):
        r0, r, E = self.r0, self.r, self.E
        def weight(s):
            if s[0] in ('P', 'T'):
                return 1+int(s[1:] or 0)
            return self.weights.get(s, 0)
        out = r.z
        for m, c in f.to_dict().items():
            terms = [(s, int(j)) for s, j in zip(r0.names, m) if j]
            drop = d-sum(weight(s)*j for s, j in terms)
            assert drop >= 0
            if drop > self.depth:
                continue
            term = c*E**drop
            for s, j in terms:
                term = r.red(term*self.env[s]**j)
            out += term
        return r.red(out)

    def project(self, mode):
        r, I, C = self.r, self.I, self.C
        X, g, G = r.get('X A1 G')
        a1, d2 = (G*g, r.z) if mode == 1 else (r.z, G*g)
        sub = dict(X=r.n*(X*r.L**2-I), b=-I*a1, a=a1, c=I*d2, d=d2)
        p, y, a, w, h, j, z = C.gens()
        env = dict(Y=y, p=p, A=a, W=w, W1=h, G=p*p+y*y, X=z)
        data = {}
        for key, f in self.high.items():
            t = r.sub(f, **sub)
            q = C.constant(0)
            for m, c in t.to_dict().items():
                v = C.constant(c)
                for k, l in zip(r.names, m):
                    if l and k != 'A1':
                        v *= env[k]**int(l)
                assert m[r.idx['A1']] >= m[r.idx['X']]
                q += v*j**int(m[r.idx['A1']]-m[r.idx['X']])
            if key in ('C43', 'C42'):
                q, t = divmod(q, p*p+y*y)
                assert not t
            data[key] = q
        flow = [a*p-w*y, a*y+w*p, data['A'], h, data['H'], -2*a*j, 2*(p-a)*z+2*y*j]
        def diff(f):
            return sum(t*f.derivative(i) for i, t in enumerate(flow))
        assert diff(data['f'])+(8*a-2*p)*data['f'] == data['v']
        data['m'] = data['C43']+16*a*data['f']/5-8*data['v']/15
        data['b'] = data['C42']-96*a**2*data['f']/5+16*a*data['v']/5
        return data, diff


def check_hilbert(C, polys, names, weights, bound):
    # Reduction respects weights. No denominators at either prime.
    for f in polys:
        deg = set()
        for m, c in f.to_dict().items():
            for r in (65521, 65519):
                assert int(c.q) % r
            deg.add(sum(weights[names.index(s)]*int(l) for s, l in zip(C.names(), m) if l))
        assert len(deg) == 1
    wp = ','.join(map(str, weights))
    for ch in (65521, 65519):
        line = sg.ring(ch, names, order='wp('+wp+')')+'\n'
        line += sg.ideal(polys, variables=list(C.names()))
        line += '\noption(redSB); ideal G=std(I); '
        line += sg.emit('dim', 'dim(G)')+sg.emit('hb', 'hilb(G,1,intvec('+wp+'))')
        result = sg.run(line, timeout=100, max_rss_gb=2)
        if not result.ok:
            print(result.summary(), result.output[-440:])
            raise SystemExit(3)
        assert result.value('dim') == '1'
        num = [int(x) for x in result.value('hb').split(',')]
        # hilb(G,1,...) is the numerator. Test at least one full
        # recurrence window beyond its degree to prove the eventual value.
        H = num[:]+[0]*(2*sum(weights))
        for w in weights:
            for i in range(w, len(H)):
                H[i] += H[i-w]
        assert all(x == bound for x in H[-sum(weights):])
        print('char', ch, 'numerator', num, 'eventual', bound)


def plain(C, data, D):
    p, y, a, w, h, j, z = C.gens()
    o = C.constant(0)
    f, rows = data['f'], []
    conic = (w+2*y)**2-2*(p*p+y*y)
    for _ in range(7):
        q = f.compose(p, y, a, w, h, o, o)
        assert not q.compose(o, o, a, w, h, o, o) % (h*h+4*a**4)
        assert not q.compose(p, y, o, w, -2*p*w, o, o) % conic
        rows.append(q.compose(p, y, a, 3*p+5*y+7*a, h, o, o))
        f = D(f)
    check_hilbert(C, rows, ['p','y','a','h'], [1,1,1,2], 4)


def second(C, data, D):
    p, y, a, w, h, j, z = C.gens()
    o = C.constant(0)
    rows = []
    for k in ('f', 'v', 'm', 'b'):
        f = data[k]
        for _ in range(1 if k == 'f' else 3):
            assert not f.compose(o, o, a, w, h, o, z) % (h*h+4*a**4)
            rows.append(f.compose(p, y, a, 3*p+5*y+7*a, h, j, 2*j+13*a**3+17*p**3))
            f = D(f)
    check_hilbert(C, rows, ['p','y','a','h','j'], [1,1,1,2,3], 2)


def first(C, data, D):
    p, y, a, w, h, j, z = C.gens()
    o = C.constant(0)
    # Reuse y as the free ratio after differentiating the unscaled rows.
    rows = []
    for k in ('f', 'v', 'm', 'b'):
        f = data[k]
        for _ in range(1 if k == 'f' else 3):
            q = f.compose(p, p*y, a, w, h, j, z)
            if k != 'f':
                q, rem = divmod(q, p)
                assert not rem
            rows.append(q)
            f = D(f)

    # Split in the three generators of the two signed directions at p=0.
    triples = []
    for f in rows:
        fp = f.subs({'p': 0})
        fh = fp.compose(p, y, a, w, -2*w*a, j, z)
        r, rem = divmod(fh, w*w+a*a)
        assert not rem
        ss = ((f-fp)//p, (fp-fh)//(h+2*a*w), r)
        assert f == p*ss[0]+(h+2*a*w)*ss[1]+(w*w+a*a)*ss[2]
        triples.append(ss)

    def low(f):
        return min(2*int(u[0]+u[4])+int(u[2]+u[3]) for u in f.to_dict())

    # Adding minors is valid before any cut, since the vector has p nonzero.
    for u, v, t in itertools.combinations(triples[:7], 3):
        f = sum(u[i]*(v[(i+1)%3]*t[(i+2)%3]-v[(i+2)%3]*t[(i+1)%3])
                for i in range(3))
        if f and low(f) >= 5:
            rows.append(f)
    assert [low(f) for f in rows[:10]] == [4,3,4,5,3,4,5,4,5,6]
    assert low(rows[7]-3*j*rows[0]/5-8*a*rows[1]/5-2*rows[2]/5) >= 5
    conic = 8*p*p-8*y*y*p*p-16*y*p*w-4*w*w-w*z
    # In the following substitution J is introduced as a formal root via
    # p (the variable is no longer needed after setting p to zero).
    J = p
    for f in rows:
        assert not f.compose(p, y, o, w, -2*p*w, o, z) % conic
        v = f.compose(o, y, a, -J*a, 2*J*a*a, (64*a-3*J*z)/11, z)
        assert not v % (J*J+1)
    print('First-pair auxiliary equations', len(rows), 'and all lower bounds passed.')
    args = p, C.constant(5), a, w, h, j, 2*j+13*a+17*p+23*w
    vals = [f.compose(*args) for f in rows]
    check_hilbert(C, vals, ['p','a','w','h','j'], [1,1,1,2,1], 25)


def transverse(pr):
    """At t=1/7, X=0 the two growing modes give j columns with z=0.
    At this specialization z' has a j term. Include the z columns
    throughout the Lie derivatives, then discard them at evaluation.
    """
    Q = fmpq_mpoly_ctx.get('p y a w h'.split())
    p, y, a, w, h = Q.gens()
    o = Q.constant(0)
    def pull(f):
        return f.compose(p, y, a, w, h, o, o)
    base = {k: pull(pr.q1[0][k]) for k in ('A', 'H', 'f')}
    cols = []
    for data, _ in (pr.q1, pr.q2):
        for s in ('j', 'z'):
            cols.append({k: pull(data[k].derivative(s)) for k in base})
    # Extract x, N=n/k^2, I2 from the one-weight drop. Check the
    # decomposition with all parameters present.
    r = pr.r
    for s in ('X', 'n', 'I2'):
        env = dict(p=p, Y=y, G=p*p+y*y, A=a, W=w, W1=h, L=Q.constant(1))
        col = {}
        for k in base:
            u = pr.sub[k]
            parts = [r.diff(u, t) for t in ('X', 'n', 'I2')]
            assert u == sum(c*f for c, f in zip(r.get('X n I2'), parts))
            assert all(v <= 0 or name in env and name != 'L' or
                       name == 'L' and s == 'n' and v == 2
                       for name, v in zip(r.names, r.diff(u,s).degrees()))
            if s == 'n':
                assert not r.diff(u,s) % (r.L**2)
            col[k] = r.diff(u,s).compose(*(env.get(y, o) for y in r.names))
        cols.append(col)
    def D(f):
        flow = [a*p-w*y, a*y+w*p, base['A'], h, base['H']]
        return sum(t*f.derivative(i) for i, t in enumerate(flow))
    f, g = base['f'], [d['f'] for d in cols]
    rows = []
    for _ in range(8):
        allcols = [f.derivative(k) for k in ('a','w','h')]+g
        rows.append([u.compose(p, y, o, w, -2*p*w) for u in allcols])
        dt = [-2*a*g[0]+2*y*g[1], 2*(p-a)*g[1],
              -2*a*g[2]+2*y*g[3], 2*(p-a)*g[3], o, 2*y*g[4]-2*p*g[5], o]
        g = [D(u)+s+f.derivative('a')*d['A']+f.derivative('h')*d['H']
             for u, s, d in zip(g, dt, cols)]
        f = D(f)
    for w0 in [8, -12]:
        def rank(ix):
            def at(u):
                return sum(u.subs(dict(p=1,y=fmpq(1,7),w=fmpq(w0,7))).to_dict().values(), fmpq(0))
            return fmpq_mat([[at(row[i]) for i in ix] for row in rows]).rank()
        first = [0,1,2,3,5]
        assert rank(first) == 5 and rank(first+[7,9]) == 5 and rank(first+[8]) == 6
    print('At t=1/7, X=0 both conic sheets give ranks 5,5,6 for first five, +x,I2 and +N.')
    return rows


def main():
    proj = Principal()
    plain(proj.C, *proj.q2)
    second(proj.C, *proj.q2)
    first(proj.C, *proj.q1)
    transverse(proj)
    print('PASS. Principal cone and first correction checks.')

if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
