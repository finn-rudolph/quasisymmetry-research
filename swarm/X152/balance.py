"""Exact leading equations for escape of the arclength exponential, clock.md.
The variables A4, A5, W5 etc are unused names of the rate ring.
"""
from rates import build
from check import free_jets
from flint import fmpq_mat, fmpq_mpoly_ctx


def part(r, f, w, d):
    idx = [(r.idx[v], j) for v, j in w.items()]
    return r.R.from_dict({m: c for m, c in f.to_dict().items()
                          if sum(j*m[i] for i, j in idx) == d})


class Balance:
    depth = 3
    weights = dict(A=1, W=1, W1=2, a=2, b=2, c=3, d=3)

    def __init__(self):
        r, q = build()
        self.r = r
        E, self.J, self.I = r.get('A4 A5 A3')
        self.E = E
        self.r0, raw = free_jets(4)
        r0 = self.r0
        u, v, U, V = r0.get('a3 b3 c3 d3')
        self.sources = {}
        for label, extra in [('C43', (-u+3*U)/5), ('C42', (v-9*V)/5)]:
            p = r0.sub(raw[label], a3=r0.z, b3=r0.z, c3=r0.z, d3=r0.z)
            assert raw[label] == p+extra
            self.sources[label] = p
        # E is constant in this bookkeeping dilation, hence no loss of depth.
        self.flow = {k: self.scale(p, 1+self.weights.get(k, 0)) for k, p in r.d.items()
                     if k[0] not in ('A', 'W') or k in ('A', 'W', 'W1')}
        for s in ('A1', 'A2', 'A3', 'A4', 'A5', 'W2', 'W3', 'W4', 'W5'):
            assert all(p.degrees()[r.idx[s]] <= 0 for p in [q, *(r.d[y] for y in self.flow)])
        A, W, H, Y, p, x, G, g, n, h = r.get('A W W1 Y p X G Gi n h')
        f = self.scale(r.red(q*r.k**2*g/4), 4)
        v = self.scale(r.red((r.D(q)+6*A*q)*r.k**2*g/4), 5)
        self.trunc = E**(self.depth+1)
        r.rules[:0] = [self.trunc, self.I**2+1, self.J**2+1]
        values = dict(r.g)
        P, T = p-x, Y-n*r.L**2
        values.update(S=-x*h, P=P, T=T)
        for j in range(1, 8):
            P, T = self.D(P), self.D(T)
            values['P'+str(j)] = P
            values['T'+str(j)] = T
        self.env = values
        self.rows = {'f': f, 'v': v}
        for key, m, cf, cv in [('C43', 6, -16*G*A/5, 8*G/15),
                               ('C42', 7, 96*G*A**2*h/5, -16*G*h*A/5)]:
            p0 = self.lift(self.sources[key], m)
            assert not r.coeff(p0, A4=0)
            self.rows[key] = r.red(p0-E*(cf*f+cv*v))//E
        r.rules.remove(self.trunc)
        print('Natural weights bounded. Degree-three oscillators isolated in C43,C42.')
        self.leading()

    def scale(self, p, d):
        r = self.r
        terms = {}
        for m, c in p.to_dict().items():
            s = d-sum(m[r.idx[k]]*j for k, j in self.weights.items())
            assert s >= 0
            if s > self.depth:
                continue
            t = list(m)
            assert not t[r.idx['A4']]
            t[r.idx['A4']] = s
            terms[tuple(t)] = c
        return r.R.from_dict(terms)

    def D(self, p):
        r = self.r
        return r.red(sum((r.diff(p, k)*q for k, q in self.flow.items()), r.z))

    def lift(self, p, d):
        r, r0, E = self.r, self.r0, self.E
        cache = {}

        def weight(s):
            if s[0] in ('P', 'T'):
                return int(s[1:] or 0)
            return self.weights.get(s, 0)

        def item(s, j):
            if (s, j) not in cache:
                if j == 1:
                    cache[s, j] = self.env[s]
                else:
                    cache[s, j] = r.red(item(s, j-1)*item(s, 1))
            return cache[s, j]

        result = r.z
        for m, c in p.to_dict().items():
            terms = [(v, int(j)) for v, j in zip(r0.names, m) if j]
            a = d-sum(weight(v)*j for v, j in terms)
            assert a >= 0
            if a > self.depth:
                continue
            q = c*E**a
            for v, j in terms:
                q = r.red(q*item(v, j))
                if not q:
                    break
            result += q
        return r.red(result)

    def leading(self):
        r, I, J = self.r, self.I, self.J
        A, W, H, Y, p, x, G, gi, n, h, a, d = r.get('A W W1 Y p X G Gi n h a d')
        scale = dict(b=-I*a, c=I*d, X=n*(x*r.L**2-I))
        self.top = {k: r.sub(r.coeff(v, A4=0), **scale)
                    for k, v in {**self.rows, **self.flow}.items()}
        top = self.top
        assert top['A'] == -2*A**2-gi*(p-I*n)*a/4
        assert top['W'] == H
        assert top['W1'] == -4*A*H-gi*((3*Y*A+(p+2*I*n)*W)*a+2*d)/4
        assert r.sub(top['f'], a=r.z, d=r.z) == 4*A**4+H**2
        assert r.sub(top['v'], a=r.z) == -3*gi*(2*A*W+H)*d/2
        assert not r.sub(top['C43'], a=r.z)
        assert r.sub(top['C42'], a=r.z) == 3*gi*d**2*h/10
        # Dominant rotation.
        lim = dict(A=r.z, W1=r.z, d=r.z)
        assert r.sub(r.coeff(top['v'], a=1), **lim) == W**3*gi*(Y+p*x/4)
        assert r.sub(r.coeff(top['C42'], a=1), **lim) == h*W**4*(2*p/5-Y*x/10)
        assert r.sub(r.coeff(self.rows['C42'], A4=1, a=0, b=0, c=0, d=0),
                     **lim) == -2*Y*G*W**5*h/5
        # Signed direction, contribution of a in v.
        B, C = r.get('W5 W4')
        lead = r.sub(r.coeff(top['v'], a=1, d=0), A=r.one, W=W-J, W1=2*J,
                     Y=-J*(B-C)/2, p=(B+C)/2)
        expected = gi*(B*((x/8-J/2)*W**3+(-3*J*x/2-r.one*23/4)*W**2
                          +(-3*x+11*J)*W)
                       +C*((x/8+J/2)*W**3+(3*J*x/4-r.one*11/4)*W**2)
                       -3*I*n*W**2/2)
        assert lead == expected
        print('Leading flow and both angular directions passed.')

    def slow(self):
        r, I = self.r, self.I
        A, W, H, Y, p, X, G, h = r.get('A W W1 Y p X G h')
        # Variables u2, uv, v2 stand for U^2, UV, V^2 respectively.
        tau = -I*h
        z, y, u2, uv, v2 = p*tau, Y*tau, G*tau*A**2, G*tau*A*W, G*tau*W**2
        M = G*tau*H+2*uv+3*y/4
        top = (4*u2*(u2+v2)+u2*z/2+5*uv*y/2-v2*z+
               (z*z+17*y*y)/16+X*(u2+v2+z)*y/4)
        full = (top+M*M-4*M*uv-M*z*X/4-2*M*y
                -5*u2/4-v2/4-y*X/16+r.one/16)
        f = r.sub(self.top['f'], a=r.one, d=r.z)
        assert not r.red(G**2*tau**2*f-full)
        # Top row at X=0 and its first three top derivatives, then set V=0.
        ring = fmpq_mpoly_ctx.get(['U', 'V', 'p', 'y'])
        U, V, p, y = ring.gens()
        flow = (-U*U-p/4, -U*V-3*y/4, U*p-V*y, U*y+V*p)
        z = 4*U*U*(U*U+V*V)+U*U*p/2+5*U*V*y/2-V*V*p+(p*p+17*y*y)/16
        def mons(m):
            for b in range(m//2+1):
                for c in range(m//2+1-b):
                    yield (m-2*b-2*c, 0, b, c)
        col = list(mons(10))
        rows = []
        for j in range(4):
            for a, _, b, c in mons(6-j):
                pol = (z*U**a*p**b*y**c).to_dict()
                rows.append([pol.get(k, 0) for k in col])
            z = sum(z.derivative(i)*t for i, t in enumerate(flow))
        assert len(rows) == 25 and len(col) == 21 and fmpq_mat(rows).rank() == 21
        print('Slow first-pair normalization passed. Weight ten at V=X=0 has rank 21 of 21.')

    def signed(self):
        r, J, I, e = self.r, self.J, self.I, self.E
        B, C, Bi, Ci, l, d, R, W, H = r.get('W5 W4 W3 W2 A1 A2 X W W1')
        r.rules[:0] = [B*Bi-1, C*Ci-1]
        weights = dict(A4=1, a=1, b=1, c=1, d=1)
        def terms(k, j):
            q = part(r, self.rows[k], weights, j)
            return r.sub(q, A=r.one, W=W-J, Y=-J*(B-C)/2, p=(B+C)/2,
                         G=B*C, Gi=Bi*Ci, X=r.n*(J*R*r.L**2-I),
                         a=B*C*l, b=-I*B*C*l, d=J*B**2*C*d, c=I*J*B**2*C*d)
        def lim(z):
            return r.sub(z, W=r.z, W1=2*J)
        assert terms('f', 0) == H**2+4
        s = r.red(J*lim(terms('f', 1))/4)
        for k in ('v', 'C43', 'C42'):
            assert not terms(k, 0)
        v = r.sub(terms('v', 1), W1=2*J)
        assert not r.coeff(v, W=0)
        assert r.coeff(v, W=1) == J*B*(-3*R*l+11*l-3*d-64*e)
        Kc = -4*R*l/5+12*l/5-64*e/15
        Kb = 12*R*l/5-9*l+136*e/5
        c = (-5*R*l*l+3*R*l*d-24*R*l*e+16*R*d*e
             +15*l*l-9*l*d-40*l*e+64*d*e-128*e*e)/30
        b = (20*R*l*l-12*R*l*d+96*R*l*e-64*R*d*e
             -65*l*l+59*l*d+240*l*e-12*d*d-440*d*e+192*e*e)/40
        for k, factor, K, z in [('C43', r.one, Kc, c), ('C42', r.n, Kb, b)]:
            lead = terms(k, 1)
            pol = r.sub(lead*factor, W1=2*J)
            assert not r.coeff(pol, W=0) and not r.coeff(pol, W=1)
            assert r.coeff(pol, W=2) == B**2*C*K
            rhs = r.red(factor*(lim(terms(k, 2))+s*lim(r.diff(lead, 'W1'))))
            assert rhs == B**3*C*z, r.red(rhs-B**3*C*z)
        assert b+3*c == -(l-4*d-8*e)*(5*l-3*d-40*e)/40
        # At m=1 the index-three part of C43 can contribute at this
        # order. When both pairs occur c changes by a constant times d^2/l.
        # The homogeneous b equation still determines R unless l,d are fixed.
        b1 = r.sub(b, A4=r.one)
        assert r.diff(b1, 'X').gcd(r.sub(b1, X=r.z)) == 1
        # Every certificate below is a nonzero polynomial over Q(R).
        for x, dz in [(4*d+8*e, -2*e), (3*d/5+8*e, -40*e/3)]:
            t = r.sub(c, A1=x)
            assert t and r.sub(t, A2=r.z)
            assert r.sub(t, A2=dz)
        t = r.sub(Kc*b-Kb*c, A2=(11*l-3*R*l-64*e)/3)
        assert t and r.sub(t, A1=r.z)
        assert t.resultant((11-3*R)*l-64*e, 'A1')
        assert t.degrees()[r.idx['A1']] == 3
        assert Kb.resultant((11-3*R)*l-64*e, 'A1')
        assert r.sub(Kb, A1=r.z)
        print('Signed expansions and exceptional-pivot eliminations passed.')


def main():
    z = Balance()
    z.slow()
    z.signed()
    print('PASS. Weighted identities and signed parameter checks.')

if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
