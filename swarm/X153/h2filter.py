"""Quadratic spectral projection on d=Pi=0 at H2."""
from hnormal import *
from copy import copy
class Filter(Normal):
 def at_zero(self,k=2,full=True):
    self.prepare(2,k,full)
    self.wt.pop('K')
    self.field={j:f.subs({'d':0,'K':0,'Pi':0}) for j,f in self.field.items() if j!='K'}
    self.R=self.R.subs({'d':0,'K':0,'Pi':0})
    self.cols=[nm for nm in self.cols if nm!='K']
    g=self.g
    assert self.parts(self.R)[1].derivative(self.idx['a'])==-45*self.one/2
    # implicit function expansion
    def tr(h):return self.cut(self.red(h),k)
    A=g['a']+2*self.R/45
    def put(f,h):
        t=self.zero
        for m,b in self.parts(f,dict(a=1)).items():
            if m:b=b//(g['a']**m)
            for _ in range(m):b=tr(b*h)
            t+=b
        return tr(t)
    h=self.zero
    for _ in range(k):h=put(A,h)
    assert not put(self.R,h)
    self.sol=h
    fields={j:put(f,h) for j,f in self.field.items()}
    da=fields.pop('a')
    self.field=fields
    self.R=tr(da-self.D(h))
    assert min(self.parts(self.R))>=2
 def polynomial(self,N=17):
    arr=[f.subs({'y':1}).to_dict() for f in self.iterate(N)]
    m=set().union(*(x.keys() for x in arr))
    M=sp.Matrix([[sp.Rational(int(c.p),int(c.q)) if c else 0 for c in [t.get(w) for w in m]] for t in arr])
    Q=M.T.nullspace()
    print('matrix',M.shape,'rank',M.rows-len(Q),flush=True)
    if not Q:raise SystemExit(3)
    z=sp.Symbol("z")
    p=sp.factor(sum(c*z**i for i,c in enumerate(Q[0])))
    print('minimal',p,flush=True)
    return sp.Poly(p,z)
def run(N=17):
 q=Filter()
 q.at_zero()
 print('sizes',len(q.R),len(q.sol),flush=True)
 P=q.polynomial(N)
 q=Filter();q.at_zero(3,False)
 fs=list(q.iterate(P.degree()+3))
 g=q.g
 u,v,H,b,s=sp.symbols('u v H b s')
 for i in range(4):
    f=sum((fs[i+j]*fmpq(int(c.p),int(c.q)) for j,c in enumerate(reversed(P.all_coeffs()))),q.zero)
    assert min(q.parts(f),default=3)>=3
    poly=sp.factor(expr(q,f.subs(dict(y=1)),{'J':sp.I,'b':v-s}))
    print(i,poly,flush=True)
    for pt in [dict(u=1,v=0,H=sp.Rational(129,220)),dict(u=1,s=0,H=-sp.Rational(43,99))]:
        p=poly.subs({sp.Symbol(j):h for j,h in pt.items()})
        ans=sp.rem(p,s*s-sp.Rational(47,35),s) if 'v' in pt else sp.rem(p,v*v-sp.Rational(47,20),v)
        print(' value',sp.factor(ans),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
