"""Newton-face and radical checks at every zero of nonconstant k=K Kbar."""
from fractions import Fraction as F

import sympy as s

from chiral import spatial,top
from coincident import collected,regimes,top_coefficient
from curvature_pole import CurvaturePole,at_limits
from small_curvature import rows,super_degree,super_top
from weight_regions import affine_forms,face


def equal(a,b):
    assert s.cancel(a-b)==0,(a,b)


def main():
    d,q,p,t,n=s.symbols("d q p t n")
    L,X,Z,k,V,beta,B=s.symbols("L X Z k V beta B",nonzero=True)
    omG=s.Symbol("omG")
    C=CurvaturePole(4)
    raw={n:C.eval(n) for n in ("C3","L4_W11","L4_H03")}
    groups={n:C.coefficients(f) for n,f in raw.items()}

    def initial(name,degree,at,vs,rs,dl,dz):
        forms=affine_forms(groups[name],degree,len(at))
        active=face(forms,at,vs,rs)
        return at_limits(C,{key:groups[name][key] for key in active},dl,dz)

    def fast(e,p,q):return -e[0]+(e[1]+e[2])*p+e[3]*q
    core=4*L**2*q*(d+2*q+1)
    for at,rays,extra in [((3,4),[(1,1),(1,2)],0),((2,3),[(1,2)],Z)]:
        e=initial("C3",fast,at,[(1,1)],rays,-d,-q)
        equal(-4*e/Z**2,core-10*L*X*q+L*X-2*X**2+3*extra)
        e=initial("L4_W11",fast,at,[(1,1)],rays,-d,-q)
        equal(2*e/Z**3,core+3*L*X*q+L*X+3*X**2-2*extra)
    print("No spin faster than both slopes, curvature scale, and speed.")

    # A faster common slope, with k~k0^2*b^p, -1<p<0.
    spin=s.Symbol("spin")
    assert regimes("C3")==[-2]
    equal(top_coefficient("C3",F(1,2),-p,spin)[1],
          5*k**2*p*(p+2*spin+2)*(-p+2*spin-2)/4)

    def small(name,at,vertices,rays,tn,zero=()):
        forms={key:(spatial(key)[2],spatial(key)[0],spatial(key)[1]) for key,c in collected(name)
               if not any(v in zero for v,e in key[3])}
        face(forms,at,vertices,rays)
        return top(name,*at,p,tn,zero)[1]

    mid=F(-1,2)
    upper=[(-1,-1),(-1,1),(0,-1),(0,1)]
    for row,expr in [("C3",-2*V*k**2*(p+2)*(2*t+3)*(p-t+1)),
                     ("L4_W11",4*s.I*V*(p+2)*(2*p**2*t+3*p**2+4*p*t-12*p+2*t**3+13*t**2+12*t-63))]:
        e=small(row,(mid,0),upper,[],t)
        equal(e,expr)
        if row=="L4_W11":equal(e.subs(t,p+1),16*s.I*V*(p+2)*(p+3)*(p**2+4*p-3))
    strip=[(-1,-1),(0,-1)]
    pair=[small(row,(mid,-1),strip,[],s.Integer(-1)) for row in ("C3","L4_W11")]
    equal(pair[0],-2*k**2*(p+2)*(V*(p+2)+beta*omG))
    equal(pair[1].subs(omG,-V*(p+2)/beta),-112*s.I*V*(p+2)*(p+3))
    equal(small("C3",(mid,-2),strip,[(0,-1)],t),-2*beta*k**2*omG*(p+2))
    # On the remaining interval omega_G is zero. The face gap comes from
    # the scale k itself; verify it after deleting the zero terms.
    zero=("omG",)
    vs=[(-1,-2),(-1,-1),(0,-1)]
    e=small("C3",(mid,F(-5,4)),vs,[],t,zero)
    equal(e,-2*V*k**2*(p+2)*(2*t+3)*(p-t+1))
    e=small("L4_W11",(mid,F(-5,4)),vs,[],t,zero)
    equal(e.subs(t,F(-3,2)),-18*s.I*V*(p+2)*(4*p+13))
    vs=[(-1,-2),(0,-1)]
    e=small("L5_W21",(mid,-2),vs,[(0,-1)],t,zero)
    equal(e,-3*s.I*k*(p-7)*(p+2)*(p+3)*(2*p+5)/4)
    Y=s.Symbol("Y")
    eq=[small(row,(mid,F(-3,2)),vs,[],p-1,zero).subs(V,k**2*Y) for row in ("L4_W11","L5_W12")]
    res=s.factor(s.resultant(s.cancel(eq[0]/(s.I*k**2*(p+2))),s.cancel(eq[1]/(s.I*k*(p+2))),Y))
    quartic=20*p**4+346*p**3+2169*p**2+5200*p+3605
    equal(res,-6*(p+3)*quartic)
    assert all(c>0 for c in s.Poly(quartic.subs(p,p-1),p).all_coeffs())
    print("Both slope branches cannot have a common pole faster than 1/k.")

    # d>1, x=O(1/k). If q=d, x/rho=+/-1. Otherwise C3 is nonzero.
    def speed(e,d,q):return -e[0]+e[1]+e[2]*d+e[3]*q
    e=initial("C3",speed,(2,1),[(1,1)],[(1,1),(0,-1)],-d,-q)
    equal(e,L**4*d*(3*d+1))
    e=initial("C3",speed,(2,2),[(1,1)],[(1,1)],-d,-d)
    equal(e,L**2*d*(3*d+1)*(L**2-Z**2))

    def scheck(name,degree,at,vs,rs,tn):
        face(affine_forms(rows(name),degree,2),at,vs,rs)
        return super_top(name,(at[0],0,at[1]),d,0,tn)[1]

    # b~B*rho^n with 0<n<1 first. Here t=d+n-1, V=L*n*B/4.
    form=lambda key,d,n:super_degree(key,d,n,d+n-1)
    face(affine_forms(rows("C3"),form,2),(2,F(1,2)),[(1,0),(1,1)],[(1,0)])
    e=super_top("C3",(2,F(1,2),F(3,2)),d,n,d+n-1)[1].subs(V,L*B*n/4)
    equal(e,-B*L**4*n*(3*d+n)*(2*d+n-1))
    # A bounded b, including b=0, is treated at weight 0.
    form=lambda key,d,t:super_degree(key,d,0,t)
    vs=[(1,-2),(1,1)]
    e=scheck("C3",form,(2,0),vs,[(1,-1),(1,1)],t)
    equal(e,-4*L**3*V*(d+t)*(2*d+t+1))
    e=scheck("L4_W11",form,(2,0),vs,[(1,-1),(1,1)],t)
    equal(e.subs(t,-d),32*s.I*L**4*V*d**2*(d-1))
    e=scheck("C3",form,(2,-4),[(1,-2)],[(1,-1),(0,-1)],t)
    equal(e,-L**2*d/2)
    e=scheck("C3",form,(2,-3),[(1,-2)],[(1,-1)],-1-d)
    equal(e,L**2*d*(8*L*V-1)/2)
    e=scheck("L4_W11",form,(2,-3),[(1,-2)],[(1,-1)],-1-d)
    equal(e.subs(V,1/(8*L)),2*s.I*L**3*d*(d-1)*(2*d-1))
    print("The logarithmic speed cannot grow faster than 1/k.")

    # At a bounded normalized value, the Euler logarithmic derivatives
    # are -1 unless the associated leading normalized coordinate is zero.
    H=(X**2-1)*((L-X)**2-1)
    equations=[]
    for name in ("C3","L4_W11","L4_H03"):
        terms=C.highest(raw[name],(-1,1,1,1),False)
        raw_limit=at_limits(C,terms,-d,-q)
        equal(raw_limit.subs(L,0),raw_limit.subs({L:0,d:1}))
        equal(raw_limit.subs(Z,0),raw_limit.subs({Z:0,q:1}))
        val=raw_limit.subs({d:1,q:1,Z:X**2-X*L})
        pol=s.cancel(val/H)
        assert pol.is_polynomial(X,L)
        equations.append(pol)
    G=s.groebner(equations,L,X)
    assert G.reduce((X**2-1)**3)[1]==0
    expected=[L+2*X**5/27-25*X**3/108+17*X/108,(X**2-1)**3]
    assert len(G.polys)==len(expected)
    for actual,want in zip(G.polys,expected):equal(actual.as_expr(),want)
    print("After removing the quadrupole product, the level-four ideal contains (X^2-1)^3.")
    print("All rational coefficient and weight-cone checks passed.")


if __name__=="__main__":
    main()
