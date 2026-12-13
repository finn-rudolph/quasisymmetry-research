"""Exact single-pole pullback for affine torsion and linear tilt."""
from top_inf import load
from swarm.X87.boozer import AxisRing
from zero_norm import coeff,sy
from flint import fmpq
from jet import group
from sympy import Rational as rat
a,u,i,B,E,h,H,C,F=sy.symbols("a U i B E h H C F")
def rows(src=None,tags=("Q","C","M")):
    if src is None:src=load(0)
    rg,raw=src
    r=AxisRing(["z","h","hi","l","li","U","Ui","e","a","i","B","E","C","H","F4"])
    g=r.g
    z,L,Li,h,hi,u,ui,s,b,i,B,E,C,H,F4=(g[j] for j in "z l li h hi U Ui e a i B E C H F4".split())
    r.rules=[z*z-hi+1,h*hi-1,L*Li-1,u*ui-1,s*s-1]
    y=fmpq(5,583); d=8+80*y
    dn=L*(1+(b-1)*u*h)
    r.derivatives.update(z=hi*dn,h=-2*z*h*dn,hi=2*z*hi*dn)
    assert not any(r.D(f) for f in r.rules)
    X=L*z*(1+u*h)
    P=L*z*(2+b*u*h)
    T=s*L*(2-b*u/2+b*u*h)
    n=s*u*L**3/y
    # K=k^2, ki²=y h/l²
    K=L**2*hi/y
    Q0=y**2*(1+(b-4)*u)*ui**2
    def reduceL(p):
        y0=group(r,r.red(p),l=1,li=-1)
        assert min(y0,default=0)>=0
        return r.red(sum((q.subs(dict(l=1,li=1))*L**(e%4)*Q0**(e//4) for e,q in y0.items()),r.zero))
    assert r.red(r.D(K)-2*(P-X)*K)==0
    assert not reduceL(r.D(X)-(X**2+n**2*(1-y**2*h**2*Li**4)+2*n*T*y*h*Li**2))
    sub=dict(g)
    sub.update(nu=n,ni=s*ui*Li**3*y,x=X,I2=s*L*i,b20=B,b02=B+E,b11=r.zero,pp=2-2*B+2*E-d,c12=C,
               c30=C+2*E**2-fmpq(6817602,2039334)*E+H/3+fmpq(7244253,2039334),
               c03=g["c21"],j2=n*H,I4=s*L*F4)
    for j in range(6):
        sub[f'P{j}']=P
        sub[f'T{j}']=T
        P=r.D(P)
        T=r.D(T)
    out={}
    for tag in tags:
        f=raw[tag]
        p=r.zero
        for j,x in group(rg,f,k=1,ki=-1).items():
            assert not j%2
            v=x.subs(dict(k=1,ki=1))
            assert all(e<=0 or name in sub for name,e in zip(rg.names,v.degrees()))
            q=v.compose(*[sub.get(key,r.zero) for key in rg.names],ctx=r.ctx)
            p+=r.red(q*((L**2*hi/y)**(j//2) if j>=0 else (y*Li**2*h)**(-j//2)))
        p=r.red(p)
        print(tag,len(p),"lambda powers",[(k,len(w)) for k,w in group(r,p,l=1,li=-1).items()],flush=True)
        ex=min(group(r,p,l=1,li=-1))
        shift=(ex//4)*4
        p=reduceL(p*(Li**shift if shift>=0 else L**(-shift)))
        print(" reduced",tag,len(p),[(k,len(w)) for k,w in group(r,p,l=1,li=-1).items()],flush=True)
        # z is w in (L2). Extract the even part after w^2 = hi-1.
        assert p.degrees()[r.idx["z"]]<=1
        p=p.subs(dict(z=0))
        assert len(group(r,p,l=1))==1
        assert len(group(r,p,e=1))==1
        assert len(group(r,p,c21=1))==1 and p.degrees()[r.idx["c21"]]<=0
        for j,v0 in group(r,p,h=1,hi=-1).items():
            val=coeff(r,v0,dict(h=1,hi=1,l=1,li=1,Ui=1/sy.Symbol('U'),e=1))
            if val:out[tag,j]=val
    return out
if __name__=='__main__':
    for k,v0 in rows().items():print(k,len(str(v0)),str(v0)[:600],flush=True)
