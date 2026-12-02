"""Exact checks for the stationary-slope theorem in one_slope.md."""
from fractions import Fraction as Fr

import sympy as sp

from one_slope import OneSlope
from one_slope_poles import breakpoints, small_bar


def main():
    O=OneSlope()
    O.jets(4)
    k,l,n=sp.symbols("k l n")
    a,U=sp.symbols("a U")

    def top(poly, wl, wn, values):
        degree=lambda e:e[0]-e[1]+wl*e[2]+wn*e[3]
        d=max(degree(e) for e,co in poly.terms())
        value=0
        for ex,co in poly.terms():
            if degree(ex)!=d:
                continue
            term=sp.Rational(int(co.p),int(co.q))
            for var,e in zip(O.v,ex):
                term*=values.get(var,sp.Symbol(var))**e
            value+=term
        return sp.factor(value)

    W,H=O.eval("L4_W11"),O.eval("L4_H03")
    assert W.derivative(3).derivative(3)==-16*O.v["k"]
    assert H.degrees()[3]<=2
    point={"k":1,"ki":1,"l":3,"n":n}
    f,g=[top(F,1,2,point) for F in (W,H)]
    print("Highest parts at k=1,l=3",f,g)
    assert sp.expand(f+8*(n+7)*(n+9))==0 and g.subs(n,-7)!=0 and g.subs(n,-9)!=0
    assert sp.Poly(g,n).degree()==2
    print("Resultant in n",sp.resultant(f,g,n))
    bounded={"k":1,"ki":1,"l":l,"n":0}
    P0,W0,H0=[top(F,0,0,bounded) for F in (O.acc,W,H)]
    print("At bounded l:",P0,W0,H0)
    assert sp.expand(2*P0-(4*U+3*a*a-11*a*l-4*l*l))==0
    assert sp.expand(W0/4-(a*a-2*a*l+4*l*l))==0
    assert sp.expand(-6*H0-(6*U+7*a*a-62*a*l-80*l*l))==0
    w=sp.Symbol("w")
    print("Bounded l, resultant in a/l",sp.resultant(w*w-2*w+4,5*w*w-91*w-148,w))
    assert sp.gcd(w*w-2*w+4,5*w*w-91*w-148)==1
    # The Dn balance for l large may only use these three largest monomials.
    leading=-2*O.v["k"]*(O.v["l"]**2+O.v["n"])-2*O.v["l"]*O.v["n"]
    for ex,co in (O.acc-leading).terms():
        kp,b=ex[0]-ex[1],ex[2]+2*ex[3]
        assert kp<=1 and b<=3 and kp+b<3
    V,m=sp.symbols("V m")
    assert breakpoints("C3")==breakpoints("L4_W11")==[1]
    rows=(small_bar("C3",0,m)[1],small_bar("C3",1,sp.Integer(1))[1],
          small_bar("L4_W11",1,sp.Integer(1))[1],small_bar("C3",Fr(3,2),m)[1])
    print("For m<1, m=1 (two rows), 1<m<2:",*rows)
    expected=(sp.Rational(1,2),(4*V+1)/2,-2*sp.I*(20*V-1),2*V*m*m)
    assert all(sp.expand(left-right)==0 for left,right in zip(rows,expected))
    print("All identities hold over Q(i).")


if __name__=="__main__":
    main()
