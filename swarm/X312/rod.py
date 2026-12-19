"""Normal extension of the periodic travelling waves in X157. Exact checks."""
import sys
import traceback

import sympy as sp


def check():
    k, x, A, U, c, I, s, h = sp.symbols("k x A U c I s h")
    w = k**2
    v = 2*(A-I)
    E = U+v**2/4
    y = (v+c/w)/2
    tau = I+y
    C = U+A**2
    B = E-I**2+A*v
    x2 = E-w/4-y**2
    xp = c*y/w-w/4
    hp = -2*y/w
    Q = s-2*A*h
    d = 1-2*A*hp
    # D is arclength derivative, dot is derivative at fixed material point.
    D = {k:k*x, x:xp, s:sp.S.One, h:hp}
    dot = {A:A/2+I, U:(5*A**2-8*A*I+7*U)/2,
           c:4*A**3-4*A**2*I+4*A*U+4*I*U+3*c,
           I:A+2*I+4*(A**4-2*A**3*I+A**2*I**2+2*A*I*U-I**2*U-U**2)/c}
    dot.update({k:k*(1+B/w+A*c/w**2),
                x:x*(1+2*(I**2-E)/w-2*A*c/w**2)})

    def red(f):
        n, den = sp.cancel(f).as_numer_denom()
        assert not den.has(x)
        return sp.factor(sp.rem(n,x*x-x2,x)/den)

    def dd(f,r):
        return red(sum(f.diff(z)*r[z] for z in r))

    def deriv(f):
        return dd(f,D)

    def normal(f):
        return dd(f,dot)

    def prime(f):
        return red(normal(f)+Q*deriv(f))

    def eq(f, g=0):
        v0 = red(f-g)
        assert v0 == 0, (f,g,v0)

    eq(deriv(x*x-x2))
    eq(normal(x*x-x2))
    eq(deriv(Q),d)
    eq(normal(deriv(k))-deriv(normal(k)),d*deriv(k))
    eq(normal(deriv(x))-deriv(normal(x)),d*deriv(x))
    print("Both derivatives preserve the energy. Commutator on k,x correct.")
    d1 = s*k+deriv(1/k)-tau*k*h
    d2 = tau/k+deriv(k*h)
    g = red((deriv(d2)+tau*d1)/k)
    eq(deriv(d1)-tau*d2,prime(k))
    eq(deriv(g)+k*d2,prime(tau))
    print("Moving-frame compatibility for gamma, tangent, normal, binormal verified.")

    # Use components in the ordered frame T,N,L.
    Om = sp.Matrix([C-w/2, -k*x, k*(2*A-tau)])
    F = sp.Matrix([[0,-k,0],[k,0,-tau],[0,tau,0]])
    Fp = sp.Matrix([[0,-d1,-d2],[d1,0,-g],[d2,g,0]])
    R = sp.Matrix([2*A, 0, k])
    velocity = sp.Matrix([s,1/k,k*h])
    for a0 in Om.applyfunc(deriv)+F*Om:
        eq(a0)
    for a0 in R.applyfunc(deriv)+F*R-Om.cross(sp.Matrix([1,0,0])):
        eq(a0)
    for a0 in R.applyfunc(prime)+Fp*R-Om.cross(velocity)-3*R/2:
        eq(a0)
    eq(Om.dot(R),2*A*C-c/2)
    eq(Om.dot(Om),C**2-A*c-c*v/2)
    print("Ambient Killing field and dilation law verified. Norm and pitch verified.")

    # Rotational unit shell before scaling. ka is the meridional integral.
    a,ap,P,ka = sp.symbols("a ap P ka")
    Cs = P*ka-P**2*a**2/2
    As = -P*a/2
    cs = 4*As*Cs
    norm = (Cs**2-As*cs-ap*cs/2-P**2)/P**2
    eq(norm,ka**2-1+a*ap*ka-a**2*(2*ka*P-3*a**2*P**2/4+a*ap*P/2))
    print("Rotation norm agrees with the unit shell equations.")

    # Shifted cubic for the explicit return test.
    W,ee,r,mu,d0,g0 = sp.symbols("W ee r mu d0 g0")
    # d0=sqrt(m), g0=sqrt(r(1-e^2)), 2*d0*g0=mu
    c0 = -d0**3*g0
    v0 = d0*(2*r-1+ee**2)/(2*g0)
    U0 = d0**2*(2-r)/4
    cubic = -W**3+4*U0*W**2-2*c0*v0*W-c0**2
    roots = -(W+d0**2*r)*((W-d0**2)**2-d0**4*ee**2)
    eq(sp.expand(cubic-roots).subs(g0**2,r*(1-ee**2)))
    eq((-c0-U0).subs(g0,mu/(2*d0)), d0**2*(2*mu-2+r)/4)
    poly = -W**3+4*U*W**2-2*c*v*W-c**2
    shift = {U:-c-sp.Rational(1,16),A:-sp.Rational(1,4)}
    eq((poly.subs(W,-sp.Rational(1,4))+C**2-A*c-v*c/2).subs(shift))
    eq((4*U+sp.Rational(3,4)+4*c-sp.Rational(1,2)).subs(shift))
    print("Closure parametrization and both shifted cubic identities verified.")

    # derivative of period integral J, modulo a total derivative
    D0 = E-I**2
    eq(normal(hp)-d*hp,(1-dot[c]/c)*hp-D0/c
       +deriv(4*A*x/w**2+4*D0*x/(c*w)))
    mpp = -sp.Rational(1,2)-(dot[c]+D0)/c
    print("Normal derivative of the tilt period checked modulo a total derivative.")
    # Pairing t and fold polynomials.
    L,H,m = sp.symbols("L H m")
    Hpr = (1-dot[c]/c)*H-D0*L/c
    Lpr = -L+2*A*H
    mpr = H-3*m/2
    eq(Lpr-2*dot[A]*m-2*A*mpr, -(L-2*A*m)-2*I*m)
    eq((Hpr-3*mpr/2).subs({H:1,L:1,m:0}),mpp)
    print("Return field t'+t+2 I m=0 and m'' at the chosen leaf checked.")

    P0 = dot[I]
    Pold = 4*I**2*E/c+4*I*v*E/c+3*I+2*v**2*E/c+v/2-4*E**2/c
    eq(Pold,P0)
    Wpp = 4-2*I+P0
    Wppp = -8+8*I-12*P0+(P0-2*I)*mpp
    Hppp = 2+mpp
    both = -2*normal(P0)-Wpp*P0
    P1 = red((2*normal(normal(P0))+Wppp*P0+both*Hppp)/6)
    A1 = red(both-P1)
    print("Profile jets at unit h. Terms P, A1, P1 (A,U,c,I) =",
          *(len(sp.expand(z).as_ordered_terms()) for z in (P0,A1,P1)))
    # Cross-check against the triangular rank-one disk equations as polynomials.
    sys.path.insert(0,"swarm/X157")
    from lrod import Rod
    r = Rod(5)
    r.rules.append(r.g["c"]*r.g["ic"]-1)
    r.run()
    kill = {f"H{6-j}{j}":0 for j in range(1,7)}
    for (i,j),val in r.rows.items():
        z = val
        for key,arg in kill.items():
            if z.degrees()[r.idx[key]]>0:
                z = r.sub(z, **{key:arg})
        if z:
            assert j == 1 and 3<=i<=5
            z0 = r.coeff(z,r=1,p0=1)
            name = {3:"P",4:"A1",5:"P1"}[i]
            pivot = r.diff(z0,name)
            coeff = {3:8,4:-2,5:4}[i]
            assert pivot == coeff*r.g["c"]
            pol = r.sub(z0, **{name:0})
            kill[name] = r.red(-pol*r.g["ic"]/coeff)
            subs = {"c":c,"ic":1/c,"E":E,"H":v,"I":I,
                    "P1":P1,"a":mpp-1+3*P0}
            total = 0
            for powers,coef in kill[name].to_dict().items():
                mon = sp.Rational(str(coef))
                for u0,power in zip(r.names,powers):
                    if power:
                        mon *= subs[u0]**power
                total += mon
            eq(total,{"P":P0,"A1":A1,"P1":P1}[name])
            expr=r.sub(z, **{name:kill[name]})
            assert not expr
            print("Agrees with the degree",i,"disk solve for",name)
    assert set(kill).issuperset({"P","A1","P1"})
    print("PASS. Exact identities checked, no parameter samples.")


if __name__=="__main__":
    try:
        check()
    except Exception:
        traceback.print_exc()
        print("FAIL. At least one wave identity was not checked.", flush=True)
        sys.exit(3)
