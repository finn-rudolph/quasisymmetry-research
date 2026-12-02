"""Exact coefficient and support checks for curvature_ends.md, with all profiles free."""
from fractions import Fraction as F

import sympy as s

from chiral import bounded_center, spatial, top
from coincident import collected, regimes, top_coefficient
from curvature_pole import CurvaturePole, at_limits
from weight_regions import affine_forms,face


def equal(a,b):
    assert s.cancel(a-b)==0,(a,b)


def main():
    C=CurvaturePole(5)
    polys={"C":C.eval("C3"),"W":C.eval("L4_W11")}
    f,g=C.eval("L5_W12"),C.eval("L5_W21")*C.v["ki"]
    polys.update(P=(f+g)%C.unit,N=(f-g)%C.unit)
    groups={n:C.coefficients(poly) for n,poly in polys.items()}
    d,q,m,p,t=s.symbols("d q m p t")
    X,L,Z,k,V,beta=s.symbols("X L Z k V beta",nonzero=True)
    half=F(1,2)

    def check(n,degree,at,vertices,rays,dl,dz):
        forms=affine_forms(groups[n],degree,len(at))
        active=face(forms,at,vertices,rays)
        return at_limits(C,{key:groups[n][key] for key in active},dl,dz)

    def fast(e,p,q):return e[0]+(e[1]+e[2])*p+e[3]*q
    def bounded(e,d,q):return e[0]+e[2]*d+e[3]*q

    # Joint fast-spin cone. The additional face term z/k becomes V after
    # division by the square of the velocity scale. Its coefficient is zero
    # in the strict interior.
    verts=((0,half),(0,1),(half,half))
    rays=((1,1),(1,2))
    core=4*L**2*d*q+8*L**2*q**2-4*L**2*q
    for at,vs,rs,extra in [((1,2),verts,rays,0),((1,3),[(0,1)],[(1,2)],Z)]:
        e=check("C",fast,at,vs,rs,d,q)
        equal(-4*e/Z**2,core+10*L*X*q+L*X-2*X**2+3*extra)
        e=check("W",fast,at,vs,rs,d,q)
        equal(2*e/Z**3,core-3*L*X*q+L*X+3*X**2-2*extra)
    print("Fast-spin cone, including its upper face, verified.")

    # A common, unbounded slope with order m<1/2.
    e=check("N",fast,(F(1,4),0),[(0,half),(half,half)],[(0,-1)],m,q)
    equal(e.subs(L,-X/m),-X**3*(m+2)*(2*m+1)**2/(2*m**3))
    a,b=[check(n,fast,(F(1,4),half),[(0,half),(half,half)],[],m,s.Rational(1,2)).subs(L,-X/m)
         for n in ("W","P")]
    Y=s.Symbol("Y")
    fa=6*Y*m**2+5*Y*m+24*m**2+28*m+9
    fb=-64*Y**2*m**2-52*Y**2*m+2*Y**2-174*Y*m**2-249*Y*m-122*Y+712*m**2+820*m+267
    equal(4*m**2*a/(X**2*Z),fa.subs(Y,Z**2))
    equal(16*m**2*b/(X**2*Z),fb.subs(Y,Z**2))
    res=s.factor(s.resultant(fa,fb,Y))
    equal(res,6*(4*m+1)*(4*m+3)*(144*m**4+296*m**3+230*m**2+79*m+9))
    print("Slow slope, q=1/2 resultant:",res)

    # A common, unbounded slope with k~k0^2*x^p, 0<p<2.
    spin=s.Symbol("z0")
    assert regimes("C3")==[-2]
    e=top_coefficient("C3",-1,-p,spin)[1]
    equal(e,5*k**2*p*(p+2*spin+2)*(-p+2*spin-2)/4)

    def chiral(name,at,vs,rs,tn):
        forms={key:(spatial(key)[2],spatial(key)[0],spatial(key)[1]) for key,c in collected(name)}
        face(forms,at,vs,rs)
        return top(name,*at,p,tn)[1]

    verts=((0,-1),(0,1),(2,1))
    e=chiral("C3",(1,half),verts,[],t)
    equal(e,-2*V*k**2*(p+2)*(2*t+3)*(p-t+1))
    verts=((0,-1),(2,1))
    e=chiral("L4_W11",(1,-1),verts,[(0,-1)],t)
    equal(e,s.I*k**2*(p+2)*(2*p**2+8*p+5))
    eq=[chiral(n,(1,0),verts,[],p-1).subs(V,k**2*Y) for n in ("L4_W11","L5_W12")]
    res=s.factor(s.resultant(s.cancel(eq[0]/(s.I*k**2*(p+2))),s.cancel(eq[1]/(s.I*k*(p+2))),Y))
    equal(res,-6*(p+3)*(20*p**4+346*p**3+2169*p**2+5200*p+3605))
    print("Fast slope, small quadrupole tie resultant:",res)

    # At k~T*x^2 the two mixed cubic harmonics have the same frame weight
    # in the Frenet gauge used by top_coefficient.
    T,S=s.symbols("T S")
    omF,omG,lFG,lGG,mFGG=s.symbols("omF omG lFG lGG mFGG")
    edge=lambda n:top_coefficient(n,-2,-2,spin)[1]
    equal(edge("C3"),k**2*(-k**2*omF+10*spin**2-40))
    equal(edge("L4_W11"),-2*s.I*spin*(29*k**2+16*spin**2-64))
    elim=80*T**2+5232*T*S-8608*T+2068*S**2+12716*S-83952
    equal(2*k*(edge("L5_W21")-edge("L5_W12"))/s.I,elim.subs({T:k**2,S:spin**2}))
    equal(elim.subs(S,0),16*(T+9)*(5*T-583))
    equal(elim.subs(S,(64-29*T)/16),-45*T*(3711*T+57904)/64)
    equal(edge("L4_H03"),-k**3*(2*lFG+omF*omG)/6)
    equal(edge("L5_H04"),-k**4*(2*lFG*omG+3*lGG*omF+3*mFGG+omF*omG**2)/24)
    print("Three critical residues verified, including their two radial profile constraints.")

    # Bounded center and bounded logarithmic speed. If the speed tends to
    # zero the terms depending on its logarithmic derivative also vanish.
    for n,want in [("C",-Z**2*(4*L**2+11*L*X-3*X**2+4*Z)/4),
                   ("W",Z**3*(4*L**2-2*L*X+X**2)/2),
                   ("P",-Z**5*(12*L**2-3*L*X+3*X**2-2*Z)/2)]:
        v=check(n,bounded,(0,1),[(0,1)],[],d,1).subs(s.Symbol("hF"),X**2-Z)
        equal(v.subs(d,0),want)
        equal(v.subs(L,0),want.subs(L,0))

    def eigen(name,at,left,right,q0):
        return check(name,bounded,(0,at),[(0,left),(0,right)],[],0,q0).subs(s.Symbol("hF"),X**2)
    e=eigen("C",F(3,4),half,1,q)
    equal(-4*e/Z**2,(4*L*q-X)*(2*L*q-L+3*X))
    e=eigen("W",F(3,4),half,1,q)
    equal(2*e/Z**3,8*L**2*q**2-4*L**2*q-3*L*X*q+L*X+X**2)
    lim=lambda n:check(n,bounded,(0,half),[(0,half)],[],0,s.Rational(1,2)).subs(s.Symbol("hF"),X**2)
    R=s.Symbol("R")
    eq=[s.cancel(lim(row).subs(L,R*X)/(X**(3 if row=="N" else 2)*(1 if row=="N" else Z)))
        for row in ("W","P","N")]
    eq=[e.subs(Z**2,Y) for e in eq]
    basis=s.groebner(eq,R,Y)
    assert basis.reduce((R-2)*(3*R-4))[1]==basis.reduce((R-2)*(Y-4))[1]==0
    e=lim("C").subs(L,R*X)
    equal(-4*e,X**2*((6*R-3)*Z**2-6*R+8*X*omG+4*omF-24)+4*s.Symbol("hFF"))
    # q<1/2 down to arbitrarily negative order.
    for name,expected in [("C",(3*L*X-4*X**3*omG-2*X**2*omF+12*X**2-2*s.Symbol("hFF"))/2),
                          ("N",(L-2*X)**2*(L-X))]:
        e=check(name,bounded,(0,0),[(0,half)],[(0,-1)],0,q).subs(s.Symbol("hF"),X**2)
        equal(e,expected)
    e=eigen("W",F(1,4),0,half,q)
    equal(e.subs(L,X),-Z*X**2*q**2)
    equal(e.subs(L,2*X),-2*Z*X**2*q*(2*q-1))
    print("Bounded-speed eigenvalue limits and all their spin orders verified.")
    # At each fixed lower point the radial H row computes hFFF from the
    # eigenvalue, the speed ratio and the squared spin. Its imaginary part
    # constrains real elliptic data even when the place is nonreal.
    hF,hFF,hFFF,lFG=s.symbols("hF hFF hFFF lFG")
    H3=C.eval("L4_H03")
    terms=C.highest(H3,(1,0,0,half),False)
    e=at_limits(C,terms,0,s.Rational(1,2)).subs(hF,X**2)
    equal(e.diff(hFFF),-s.Rational(1,6))
    assert all(k[3]%2==0 for k in terms)
    assert all(k[0]+half*k[3]==0 for k in terms)
    inferred=s.cancel(6*e+hFFF)
    odds=[]
    for r in (s.Integer(1),s.Rational(4,3),s.Integer(2)):
        y=4*(6+3*r/2-omF-2*X*omG-hFF/hF)/(6*r-3)
        expr=s.cancel(inferred.subs({L:r*X,Z**2:y}))
        num,den=s.fraction(expr)
        assert not den.has(X)
        expr=s.rem(num,X**2-hF,X)/den
        odds.append(s.cancel((expr-expr.subs(X,-X))/(2*X)))
    equal(odds[0].subs(omG,0),-8*hF*lFG)
    equal(odds[1].subs(omG,0),-8*hF*lFG)
    equal(odds[2],-8*(81*hF*lFG+23*(hF*omF+hFF)*omG)/81)
    print("Real elliptic bounded-speed obstruction:",81*hF*lFG+23*(hF*omF+hFF)*omG)

    def bcheck(n,at,vs,rs,dl,dz):
        return check(n,bounded,at,vs,rs,dl,dz)
    vertex=[(half,half)]
    short=[(0,half),(half,half)]
    equal(bcheck("C",(1,0),vertex,[(1,1),(0,-1)],d,q),L**4*d*(3*d-1))
    equal(bcheck("C",(F(1,4),0),short,[(0,-1)],d,q),L**2*d/2)
    equal(bcheck("C",(F(1,4),half),short,[],d,s.Rational(1,2)),L**2*d*(1-Z**2)/2)
    equal(bcheck("W",(F(1,4),half),short,[],d,s.Rational(1,2)),L**2*Z*(4*Z**2*d+2*d+9)/4)
    h=s.Rational(1,2)
    equal(bcheck("C",(half,half),vertex,[],h,h),L**2*(L**2-Z**2+1)/4)
    equal(bcheck("W",(half,half),vertex,[],h,h),-L**2*Z*(L**2-Z**2-5)/2)
    equal(bcheck("C",(half,0),vertex,[(0,-1)],h,q),L**2*(L**2+1)/4)
    e=bcheck("W",(half,0),[(half,-half),(half,half)],[],h,q)
    equal(s.rem(s.cancel(e+Z*q*(q+1)*(2*q+3)),L**2+1,L),0)
    e=bcheck("W",(half,-half),[(half,-half)],[],h,-h)
    equal(s.rem(e,L**2+1,L),Z/2)
    equal(bcheck("C",(1,1),vertex,[(1,1)],d,d),L**2*d*(3*d-1)*(L**2-Z**2))

    def bounded_degree(key,d,t):
        k,x,b,mono=key
        return F(k,2)+sum(((int(v.lstrip("Qb"))+int(not v.startswith("Qb")))*d+
                           int(v.startswith("Qb"))*t)*e for v,e in mono if v.startswith("Q"))

    def bsmall(n,at,rays,tn):
        forms=affine_forms([key for key,c in collected(n)],bounded_degree,2)
        face(forms,at,vertex,rays)
        return bounded_center(n,*at,d,tn)[1]

    equal(bsmall("C3",(1,-1),[(1,-1),(0,-1)],t),L**2*d/2)
    equal(bsmall("C3",(1,F(1,3)),[(1,-1),(1,1)],t),-4*L**3*V*(d+t)*(2*d+t-1))
    equal(bsmall("C3",(1,0),[(1,-1)],1-d),-L**2*d*(8*L*V-1)/2)
    e=bsmall("L4_W11",(1,0),[(1,-1)],1-d)
    equal(e.subs(V,1/(8*L)),-2*s.I*L**3*d*(d+1)*(2*d+1))
    print("All bounded-center cones, including the small component and their ties, verified.")


if __name__=="__main__":
    main()
