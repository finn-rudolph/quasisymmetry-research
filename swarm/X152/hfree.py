"""The resonances for all-logarithmic poles with a first pair."""
from logharm import Harm, Q, Meridian
from full import build

class Log(Harm):
    def __init__(self,data,depth=2,fix=None,half=False):
        Meridian.__init__(self,'g J U V X W I F E R Z C A B D T a3 b3 c3 d3 ig h0 u2 v2 x2')
        g,J,W,I,F,E,C,L,d,gi=self.get('g J W I F E C D h0 ig')
        self.depth=depth
        self.first=True
        self.rules[:0]=[J**2+1]
        self.stride=2 if half else 1
        if fix is None:self.rules.insert(0,g*gi-1)
        else:g=fix*self.one;gi=self.one/fix
        self.F,self.g0,self.J,self.E,self.G=F,g,J,E,gi
        self.hcoef=(Q(0),Q(0))
        self.Z=self.z
        self.Delta=Delta=-self.one/2-3*g
        D=2+4*Delta-d
        self.L0=L
        self.A=self.red(2*g*((2*g+1)*L-2*D-9*g-1))
        self.B=self.red(-g*((2*g-1)*D+6*g*g-4*g)/2)
        pp=self.red(-(6*(2*g-1)*(g+1)*L+(45*g+9)*D+106*g*g-34*g+4-36*(g+1)*W)/18)
        b02=self.red((D-pp)/2)
        b20=self.red(b02-Delta)
        C0=self.red((58*g*g+8*g+1)/6)
        self.params=dict(pp=pp,b02=b02,b20=b20,c12=C,c30=self.red(C+C0),I2=W,I4=I,b11=self.z,c21=self.z)
        self.scaled=dict(Q=2,C=3,M=2,N=4)
        init=[self.one]+([self.z] if half else [])
        self.X=init+[2*self.one]
        self.U=init+[-L]
        self.V=init+[2-2*L]
        self.pivots={}
        self.sources(*data)
    def append(self,x=None,u=None,v=None):
        for a,z,s in zip((self.X,self.U,self.V),(x,u,v),'XUV'):
            a.append(self.g[s] if z is None else z)
        return {k:v for k,v in self.evaluate(len(self.U)-1).items() if k not in 'HZ'}
    def subst(self,f,**kw):
        for a in (self.X,self.U,self.V):
            a[-1]=self.sub(a[-1],**kw)
        return {k:self.sub(v,**kw) for k,v in f.items()}
    def inv(self,v):
        assert v and v.is_constant(),v
        return self.one//v


def go():
    src=build()
    a=Log(src)
    for i in [0,1]:
        f=a.evaluate(i)
        assert all(not v for k,v in f.items() if k not in 'HZ')
    f=a.append()
    g,h0=a.g0,a.g['h0']
    q,c=[a.diff(f[k],'X') for k in 'QC']
    print('X pivots',q,c)
    assert q==2*g*(1-8*g-h0)/3 and c==g*g*(7-38*g-6*h0)/4
    print('leading coefficients through one verified')
    t=Log(src,2,Q(-1))
    p=t.subst(t.append(),h0=Q(26,3)*t.one)
    W,L=t.get('W D')
    rel=t.red(-t.J*p['N']+(2*p['M']+127*p['Q']-56*p['C'])/15)
    print('resonant quadratic',rel)
    assert t.diff(rel,'D')==(124*L+44*W-164)/15
    assert all(not t.diff(rel,s) for s in ('U','V','X','E','I'))
    assert [t.diff(p[k],s) for k in 'QC' for s in 'UVX']==[
        t.one*u for u in [Q(8,3),Q(4,3),Q(-2,9),-11,Q(-11,2),Q(-7,4)]]
    # Verify C at the next order. No N is required.
    del t.maps['N']
    t.subst(p,X=t.g['x2'],U=t.g['u2'],V=t.g['v2'])
    f=t.append()
    pivot=t.diff(f['C'],'U')+t.diff(f['C'],'V')
    assert pivot and pivot.is_constant()
    print('C3 on same U3,V3',pivot)

    a=Log(src,3,Q(-1,4),True)
    f=a.append()
    f=a.subst(f,X=a.z,U=a.one)
    assert f['M']==Q(15,32)*(a.g['V']-4)
    assert not any(a.subst(f,V=4*a.one).values())
    a.append(*a.get('x2 u2 v2'))
    h=a.append()
    for k,s in [('R','X'),('Q','U'),('C','V')]:
        p=a.solve(h[k],s)
        h=a.subst(h,**{s:p})
    print('5/2 X,U,V',a.X[-1],a.U[-1],a.V[-1])
    for k,v in h.items():
        if v:print('5/2 condition',k,v.factor())
    a.hcoef=(-1,0)
    z=a.evaluate(5)['H']
    w,d,L=a.get('W h0 D')
    assert h['M']==-Q(9,32)*(12*w+10*L-7*d-2)
    rem=a.red(z-Q(8,15)*h['M'])
    assert rem==(37*d-119)/20
    print('G+K at 5/2 after M',rem)

if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
