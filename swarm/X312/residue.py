"""X161 slow high-spin system. Check the transversality point and the two leading equations."""
import traceback
import sympy as sp

def test():
    X,h,U,z,r,u = sp.symbols("X h U z r u")
    Q=sp.Rational
    A=X**2-1+2*z
    B=(U*X+4*U*h+X*h-4*h*h+3*z)/2+Q(1,4)
    C=4*U*U-5*U*X/2-6*U*h-21*X*X/8-13*X*h/4+8*h*h+Q(1,4)
    Z=(h-2*U+2*X)*z
    def D(f):
        return sp.expand(sum(g*sp.diff(f,v) for v,g in zip((X,h,U,z),(A,B,C,Z))))
    f=13*h*X+5*X**2+10*z-1
    assert sp.expand(5*A-f+13*X*h+4)==0
    q=D(f)
    assert sp.degree(q,U)==1
    pt={X:0,h:0,U:0,z:Q(1,10)}
    probe=[a.subs(pt) for a in [f,q,sp.diff(q,U),D(q)]]
    print("f,f',pivot,f''",probe)
    assert probe==[0,0,-2,-Q(181,50)]
    L={X:1,h:r,U:u,z:-(5+13*r)/10}
    a=-13*r/5
    b=sp.expand((B-Q(1,4)).subs(L)-a*r)
    c=sp.expand((C-Q(1,4)).subs(L)-a*u)
    r0=-Q(5,13)
    u0=sp.solve(b.subs(r,r0),u)[0]
    v0=c.subs({r:r0,u:u0})
    print("small z, r u C",r0,u0,v0)
    assert u0==r0 and v0==Q(1161,1352)
    u1=1+r/2-a
    p=sp.expand(20*b.subs(u,u1))
    w=sp.expand(40*c.subs(u,u1))
    print("large z, equations",p,w)
    assert p==136*r*r+42*r-5 and w==1436*r*r+416*r-45
    assert sp.gcd(p,w)==1
    L={z:(1-X**2)/2,h:-4/(13*X)}
    zero={**L,U:-21*X/26}
    assert all(sp.simplify(B.subs(zero).subs(X,x))==0 for x in (-1,1))
    assert all(C.subs(zero).subs(X,x)==Q(3407,1352) for x in (-1,1))
    L[U]=X-2/(13*X)
    p=sp.cancel(-676*X**2*B.subs(L))
    w=sp.cancel(1352*X**2*C.subs(L))
    print("constant X, equations",p,w)
    assert p==169*X**4-104*X**2+64 and sp.expand(9*p+w)==2106*X**2+1344
    # Alternative resultant proof, eliminate U homogeneously without a nonzero pivot assumption
    z0=sp.solve(f,z)[0]
    a,b=sp.Poly(q.subs(z,z0),U).all_coeffs()
    polys=[]
    for i in [2,3]:
        q=D(q)
        g=sp.Poly(q.subs(z,z0),U)
        assert g.degree()==i
        H=sp.Poly(sum(co*(-b)**j*a**(i-j) for (j,),co in g.terms()),h)
        assert H.degree()==2*i+1
        L=sp.Poly(H.as_expr().subs(X,1),h)
        den,L=L.clear_denoms(convert=True)
        assert den%7!=0
        L=L.set_modulus(7)
        assert L.degree()==2*i+1
        print("degree",2*i+1,"den",den,"at X=1 mod 7",L)
        polys.append(L)
    p,w=polys
    r,s,g=p.gcdex(w)
    assert g.as_expr()==1 and r*p+s*w==g
    print("Bezout",r,s)
    print("PASS")
if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

