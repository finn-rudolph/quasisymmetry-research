"""Exact lower-flow and pole identities. See rates.md."""
from meridian import Meridian
from check import pair_power


def build():
    r = Meridian('Y Gi G p X A W A1 A2 A3 A4 A5 W1 W2 W3 W4 W5 a b c d')
    y, gi, G, p, x, A, W, n, k, L, I = r.get('Y Gi G p X A W n k L I2')
    r.rules += [p*p+y*y-G, G*gi-1]
    r.sigma = -x*r.h
    r.tau = y+I-n*L**2
    r.d.update(k=k*(p-x), L=-L*(p-x), X=x*x+n*n*(1-L**4)+2*n*L**2*y,
               G=2*A*G, Gi=-2*A*gi, p=A*p-W*y, Y=A*y+W*p)
    for v in 'AW':
        for j in range(5):
            r.d[v+str(j) if j else v] = r.g[v+str(j+1)]
        r.block.append(v+'5')
    r.p.update(c03=0)
    for j, a, b in [(1, 'a', 'b'), (2, 'c', 'd')]:
        ca, si = pair_power(r.x, r.y, j, r.one, r.z)
        r.osc[j] = ca*r.g[a]+si*r.g[b]
        r.d[a], r.d[b] = -j*n*r.g[b], j*n*r.g[a]
    F = r.compute(2)['Q2']
    assert r.diff(F, 'A1') == 8*G/3 and not r.diff(F, 'W1')
    r.d['A'] = r.red(r.g['A1']-3*gi*F/8)
    rows = r.compute(3)
    assert not rows['Q2']
    c = rows['C32']
    assert r.diff(c, 'W2') == -G
    r.d['W1'] = r.red(r.g['W2']+gi*c)
    rows = r.compute(3)
    assert not rows['Q2'] and not rows['C32']
    q = rows['Q3']
    assert q.degrees()[r.idx['W1']] == 2 and r.coeff(q, W1=2) == 4*G*L**2
    print('DA and D^2 W pivots 8G/3 and -G. Q3 has W1^2 coefficient 4G/k^2.')
    return r, q


class End:
    def __init__(self):
        r, q = build()
        self.r = r
        A, W, H, y, p, n, L, G, x = r.get('A W W1 Y p n L G X')
        self.q = r.red(q*r.k**2*r.g['Gi']/4)
        self.v = r.red((r.D(q)+6*A*q)*r.k**2*r.g['Gi']/4)
        # These unused higher-jet names serve as J, epsilon and test symbols.
        J, E, B, C = r.get('A5 A4 A3 A2')
        for f in (self.q, self.v, r.d['A'], r.d['W1']):
            assert all(f.degrees()[r.idx[s]] <= 0 for s in
                       'A1 A2 A3 A4 A5 W2 W3 W4 W5'.split())
        self.J, self.E, self.A, self.H, self.W = J, E, A, H, W
        self.x, self.p, self.y = x, p, y
        self.Q, self.R = p+J*y, p-J*y
        r.rules.insert(0, J*J+1)
        self.Qi = r.red(self.R*r.g['Gi'])
        assert r.red(self.Q*self.Qi) == 1
        # Degree bounds, before truncation.
        a = self.scale(self.q, 4)
        v = self.scale(self.v, 4)
        da = self.scale(r.d['A'], 2)
        dh = self.scale(r.d['W1'], 3)
        assert r.coeff(a, A4=0) == H**2+4
        assert r.coeff(da, A4=0) == -2
        assert r.coeff(dh, A4=0) == -4*H
        assert r.coeff(v, A4=0, W=4, W1=0) == p
        # yvar = W/A+J, B = p+JY, C = p-JY.
        v0 = r.sub(r.coeff(v, A4=0), W=W-J, W1=2*J)
        v0 = r.sub(v0, Y=-J*(B-C)/2, p=(B+C)/2)
        left = B*(W**4/2-6*J*W**3+2*W**2-64*J*W-r.g['Gi']*W**2*r.k**2/2)
        right = C*(W**4/2+2*J*W**3+10*W**2)
        const = W**2*(-24*x-16*W*L**2*n+28*J*L**2*n)
        assert v0 == left+right+const
        print('Weight-four equation and the two signed leading polynomials passed.')
        r.rules.insert(0, E**2)
        self.f, self.g, self.da, self.dh = (r.red(t) for t in (a, v, da, dh))
        self.diff = {k: self.scale(val, 1) for k, val in r.d.items() if k[0] not in ('A', 'W')}
        self.diff['A4'] = -E*self.da
        self.w, self.s = -J, 2*J

    def scale(self, p, w):
        # e^w times the row after A=1/e, W=wvar/e, W1=svar/e^2.
        r = self.r
        terms = {}
        for m, c in p.to_dict().items():
            t = list(m)
            assert not t[r.idx['A4']]
            d = w-t[r.idx['A']]-t[r.idx['W']]-2*t[r.idx['W1']]
            assert d >= 0
            t[r.idx['A4']] = d
            t[r.idx['A']] = 0
            assert tuple(t) not in terms
            terms[tuple(t)] = c
        return r.R.from_dict(terms)

    def sub(self, p):
        return self.r.sub(p, W=self.w, W1=self.s)

    def D(self, p):
        r = self.r
        return self.sub(r.red(sum((r.diff(p, k)*q for k, q in self.diff.items()), r.z)))

    def correction(self):
        r, J, E, W, H = self.r, self.J, self.E, self.W, self.H

        def linear(p):
            return r.coeff(self.sub(p), A4=1)

        assert self.sub(r.diff(r.coeff(self.f, A4=0), 'W1')) == 4*J
        assert self.sub(r.diff(r.coeff(self.g, A4=0), 'W')) == r.red(-64*J*self.Q)
        s = r.red(J*linear(self.f)/4)
        self.s += s*E
        w = r.red(-J*self.Qi*linear(self.g)/64)
        self.w += w*E
        assert not linear(self.f) and not linear(self.g)
        ds = linear(self.dh-2*H*self.da-self.D(self.s))
        dw = linear(H-W*self.da-self.D(self.w))
        assert not ds
        assert dw == r.red(3*J*self.Q/16)
        print('At the only possible limiting direction, first variation gives 3J(p+JY)/16.')


def main():
    End().correction()
    print('PASS. No transcendental angular or radial rates over the lower state and clock.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
