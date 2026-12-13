"""Q5 verification of stationary slope faces from Cartesian polar residuals."""
from rows import Disk
from sympy import symbols, Poly, gcd, cancel

def build(sign=0):
    r=Disk("J c R v u s3 s4 s5 s6 s7 e a")
    J,c,R,v,u,s3,s4,s5,k,L,n,h=r.get("J c R v u s3 s4 s5 k L n h")
    if sign: c=sign*J
    r.rules.insert(0,J*J+1)
    b=r.red(1+c*c)
    r.sigma=J*L**2-c
    r.tau=r.red(r.g["I2"]+n*(J*(v+c)-k*k*b/2))
    r.d.update(k=n*k*v,L=-n*L*v)
    seq="v u s3 s4 s5 s6 s7".split()
    r.d.update({i:n*r.g[j] for i,j in zip(seq,seq[1:])})
    r.block=["s7"]
    rows=r.compute(3)
    Q=rows["Q2"]
    H=r.red(rows["C32"]-k*k*h*r.D(r.D(Q))/8)
    W=rows["Q3"]
    if not sign: r.rules.append(b*R-1)
    leading="u" if sign else "s3"
    j=seq.index(leading)
    def independent(p):
        return all(p.degrees()[r.idx[z]]<=0 for z in seq[j:])
    top=r.diff(Q,leading)
    assert top==(2*k*k*n*n/3 if sign else -4*J*k*k*n**4*b/3)
    rhs=r.red(r.g[leading]-Q*(3*L**2*h**2/2 if sign else 3*J*L**2*h**4*R/4))
    assert independent(rhs)
    # Differentiate in the reduced vector field itself.
    targets={leading:rhs}
    for nm in seq[j+1:-1]:
        t=list(targets.values())[-1]
        targets[nm]=r.sub(r.red(h*r.D(t)),**{leading:rhs})
        assert independent(targets[nm])
    assert not r.sub(Q,**targets)
    HH=r.sub(H,**targets)
    WW=r.sub(W,**targets)
    assert independent(HH) and independent(WW)
    return r,b,rhs,HH,WW,W

def inspect(sign=0):
    r,b,D,H,W,raw=build(sign)
    J,c,R,v,u,e,a,k,L,n,h=r.get("J c R v u e a k L n h")
    if sign:
        assert H.degrees()[r.idx["v"]]==3
        assert r.coeff(H,v=3)==2*J*k**2*n**3
        assert H.degrees()[r.idx["k"]]<=2
        assert D.degrees()[r.idx["k"]]<=0
        assert D.degrees()[r.idx["v"]]==1
        # s=k^-2. The regular singular equation for v as a function of s
        # has coefficient 3c of v at s=0. Check the degree bounds globally.
        for m in D.to_dict():
            i=m[r.idx["L"]]
            assert i%2==0 and i+2*m[r.idx["v"]]<=4
        assert r.diff(D,"v").subs({"L":0})==3*sign*J
        assert all((m[r.idx["k"]]-m[r.idx["L"]])%2==0 for m in H.to_dict())
        print("b=0 sign",sign,"cubic, regular-singular slope and polynomial bounds PASS")
        return
    def face(f,expected,**weights):
        m0=expected.to_dict()
        def weight(m): return sum(t*m[r.idx[s]] for s,t in weights.items())
        top=max(weight(m) for m in m0)
        assert all(weight(m)==top for m in m0)
        a=f.to_dict()
        assert all(weight(m)<=top for m in a)
        assert not r.red(r.R.from_dict({m:z for m,z in a.items() if weight(m)==top})-expected)
    B1=v**2+c*v/4+c*c/16+u/2
    B2=2*v**2-11*c*v/4+c*c/8+r.one/2+u
    K=dict(k=1,L=-1)
    face(D,-J*b*k*k*B2,**K)
    face(H,n**5*b**3*k**6*B1,**K)
    face(W,n**6*J*c*b**4*k**8*B2,**K)
    for f,m in [(H,2*n**5*b*k**2),(W,8*n**6*J*c*b**2*k**4)]:
        assert f.degrees()[r.idx["u"]]==2
        face(r.coeff(f,u=2),m,**K)
    print("algebraicity c!=0, leading Laurent and quadratic coefficients PASS")
    def translated(f):
        return r.sub(f,u=u-2*v*v).subs({"c":0,"R":1})
    Htop=-k**4*n**3*v**2+2*k**2*n**5*u**2+k**2*n**3*J*v*u-8*n**5*J*v*u+4*n**3*v**2
    face(translated(H),Htop,v=1,u=1)
    face(translated(W),96*n**6*J*v**3*u-48*n**4*v**4,v=1,u=1)
    assert r.sub(Htop,u=-J*h*h*v/2)==-k**4*n**3*v**2
    print("algebraicity c=0, translated comparison PASS")
    # Check the unreduced Q3 maximum k power, then test the two forced polynomials by gcd.
    assert raw.degrees()[r.idx["k"]]<=6
    high=r.coeff(raw,k=6,L=0).subs({s:0 for s in "u s3 s4 s5 s6 s7".split()})
    co=high.subs({"n":1})
    assert high==n**6*co
    cs=symbols("c")
    def specialise(p):
        ans=0
        for m,y in p.to_dict().items():
            dc,dv=m[r.idx["c"]],m[r.idx["v"]]
            assert sum(m)==dc+dv
            ans+=cs**dc*(2/(13*cs))**dv*int(y.p)/int(y.q)
        return Poly(cancel(ans).as_numer_denom()[0],cs)
    gs=specialise(B1.subs({"u":0}))
    assert gcd(gs,specialise(co)).degree()==0
    print("bounded v, gcd=1 after cv=2/13 PASS")
    lo=n**5*b**3*k**6*(v*v+u/2)
    hi=2*k*k*n**5*b*(u+2*v*v)**2
    face(H,hi,v=1,u=2)
    face(H,lo+hi,v=2,u=4,**K)
    face(D,-J*b*k*k*(2*v*v+u)-4*v*u,v=2,u=4,**K)
    print("positive exponent, endpoint hulls PASS")
    A=-J*b/4
    # a is the correction, e its exponent. Retain linear terms of the full polynomials.
    pred=r.sub(H,v=A*k*k+a,u=2*A**2*k**4+(e+2)*A*k*k*a)
    face(r.coeff(pred,a=1),-n**5*b**3*(6+e)*A*k**8/2,**K)
    exact=A*k*k+a
    HH=r.sub(H,v=exact,u=2*A*k*k*exact)
    DD=r.red(r.sub(D,v=exact,u=2*A*k*k*exact)-4*A*k*k*exact*(2*A*k*k+a))
    face(HH,3*n**5*J*b**4*k**8*(a+c)/4,**K)
    face(DD,k**4*(J*b*h*h/16+b*b*(a+c)/4),**K)
    print("delta 2 linear correction in full H, next two residuals PASS")

if __name__=="__main__":
    for s in (1,-1,0):
        inspect(s)
