"""Intrinsic slow-speed fast-spin faces of the hF=0 alternative-1 pole."""
from fractions import Fraction as F
from pathlib import Path
import sys
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X73"))
from curvature_pole import CurvaturePole,at_limits
from weight_regions import face


def raw():
    C=CurvaturePole(5)
    C.env["hF"]=C.ring.constant(0)
    k,ki=C.v["k"],C.v["ki"]
    f=C.eval("L5_W12"); g=(C.eval("L5_W21")*ki)%C.unit
    pol={"C":(C.eval("C3")*ki**2)%C.unit,"W":C.eval("L4_W11"),
         "P":(f+g)%C.unit,"N":(f-g)%C.unit}
    groups={name:C.coefficients(p%C.v["hF"]) for name,p in pol.items()}
    check_log_factors(C,groups)
    return C,groups


def check_log_factors(C,rows):
    """At zero nominal amplitude, every term using that logarithmic derivative is zero."""
    names=list(C.v)
    r_indices=[names.index(f"r{j}") for j in range(C.order+1)]
    t_indices=[names.index(f"t{j}") for j in range(C.order+1)]
    for groups in rows.values():
        for (_,_,lp,zp),poly in groups.items():
            if lp and zp:
                continue
            deg=poly.degrees()
            assert lp or all(deg[j]==0 for j in r_indices)
            assert zp or all(deg[j]==0 for j in t_indices)


def main():
    C,rows=raw()
    h=F(1,2); third=F(1,3); sixth=F(1,6)
    vertices=((0,h),(sixth,F(2,3)),(0,1))
    slow_tri=((0,h),(F(1,4),h),(0,1))
    reg=(F(1,12),F(7,10))
    m,q=s.symbols("m q")
    for label,point,vs,rays in [
        ("weak",(1,-2),[(0,h),(sixth,F(2,3))],[(0,-1),(1,-2)]),
        ("weak edge",(1,-1),[(sixth,F(2,3))],[(1,-2)]),
        ("interior",reg,vertices,[]),
        ("bottom",(F(1,12),F(7,12)),vertices[:2],[]),
        ("top",(F(1,12),F(5,6)),vertices[1:],[]),
        ("tip",(sixth,F(2,3)),vertices[1:2],[]),
        ("fast whole",(F(1,8),F(5,8)),slow_tri,[]),
        ("fast upper",(F(1,8),F(3,4)),slow_tri[1:],[]),
        ("small",(F(1,8),F(1,8)),[(0,h),(F(1,4),h),(third,third)],[(0,-1)]),
        ("small spin tie",(F(1,8),h),[(0,h),(F(1,4),h)],[])]:
        print(label,flush=True)
        eq={}
        for name,groups in rows.items():
            if (label.startswith("weak") and name!="C") or (label.startswith("fast") and name=="C"):
                continue
            if label.startswith("small"):
                if label=="small" and name not in ("C","N"):continue
                groups={key:p%C.v["hFF"] for key,p in groups.items() if p%C.v["hFF"]}
            forms={key:(key[0],-key[1]-key[2],key[3]) for key in groups}
            selected=face(forms,point,vs,rays)
            expr=at_limits(C,{e:groups[e] for e in selected},-m,q)
            X,L,Z=s.symbols("X L Z",nonzero=True)
            if label.startswith("weak"):
                assert expr == -s.Symbol("hFF")
            eq[name]=expr
            print(name,len(selected),expr,flush=True)
        if label in ("top","tip","fast upper"):
            R=s.Symbol("R")
            sub={q:1-2*m,Z:R*(R-m),X:R,L:1}
            w=s.cancel(2*eq["W"]/Z**3).subs(sub).expand()
            p=s.cancel(-2*eq["P"]/Z**5).subs(sub).expand()
            n=s.cancel(8*eq["N"]/Z**4).subs(sub).expand()
            pair=s.factor(s.gcd(s.resultant(w,p,R),s.resultant(w,n,R)))
            print("top edge W,P,N resultant gcd",pair,flush=True)
            assert not pair.free_symbols and pair!=0
        if label in ("interior","bottom"):
            base=s.cancel(2*eq["W"]/Z**3).subs(L,1)
            new=s.Symbol("v",nonnegative=True)
            for ratio in (0,m):
                expr=s.Poly(base.subs({X:ratio,q:s.Rational(1,2)+m+new}).expand(),m,new)
                assert all(c>=0 for c in expr.coeffs()) and expr.coeff_monomial(m)>0
        if label=="fast whole":
            for ratio in (0,m):
                sub={L:1,X:ratio}
                w=s.cancel(2*eq["W"]/Z**3).subs(sub).expand()
                p=s.cancel(-2*eq["P"]/Z**5).subs(sub).expand()
                n=s.cancel(8*eq["N"]/Z**4).subs(sub).expand()
                result=s.factor(s.gcd(s.resultant(w,p,q),s.resultant(w,n,q)))
                print("fast interior ratio",ratio,"resultant gcd",result,flush=True)
                assert any(s.expand(result-a)==0 for a in (16*(m-1)*(m+2)*(3*m+1),2*(3*m-2)*(3*m-1)))
        if label=="small":
            for ratio in (0,m):
                result=s.factor(eq["N"].subs({L:1,X:ratio}))
                want=-(2*m**2-m-2)/2 if ratio==0 else -(m-2)*(2*m-1)**2/2
                assert s.expand(result-want)==0
                print("small ratio",ratio,"N",result,flush=True)
        if label=="small spin tie":
            Y=s.Symbol("Y")
            for ratio in (0,m):
                sub={L:1,X:ratio,q:s.Rational(1,2)}
                es=[s.cancel(eq[key]/(1 if key=="N" else Z)).subs(sub).expand().subs(Z**2,Y) for key in ("W","P","N")]
                gcd=s.factor(s.gcd(s.resultant(es[0],es[1],Y),s.resultant(es[0],es[2],Y)))
                want=(2*m-1)/2 if ratio==0 else (4*m-3)*(4*m-1)/16
                assert s.expand(gcd-want)==0
                print("small tie ratio",ratio,"resultant gcd",gcd,flush=True)


if __name__=="__main__":
    main()
