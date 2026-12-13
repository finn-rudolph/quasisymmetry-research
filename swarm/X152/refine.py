"""Refine the logarithmic poles. See poles.md. No saved input needed."""
from functools import lru_cache
from itertools import permutations
from flint import fmpq as Q
from meridian import Meridian
from edge import Edge


@lru_cache(None)
def leading():
    e = Edge()
    e.setup(False)
    f = dict(Q2=e.H0(e.first), C32=e.H0(e.res['C32']))
    for k, q in e.rem.items():
        f[k] = q.derivative(e.idx['H'])
    return e, f


class Study(Meridian):
    def __init__(self, R, g, depth=1):
        super().__init__('E J T Z D U V W X Y S P a b c d a3 b3 c3 d3 ' +
                         ' '.join(q+str(i) for i in range(1,10) for q in 'PT'))
        e, rows = leading()
        for s in e.g.keys()-self.g.keys():
            assert all(q.degrees()[e.idx[s]] <= 0 for q in rows.values())
        self.rows = {k:q.compose(*(self.g.get(s, self.z) for s in e.g)) for k, q in rows.items()}
        self.r, self.m = R, g
        (self.E, self.J, self.T, self.Z, self.delta, self.U, self.V,
         self.W, self.X, self.Y) = self.get('E J T Z D U V W X Y')
        self.rules[:0] = [self.E**(depth+1), self.J**2+1]
        if g is not None:
            self.rules.append(self.T**(1 if not g else 2)-g)
        self.base()

    def base(self):
        R, J, n, T, r = self.r, self.J, self.n, self.T, self.m
        self.B = dict(b20=self.g['b02']+R-Q(1,2)+(4*R-1)*T**2+J*self.g['b11'],
                      P=J*n*R, Z=2*J*self.h*T/(2-R), a=self.z, c=self.z)
        if r is not None:
            self.B.update(b11=self.z, b20=self.g['b02']+R-Q(1,2)+(4*R-1)*T**2, c21=self.z)
        if R == Q(2,3):
            self.B.update(c=J*n*n*T*(T*T+1)/3)
        for i in range(1,10):
            self.B['T'+str(i)] = T*(J*n*R)**i
        assert not self.sub(self.rows['C32'], **self.B)
        assert not self.sub(self.rows['Q2'], **self.B)
        if R < 0:
            # At R=-1, just the two lower rows are used. The pairs
            # enter them no earlier than exponent one in 1/k.
            self.F3 = self.z
            self.rows = {k:self.rows[k] for k in ('Q2','C32')}
            return
        v = self.sub(self.rows['Q3'], **self.B)
        assert self.diff(v, 'c30') == 12*n*n
        self.B['c30'] = self.red(self.g['c30']-v*self.h**2/12)
        self.F3 = -5*self.sub(self.rows['C43'], **self.B)/3
        assert not self.sub(self.rows['C42'], **self.B)+self.red(9*J*self.F3/5)
        print('c30-c12',self.B['c30']-self.g['c12'],'c3',self.F3)

    def linear(self):
        J, T, d, U, V, W, X, Y, E = self.get('J T D U V W X Y E')
        n, R = self.n, self.r
        p = J*n*R
        B = dict(self.B)
        B.update(T=T+(V-U*T)*E, P=p*(1-d*U*E), Z=B['Z']+J*self.h*W*E,
                 a=E*J*n*X, c=B['c']*(1-3*U*E)+E*J*n**2*Y)
        for i in range(1,10):
            B['T'+str(i)] = p**i*(T+E*((1-d)**i*V-U*T))
        out = {}
        for k,q in self.rows.items():
            v = self.sub(q, **B)
            if k == 'Q2':
                v += n**2*R**2*d*d*U*E
            if k in ('C43','C42'):
                v = self.red(v+(3 if k=='C43' else 9*J)*self.F3*(1-4*U*E)/5)
            assert not self.coeff(v,E=0)
            out[k] = self.coeff(v,E=1)
        out['Ric'] = self.red(-W*(2-R-d*R)+p*d*U*self.B['Z']+2*(V-T*U))
        return out

    def det(self, rows, cols):
        ans = self.z
        for perm in permutations(range(len(cols))):
            t = (-1)**sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
            for i,j in enumerate(perm):
                t = self.red(t*self.diff(rows[i],cols[j]))
            ans += t
        return self.red(ans)


def test(R,g):
    print('R, t^2',R,g,flush=True)
    z = Study(R,g)
    F = z.linear()
    basic = ['Ric','Q2','C32']
    a = z.det([F[k] for k in basic], ['U','V','W'])
    assert a
    print('Indicial',a.factor())
    if R == Q(7,16):
        b = z.det([F[k] for k in ['Ric','Q2','Q3']], ['U','V','W'])
        assert b.subs(dict(D=Q(9,7)))
        print('Second indicial',b.factor())
    for d,s in ((2-Q(1)/R,'X'),(3-Q(2)/R,'Y')):
        if not 0 < d < 1 or not g:
            continue
        keys = ['Q2','C32','Q3','C43' if g == Q(-1,6) else 'Ric']
        q = z.det([F[k].subs({'D':d}) for k in keys],['U','V','W',s])
        assert q and len(q)==1
        print(s,d,keys,q)


def quadratic():
    r = Study(Q(3,4),0,2)
    J, T, U, V, W, X, Y, E = r.get('J T U V W X Y E')
    R, n, h = r.r, r.n, r.h
    p = J*n*R
    # Here Y denotes the first spin term. First order has c=Jn^2 Y/4.
    B = dict(r.B)
    B.update(T=Y*E+V*E**2, P=p*(1-Q(2,3)*U*E**2), Z=J*h*(2*Y*E+W*E**2),
             a=E**2*J*n*X, c=J*n**2*E*Y/4)
    for i in range(1,10):
        B['T'+str(i)] = p**i*(Q(2,3)**i*Y*E+Q(1,3)**i*V*E**2)
    out = {}
    for k,q in r.rows.items():
        v = r.sub(q, **B)
        if k == 'Q2':
            v += n**2*R**2*Q(4,9)*U*E**2
        if k in ('C43','C42'):
            v = r.red(v+(3 if k=='C43' else 9*J)*r.F3*(1-4*U*E**2)/5)
        assert not r.coeff(v,E=0) and not r.coeff(v,E=1)
        out[k] = r.coeff(v,E=2)
    assert out['Q2'] == -5*n**2*(U+X-2*Y**2)/4
    assert r.sub(out['Q3'],U=2*Y**2-X) == -35*X*n**2/16
    assert r.sub(out['C43'],U=2*Y**2,X=r.z) == -J*n**3*Y**2/10
    print('R=3/4 slow spin, quadratic obstruction passed.')


if __name__ == '__main__':
    try:
        for R,g in ((Q(2,3),-1),(Q(2,3),Q(-1,6)),(Q(3,4),Q(-11,8)),
                    (Q(3,4),0),(Q(7,16),Q(1,32)),(-1,Q(13,2)),(1,None)):
            test(R,g)
        quadratic()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
