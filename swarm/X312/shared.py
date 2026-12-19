"""The resonant coefficient common to 25 and 28 from four Cartesian rows."""
from weight import reduced,raw,names,Q,osc
from flint import fmpq_mpoly_ctx
import traceback
import sys
import sympy as sp

def test():
    # The normalized clock coordinate t used here is 1/(kappa xi).
    r=fmpq_mpoly_ctx.get(("t j T n h L W O x2 u2 v2 z2 I4 pp2 c12 e40 e31 e22 e13 e04").split())
    g=dict(zip(r.names(),r.gens()))
    t,j,T,n,h,L,W,O,x2,u2,v2,z2=list(r.gens())[:12]
    one=r.constant(1)
    zero=r.constant(0)
    rules=[t**3,j*j+1,T*T+1,n*h-1]
    def mod(f):
        for p in rules:f%=p
        return f
    def dt(f):return mod(t*f.derivative("t"))
    A=2*T*h*(L-4*one/3)
    X=1+2*T*h*t+t**2*x2
    U=T*h*(2-L)*t+t**2*u2
    V=T-h*(2-L)*t+t**2*v2
    alpha=X-U-1
    Z=1+T*h*L*t+z2*t**2
    assert not mod(dt(X)-X**2+1+2*h*t*Z*V)
    assert not mod(dt(Z)-alpha*Z).derivative("t").subs({"t":0})
    mp=dict(g)
    mp.update(nu=n,ni=h,x=j*n*X,b20=-one/6,b02=7*one/3,c30=g["c12"]+17*one/2,
              pp=-4*one/3,I2=W*h,b11=zero,c21=zero,
              a=j*n*(A+O*t**2),b=-n*(A-O*t**2),c=zero,d=zero,
              a3=zero,b3=zero,c3=zero,d3=zero)
    for i in range(6):
        mp["P"+str(i)]=mod((j*n)**(i+1)*U)
        mp["T"+str(i)]=mod((j*n)**i*V)
        U=dt(U)
        V=mod(dt(V)-(alpha+1)*V)
    def ev(f,cap):
        ans=zero
        for powers,co in f.to_dict().items():
            m={s:q for s,q in zip(names,powers) if q}
            if any(not mp[s] for s in m if s in mp):continue
            d=cap+m.pop("ki",0)-m.pop("k",0)-sum(q for s,q in m.items() if s.startswith("T"))
            order=d-m.get("a",0)-m.get("b",0)
            assert order>=0
            if order>2:continue
            q=mod(t**order*Z**d*co)
            for name,e in m.items():
                for _ in range(e):
                    q=mod(q*mp[name])
                    if not q:break
            ans+=q
        return mod(ans)
    tab=reduced(raw(),width=4)
    num={}
    for s,w in zip("QCMN",[2,3,2,4]):
        f=mod(ev(tab[s],w)*(j*h**3 if s=="N" else -h**2))
        assert not f.subs({"t":0}) and not f.derivative("t").subs({"t":0})
        num[s]=f.derivative("t").derivative("t")/2
    print("Both lower orders and Riccati verified.")
    y=mod(-n**2*(127*num["Q"]-56*T*num["C"]+2*num["M"]+15*num["N"])/15)
    print("dependent quadratic",y)
    expected=mod(62*L**2/15+(44*W-164)*L/15-3*j*g["e31"]/5+7*j*g["e13"]/5
                 +2*W**2/3-22*W/5+88*g["c12"]/15+16*g["e22"]/15
                 -8*g["e04"]/5+2*g["pp2"]/15+724*one/45)
    assert y==expected
    print("Same projection on the independent-clock columns of (1).")
    v=sp.Rational
    M=sp.Matrix([[-v(20,9),2,-v(8,3),0,v(1,6)],
                 [-v(13,2),v(33,4),-v(37,4),0,v(31,16)],
                 [148,-180,219,1,-39],
                 [v(3152,135),-v(356,15),v(1298,45),-v(2,15),-v(217,90)]])
    Lrow=sp.Matrix([[127,56,2,15]])/15
    print("  projection",Lrow*M)
    assert Lrow*M==sp.Matrix([[0,0,v(14,15),0,v(31,30)]])
    print("PASS. The same row gives both resonant scalars.")

if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Common comparison unfinished.")
        sys.exit(3)
