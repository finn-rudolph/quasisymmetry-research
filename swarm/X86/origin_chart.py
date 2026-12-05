"""The two regular normalized equations over r=h=0 and their residual angular system."""
from affine_graph import Scalars,tables,sym
from covectors import covectors
from functools import lru_cache
import sympy as sp
import sys


def main(engine):
    s=Scalars({"r":0,"h":0,"kap":0,"rho":0})
    keys=("H30","W30","W31","J","H41","H42","DW30","DW31","DH41","DH42")
    t=tables(engine,4,s,keys)
    cov=covectors(engine)
    zero={sp.Symbol("r"):0,sp.Symbol("h"):0}
    for k in ("H41","H42","DW30","DW31","DH41","DH42"):
        a,b=(s.from_expr(p.subs(zero)) for p in cov[k])
        t[k]={i:t[k].get(i,s.Z)-a*t["W30"].get(i,s.Z)-b*t["W31"].get(i,s.Z)
              for i in set(t[k])|set(t["W30"])|set(t["W31"])}
        assert all(not v.n for i,v in t[k].items() if sum(i)<2)
    H,W="H30","H41"
    n=[s.Z]*5;z=[s.Z]*5
    def at(k,p):return t[k].get(p,s.Z)
    hn=at(H,(1,0,0));hz=at(H,(0,1,0))
    z[1]=s.from_expr(sp.Rational(19,32));n[1]=-(at(H,(0,0,1))+hz*z[1])/hn
    Z=sp.Symbol("Z")
    nf=-sym(at(H,(0,0,1))/hn)-Z*sym(hz/hn)
    for k in ("H41","H42"):
        pol=sp.factor(sum((sym(v)*nf**i*Z**j for (i,j,a),v in t[k].items() if i+j+a==2),sp.S.Zero))
        print(k,"projected quadratic",pol,flush=True)
    dn=sum((t[W][i,j,a]*s.from_expr(i)*n[1]**(i-1)*z[1]**j for i,j,a in t[W] if i and i+j+a==2),s.Z)
    dz=sum((t[W][i,j,a]*s.from_expr(j)*n[1]**i*z[1]**(j-1) for i,j,a in t[W] if j and i+j+a==2),s.Z)
    det=hn*dz-hz*dn;assert det.n
    print("radial pivot",sym(hn),"projected H41 acceleration pivot",sym(det/hn),flush=True)
    def evaluate(k,order):
        @lru_cache(None)
        def mon(i,j,d):
            if d<0:return s.Z
            if not i+j:return s.O if not d else s.Z
            if i:return sum((n[u]*mon(i-1,j,d-u) for u in range(1,d+1) if n[u].n),s.Z)
            return sum((z[u]*mon(0,j-1,d-u) for u in range(1,d+1) if z[u].n),s.Z)
        return sum((v*mon(i,j,order-a) for (i,j,a),v in t[k].items() if i+j+a<=order and v.n),s.Z)
    assert not evaluate(H,1).n and not evaluate(W,2).n
    for j in (2,3):
        a,b=evaluate(H,j),evaluate(W,j+1)
        n[j]=(hz*b-dz*a)/det;z[j]=(dn*a-hn*b)/det
        assert not evaluate(H,j).n and not evaluate(W,j+1).n
    c,d,hf,b,g,l,lf,mg,eta,chi=sp.symbols("c d hF beta omG lGG lFF mGGG eta chi")
    for k in keys:
        if k in (H,W):continue
        j=2 if k in ("W30","W31","J") else 3
        assert all(not evaluate(k,i).n for i in range(1,j))
        v=sym(evaluate(k,j)).as_numer_denom()[0]
        simp=sp.expand(v.subs({g:0,l:0,lf:eta,b:1,mg:chi},simultaneous=True))
        assert sp.expand(simp.subs({eta:lf+hf*(g**2+l),chi:b*(g**3+3*g*l+mg)})-v)==0,k
        print(k,"position coefficients",[sp.factor(v) for v in sp.Poly(simp,c,d).coeffs()],flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
