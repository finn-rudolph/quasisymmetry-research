"""Check the ordinals and characteristic-zero coefficients in constant_curvature.md."""
from fractions import Fraction as F

import sympy as sp

from chiral import spatial, top
from coincident import collected, regimes, top_coefficient
from constant_curvature import ConstantCurvature
from weight_regions import face


def equal(left,right):
    assert sp.cancel(left-right)==0,(left,right)


def main():
    O=ConstantCurvature()
    O.jets(4)
    k,V,beta=sp.symbols("k V beta",nonzero=True)
    v,C,p,t,z=sp.symbols("v C p t z")
    w,h=O.eval("L4_W11"),O.eval("L4_H03")
    assert (w.degrees()[3],h.degrees()[3])==(3,4)
    vals=dict(k=k,ki=1/k,x=1,u=2,ui=sp.Rational(1,2),v=v)
    f,g=(O.top(a,vals)[1] for a in (w,h))
    equal(f,2*(3*v**3+26*v**2+8*v+152))
    equal(g*k**2,-(v**4-57*v**3-1362*v**2-52*v+552)/24)
    equal(sp.resultant(f,g*k**2,v),398856092112)
    print("Resultant of the highest two rows after clearing k^2:",398856092112)

    def verify_acceleration(v0,v1,interior,vertices,rays,expected):
        terms=list(O.acc.terms())
        forms={e:(int(e[0]+v0*e[3]),int(e[1]-e[2]+v1*e[3])) for e,c in terms}
        selected=face(forms,(interior,),[(i,) for i in vertices],[(i,) for i in rays])
        ev=dict(x=1,u=V,ui=1/V,k=k,ki=1/k,v=(-p*V if v1==1 else 2*p*V**2))
        total=0
        for e,c in terms:
            if e in selected:
                term=sp.Rational(int(c.p),int(c.q))
                for var,j in zip(O.v,e):
                    if j: term*=ev.get(var,sp.Symbol(var))**int(j)
                total+=term
        equal(total,expected)

    verify_acceleration(1,1,F(3,2),(1,2),(),V*(1+5*p-2*p**2)/2)
    verify_acceleration(-1,2,3,(2,),(1,),-4*p**2*V**3)
    vals=dict(x=1,u=(C+1)/2,ui=2/(C+1),k=k,ki=1/k,v=C*(C+1))
    acc=O.top(O.acc,vals,1,2,3)[1]
    wc=O.top(w,vals,1,2,3)[1]
    equal(8*(3*(C+1)*C**2-acc)/(C+1),40*C**2+23*C+1)
    equal(wc,-31*C*(C+1)**3/2)
    print("At u~U x^2 the two necessary polynomials are",40*C**2+23*C+1,C*(C+1)**3)
    assert sp.gcd(40*C**2+23*C+1,C*(C+1)**3)==1

    for name in ("L4_W11","L5_W12"):
        assert regimes(name)==[-2]
    equal(top_coefficient("L4_W11",0,0,z)[1],-18*sp.I*z*(2*z+2)*(2*z-2))
    equal(top_coefficient("L5_W12",0,0,0)[1],2880*sp.I/k)
    omG=sp.Symbol("omG")

    def small(name,interior,ends,rays,t_symbol):
        forms={key:(spatial(key)[2],spatial(key)[1]) for key,c in collected(name)}
        face(forms,(interior,),[(i,) for i in ends],[(i,) for i in rays])
        return top(name,0,interior,sp.Integer(0),t_symbol)[1]

    equal(small("C3",0,(-1,1),(),t),4*V*k**2*(t-1)*(2*t+3))
    low=[small(name,-2,(-1,),(-1,),t)/sp.I for name in ("L4_W11","L5_W12")]
    equal(low[0],10*(8*beta*omG+k**2))
    equal(low[1],-3*(1112*beta*omG+55*k**2)/(2*k))
    tie=[small(name,-1,(-1,),(),sp.Integer(-1))/sp.I
         for name in ("L4_W11","L5_W12","L5_W21")]
    expected=[2*(-256*V+40*beta*omG+5*k**2),
              3*(20120*V-1112*beta*omG-55*k**2)/(2*k),
              63*(40*V+8*beta*omG+5*k**2)/(2*k)]
    for a,b in zip(tie,expected):equal(a,b)
    B=sp.Symbol("B")
    eq=[r.subs({k:1,beta:1,omG:B}) for r in tie]
    mat=sp.Matrix([[sp.expand(f).coeff(V),sp.expand(f).coeff(B),f.subs({V:0,B:0})] for f in eq])
    assert mat.det()!=0
    print("At the small-quadrupole tie, the augmented determinant is",mat.det())
    print("All coefficients and open weight regions verified.")


if __name__=="__main__":
    main()
