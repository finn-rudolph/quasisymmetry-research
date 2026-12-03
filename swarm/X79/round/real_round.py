"""All positive real angular frequencies, round Hessian, pure meridional shear."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import sys
from time import monotonic
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axis'))
from design import Poly,mon,compose,inverse_radius
from higher import setup
NAMES=['h','v','k','s','e']
PNAMES=['h','v','k','s','E']

class Laurent2:
    """A polynomial times separately tracked powers of the last two variables."""
    cast_poly=None;gens=None
    def __init__(self,f,s=0,e=0,extract=False):
        if f and extract:
            a,b=map(int,f.term_content().degrees()[-2:])
            f=f//unit(a,b) if a or b else f
            s+=a;e+=b
        self.f=f;self.s=s if f else 0;self.e=e if f else 0
    @classmethod
    def cast(cls,v):
        return v if isinstance(v,cls) else cls(cls.cast_poly(v),extract=True)
    def __bool__(self):return bool(self.f)
    def __neg__(self):return Laurent2(-self.f,self.s,self.e)
    def __add__(self,other):
        v=self.cast(other)
        if not self:return v
        if not v:return self
        s=min(self.s,v.s);e=min(self.e,v.e)
        n=self.f*unit(self.s-s,self.e-e)+v.f*unit(v.s-s,v.e-e)
        return Laurent2(n,s,e,extract=self.s==v.s or self.e==v.e)
    __radd__=__add__
    def __sub__(self,other):return self+(-self.cast(other))
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        v=self.cast(other)
        return Laurent2(self.f*v.f,self.s+v.s,self.e+v.e)
    __rmul__=__mul__
    def __truediv__(self,other):
        v=self.cast(other)
        assert v.f and v.f.is_constant()
        return Laurent2(self.f/v.f,self.s-v.s,self.e-v.e)
    def __rtruediv__(self,other):return self.cast(other)/self

@lru_cache(None)
def unit(s,e):
    a,b=Laurent2.gens
    return a**s*b**e

def run(n,cast,values):
    hh,vv,kk,s,e=values
    one=cast(1);zero=cast(0)
    Poly.scalar=staticmethod(cast);Poly.degree=n
    t=s-one
    g=t*e*e
    R=mon(1)+mon(1,1);Ri=inverse_radius()
    w=mon(Q(1,2),2)+mon(Q(1,2),0,2)
    w2=w
    A=mon(t/(2*s),0,1)
    Z=mon(one/(2*s))+mon((s+1)/(2*s),1)
    S,V=[[zero]*(n+1) for _ in range(2)]
    S[0]=-2*one
    rows=[]
    def strains(q,r):
        D=A.dy()+Z.dx()
        return q*D-2*r*A.dx(),-r*D+2*q*Z.dy(),r*r*A.dx()-q*r*D+q*q*Z.dy()
    for m in range(3,n+1):
        Poly.degree=m
        q,r=w.dx(),w.dy()
        T,U,N=strains(q,r)
        ax=(Ri*A*s-T*(t*e)+R*N.dx()*g).hom(m-2)
        ay=(Ri*Z*t-U*(t*e)+R*N.dy()*g).hom(m-2)
        A+=ay.int_y()+mon(ax.get((m-2,0),zero)/(m-1),m-1)
        Z+=(-A.dx()-N*g).hom(m-2).int_y()
        T,U,N=strains(q,r)
        closure=(T.dy()-U.dx()+Ri*U*s-N.dy()*(t*e)
                 +(Ri*Z.dx()-Ri*Ri*Z*(s+1))*(one/e)).hom(m-2)
        top=Poly()
        for (i,j),v in closure.items():top+=mon(-v/(2*(i+1)*(j+1)),i+1,j+1)
        wh=mon(-one/(2*e),m-1,1)+mon(-one*(m-1)/4,m-2,2)
        hc=wh.dx().dx()+wh.dy().dy()
        k=(m-2)//2
        pcol=mon(1) if m%2==0 else mon(2,1)
        for _ in range(k):pcol*=w2
        norm=(q*q+r*r)*g
        gs=(top.dx().dx()+top.dy().dy()-Ri*q+compose(S,w)*(1+norm)
            +compose(V,w)*(R*R-1-norm)).hom(m-2)
        def c(poly,j):return poly.get((m-2-j,j),zero)
        h,pr=hh,(vv if m==3 else kk)
        if m>=4:
            assert not c(pcol,1) and not c(hc,1)+(m-1)*(m-2)/(2*e)
            h=c(gs,1)*(2*e)/((m-1)*(m-2))
        if m>=5:
            pr=-(c(gs,2)+c(hc,2)*h)/c(pcol,2)
        (S if m%2==0 else V)[k]=pr
        gs+=hc*h+pcol*pr
        Z+=mon(h,m-1)
        top+=wh*h
        den=m*(m-1)
        top+=mon(-c(gs,0)/den,m)+mon(-c(gs,m-2)/den,0,m)
        w+=top
        if m>=4:assert not c(gs,1)
        if m>=5:assert not c(gs,2)
        rows.extend((m,j,c(gs,j)) for j in range(3,m-2))
    return w,A,Z,S,V,rows

def direct(n,values):
    w,A,Z,S,V,rows=run(n,Q,values)
    *_,s,e=values
    t=s-1;g=t*e*e
    R=mon(1)+mon(1,1);Ri=inverse_radius();q,r=w.dx(),w.dy()
    norm=g*(q*q+r*r);D=A.dy()+Z.dx()
    N=r*r*A.dx()-q*r*D+q*q*Z.dy()
    Bv=R*N*g-A
    raw=[A.dx()+Z.dy()+Ri*(A+Bv),Bv.dx()-Ri*Bv+Ri*A*t-(q*D-2*r*A.dx())*(t*e),
         Bv.dy()+Ri*Z*t-(-r*D+2*q*Z.dy())*(t*e)]
    assert all(not f.tr(n-2) for f in raw)
    gs=(q.dx()+r.dy()-Ri*q+compose(S,w)*(1+norm)+compose(V,w)*(R*R-1-norm)).tr(n-2)
    assert dict(gs)=={(m-2-j,j):v for m,j,v in rows if v}
    return rows

def universal(n,p=0):
    sample=list(map(Q,[2,-1,3,2,2]));qref=direct(n,sample)
    cast,gens=setup(NAMES,p)
    Laurent2.cast_poly=staticmethod(cast);Laurent2.gens=gens[-2:];unit.cache_clear()
    rr=run(n,Laurent2.cast,list(map(Laurent2.cast,gens)))[-1]
    ctx=nmod_mpoly_ctx.get(tuple(PNAMES),p) if p else fmpq_mpoly_ctx.get(tuple(PNAMES))
    output=[]
    def cast_point(c):return cast(c)
    point={i:int(x) for i,x in enumerate(sample)}
    for (m,j,f),(_,_,expected) in zip(rr,qref):
        if not f:continue
        assert f.f.subs(point)==cast_point(expected/(sample[-2]**f.s*sample[-1]**f.e))
        dic={}
        for a,c in f.f.terms():
            ex=list(map(int,a));assert (ex[-1]+f.e-j)%2==0
            ex[-1]//=2;dic[tuple(ex)]=c
        out=ctx.from_dict(dic);output.append((m,j,out))
        print('degree',m,'row',j,'terms',len(out),'degrees',list(map(int,out.degrees())),
              'unit shifts',f.s,f.e,flush=True)
    print('direct original strain and GS checks at rational witness PASS',flush=True)
    return ctx,output
def primitive(ctx,rows):
    h,v,k,s,E=ctx.gens()
    output=[]
    for m,j,f in rows:
        for unit0 in (s,E,s-1):
            while f:
                q,r=divmod(f,unit0)
                if r:break
                f=q
        if f:output.append((m,j,f))
    return output

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8);ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--equations',action='store_true');a=ap.parse_args()
    ctx,rows=universal(a.n,a.prime)
    if a.equations:
        for m,j,f in rows:print('F',m,j,f,flush=True)
