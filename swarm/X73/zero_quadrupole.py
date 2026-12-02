"""Characteristic-zero identities on the invariant conic when both quadrupoles vanish."""
import sympy as s

from pole_symbols import PARAMS, RESIDUALS


def rows(orig):
    values={p:s.Symbol(p) for p in PARAMS}
    values.update(orig,I=s.I)
    for name,terms in RESIDUALS.items():
        total=0
        for n,d,mon in terms:
            if any(v.startswith("Q") for v,e in mon):continue
            term=s.Rational(n,d)
            for v,e in mon:term*=values[v]**e
            total+=term
        yield name,s.factor(total)


if __name__=="__main__":
    k,E,r,D,a=s.symbols("k E r delta a")
    h,hh,o,p,hhh,l,j,f,hhhh=s.symbols("hF hFF omF omG hFFF lFF lFG lGG hFFFF")

    def exact(lhs,rhs):
        assert s.cancel(lhs-rhs)==0,(lhs,rhs)

    def conic(f):
        n,d=s.fraction(s.cancel(f))
        assert not d.has(r)
        return s.cancel(s.rem(n,r**2-h*k**2-E*k-D**2/4,r)/d)

    env=dict(K0=1,Kb0=k,g0=(r-D/2)/k,gb0=r+D/2,u0=1,ub0=1/k)
    R=dict(rows(env))
    c=conic(R["C3"]/k)
    exact(c,(4-o)*E+((9-o)*h-hh)*k-2*h*p*r)
    special=s.expand(k**3*24*conic(R["L4_H03"]).subs(h,0)).coeff(k,0)
    exact(special,-2*D**2*p*(2*E*p+(4*o-17)*r))
    print("C3/k =",c)
    print("hF=0, constant k coefficient of 24 k^3 H03:",s.factor(special))
    w=s.factor(conic(R["L4_W11"]).subs(p,0))
    print("W11 at omG=0:",w)
    exact(w,-s.I*D*(2*E*f+h+2*k*(h*f+l+o**2-6*o+12)+4*j*r))
    l0=s.factor(s.expand(k**2*24*conic(R["L4_H03"]).subs({p:0,j:0,l:-h*f-o**2+6*o-12})).coeff(k,0))
    print("Constant k coefficient of 24 k^2 H03 after W11:",l0)
    exact(l0,D**2*(4*o-17))

    env.update(g0=a,gb0=a*k+D,hF=a*a)
    R=dict(rows(env))
    print("Reducible C3:",R["C3"])
    print("Reducible H03 numerator:",s.collect(s.expand(24*k**2*R["L4_H03"]),k))
    exact(s.expand(R["C3"]).coeff(k,1),-a*D*(a*p+o-4))
    exact(s.expand(24*k**2*R["L4_H03"]).coeff(k,0),D**2*(4*a*p+4*o-17))
    baseline={a:0,o:s.Rational(17,4)}
    exact(R["C3"].subs(baseline),-k**2*hh)
    baseline[hh]=0
    exact(R["L4_H03"].subs(baseline),-hhh/6)
    exact(R["L4_W11"].subs(baseline),-s.I*D*(16*D*j+44*D*p+16*k*l+73*k)/8)
    S={a:0,hh:0,hhh:0,o:s.Rational(17,4),l:-s.Rational(73,16),j:-11*p/4}
    for name,expr in R.items():
        if name=="C3" or name.startswith("L4"):exact(expr.subs(S),0)
    last=s.factor(R["L5_H04"].subs(S))
    exact(last,(28*D**3*p-35*D**2*k-64*hhhh*k**3)/(1536*k**3))
    print("Parabolic L5_H04:",last)
