"""Exact restrictions and exclusions for slow boundary decay, hF=0."""
from fractions import Fraction as F
import sympy as s
from alt1_zero_slow import rows_and_limits
from curvature_pole import at_limits
from weight_regions import face
from alt1_zero_faces import check_log_factors


def top(C,groups,at,vertices,rays=()):
    r,q=s.symbols("r q")
    keys=face({e:(e[0],-e[1]-e[2],e[3]) for e in groups},at,vertices,rays)
    return at_limits(C,{e:groups[e] for e in keys},-r,q)


def main():
    lo=(F(1,4),F(1,2)); hi=(1,-1)
    C,rows,_=rows_and_limits(0)
    check_log_factors(C,rows)
    r,q,R,om=s.symbols("r q R omF")
    X,L,Z=s.symbols("X L Z",nonzero=True)
    hFFF,hFFFF=s.symbols("hFFF hFFFF")
    h,j=[top(C,rows[n],lo,[lo]) for n in ("H","J")]
    assert s.expand(h+hFFF/6)==s.expand(j.subs(hFFF,0)+hFFFF/24)==0
    print("hFFF=hFFFF=0, including the endpoint",flush=True)
    for n in ("W","P"):
        f=top(C,rows[n],(1,-1),[lo],[(1,-2)])
        print("strictly r>1/4,",n,f,flush=True)
    C,rows,fixed=rows_and_limits(4)
    check_log_factors(C,rows)
    print("fixed",fixed,flush=True)
    mffg,lfg,og=s.symbols("mFFG lFG omG")
    N=top(C,rows["N"],(1,-1),[(F(1,3),F(1,3))],[(1,-2)])
    assert s.expand(N-4*(mffg+(4*om-10)*lfg+(2*om**2-8*om+6)*og))==0
    print("r>1/3, constant of N:",N,flush=True)
    eq=[top(C,rows[n],(F(1,2),0),[lo,hi]) for n in ("C","H","J")]
    # At x=o(k^-r), Z is zero also. The term containing L^2*r cannot vanish.
    assert s.simplify(eq[0].subs({X:0,Z:0})+L**2*r/2)==0
    sub={Z:1-r*R,X:1,L:R,q:1-2*r}
    rs=[s.expand(expr.subs(sub)) for expr in eq]
    print("open interval equations",*[s.factor(f) for f in rs],sep="\n",flush=True)
    basis=s.groebner(rs,R,om,r,order="lex")
    uni=s.factor(basis.polys[-1].as_expr())
    assert not uni.has(R,om)
    print("univariate in r",uni,flush=True)
    print("rational roots",s.polys.polytools.ground_roots(uni,r),flush=True)
    assert s.polys.polytools.ground_roots(uni,r)=={s.Rational(1,2):1}
    G=s.groebner([f.subs(r,s.Rational(1,2)) for f in rs],R,om,order="lex")
    assert [f.as_expr() for f in G.polys]==[R-2,om-4]
    print("r=1/2 residue basis",G,flush=True)
    w=top(C,rows["W"],(F(1,2),-1),[(F(1,2),0)],[(0,-1)])
    w=w.subs({om:4,L:2*X})
    assert s.expand(w-2*X*(4*lfg+10*og))==0
    print("r=1/2, q<0, W next:",s.factor(w),flush=True)
    c,h=[top(C,rows[n],(2,-3),[hi],[(1,-2)]) for n in ("C","H")]
    assert s.expand(c-(5-om))==0 and h.subs(om,5)==s.Rational(1,3)
    print("r>1, C:",c,"H at omF=5:",h.subs(om,5),flush=True)


if __name__=="__main__":
    main()
