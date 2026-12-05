"""Angular equations after a regular alternative normal solve, retaining co-varying rates."""
from affine_graph import Scalars,tables,graph,sym,raw
from covectors import covectors
from half_probe import config
from functools import lru_cache
import sympy as s
import sys


@lru_cache(None)
def radial(engine):
    sc=Scalars({"kap":0,"rho":0})
    keys=("W30","W31","H30")
    t=tables(engine,2,sc,keys)
    _,ser,out=graph(t,sc,2,("W30","W31"))
    r,h,c,d=s.symbols("r h c d")
    D2=4*h*r+h+r
    f=s.factor(D2*sym(out[2]["H30"]))
    assert not ({c,d} & f.free_symbols)
    # q frozen -> E=tD: the scaled acceleration must be shifted by lambda U.
    U,V=(1+r)/16,(1+h)/16
    z1=sym(ser[1][1])
    eu=z1-2*U
    # The position equations are exchanged by the leading normal graph on the
    # unforced K0=0 first displacement. Check the actual d-jet before using it.
    ch=raw(engine,2,keys)[0]
    w=ch.jets["d2"]
    from axial_free import expr
    at=dict.fromkeys(ch.r.small,0)
    def coefficient(i):
        return s.sympify(expr(ch,w.derivative(i).subs(at))).subs({s.Symbol("L"):1,s.Symbol("U"):U,s.Symbol("V"):V})
    w1=s.factor(coefficient("z")*z1+coefficient("n")*sym(ser[0][1])+coefficient("A"))
    ev=w1-2*V
    assert s.factor(z1.xreplace({r:h,h:r})-w1)==0
    return f,16*eu,16*ev


def reduction(engine,family,extra=None):
    sub,pivots,clock=config(family)
    sub.update({"kap":0,"rho":0})
    if extra:sub.update(extra)
    assert clock==2
    nonrad=("H41","H42","DW30","DW31","DH41","DH42")
    keys=tuple(dict.fromkeys((*pivots,"W30","W31","H30",*nonrad)))
    sc=Scalars(sub)
    t=tables(engine,3,sc,keys)
    _,ser,R=graph(t,sc,3,pivots)
    assert all(not v.n for v in R[1].values())
    cov=covectors(engine)
    r,h,c,d,o=s.symbols("r h c d o")
    U,V=(1+r)/16,(1+h)/16
    D2=4*h*r+h+r
    vals={s.Symbol(k):v for k,v in sc.sym.items()}
    def point(v):return s.factor(v.xreplace(vals))
    f,dr,dh=radial(engine)
    def terms(k,degree):return sym(R[degree].get(k,sc.Z))
    w3,b3=terms("W30",3),terms("W31",3)
    w2,b2=terms("W30",2),terms("W31",2)
    a,b=cov["H30"]
    r3=s.factor(point(D2)*terms("H30",3)-point(s.cancel(D2*a))*w3-point(s.cancel(D2*b))*b3)
    r2=s.factor(point(D2)*terms("H30",2)-point(s.cancel(D2*a))*w2-point(s.cancel(D2*b))*b2)
    assert s.factor(r2-point(f))==0
    ans={"H2":r2, "D_H2":s.factor(point(f.diff(r)*dr+f.diff(h)*dh)+point(U)*r3.diff(c)+point(V)*r3.diff(d))}
    for k in nonrad:
        a,b=[point(s.cancel(p)) for p in cov[k]]
        assert not s.factor(terms(k,2)-a*w2-b*b2),k
        ans[k]=s.factor(terms(k,3)-a*w3-b*b3)
    return ans


def profile(p):
    eta,chi,b,og,hf,l,lf,mg=s.symbols("eta chi beta omG hF lGG lFF mGGG")
    n=p.as_numer_denom()[0]
    simple=s.expand(n.subs({og:0,l:0,lf:eta,b:1,mg:chi},simultaneous=True))
    assert s.expand(n-simple.subs({eta:lf+hf*(l+og**2),chi:b*(og**3+3*og*l+mg)}))==0,(len(str(n)),n)
    return s.factor(simple)


def main(args):
    engine,family=args[:2]
    extra=dict(x.split("=",1) for x in args[2:])
    ans=reduction(engine,family,extra)
    c,d=s.symbols("c d")
    polys=[]
    for k,v in ans.items():
        p=profile(v)
        coeffs=[s.factor(w) for w in s.Poly(p,c,d).coeffs()]
        print(k,"position coefficients",coeffs,flush=True)
        polys.extend(coeffs)
    print("complete")


if __name__=="__main__":
    main(sys.argv[1:])
