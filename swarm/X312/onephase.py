"""Independent-clock exclusion at g=-1 with a single growing first polarization.
Direct truncated substitution into X161 Q,C,M,N. No use of X165's column routine.
"""
import traceback
import sys
import sympy as sp
from flint import fmpq as Q, fmpq_mpoly_ctx

def check():
    from swarm.X161.rows import build
    r,tab=build()
    S=fmpq_mpoly_ctx.get(("t Z L j T n ni amp opp x3 x4 x5 u4 u5 v4 v5 h4 h5 u1 v1 "
                          "u3 v3 c12 I2 I4 pp2 e40 e31 e22 e13 e04").split())
    g=dict(zip(S.names(),S.gens()))
    def get(s):return [g[name] for name in s.split()]
    t,Z,L,j,T,n,ni,A,O=get("t Z L j T n ni amp opp")
    one=S.constant(1)
    z=S.constant(0)
    rules=[t**3,Z**6,j*j+1,T*T+1,n*ni-1]
    def mod(f):
        for p in rules:f%=p
        return f
    X=1+2*T*ni*Z*t+t**2*sum(g["x"+str(i)]*Z**i for i in [3,4,5])
    U=(g["u1"]*Z-A*Z**2/2)*t+t*t*g["u3"]*Z**3
    V=T+(g["v1"]*Z-T*A*Z**2/2)*t+t*t*g["v3"]*Z**3
    for i in [4,5]:
        U+=t**2*Z**i*(g["u"+str(i)]+2*T*g["h"+str(i)]*L/3)
        V+=t**2*Z**i*(g["v"+str(i)]+g["h"+str(i)]*L)
    alpha=X-U-1
    def dt(f):
        return mod(t*f.derivative("t")+f.derivative("L")+alpha*Z*f.derivative("Z"))
    mp={s:g[s] for s in "n c12 I2 I4 pp2 e40 e31 e22 e13 e04".split()}
    mp.update(h=ni,X=j*n*X,b20=-one/6,b02=7*one/3,b11=z,c21=z,
              c30=g["c12"]+17*one/2,pp=-4*one/3)
    for i in range(6):
        mp["P"+str(i)]=mod((j*n)**(i+1)*U)
        mp["T"+str(i)]=mod((j*n)**i*V)
        U,V=dt(U),mod(dt(V)-(1+alpha)*V)
    # The common t^-1 is counted below, retaining the other polarization too.
    mp.update(a=j*n*(A+O*t**2),b=-n*(A-O*t**2),c=z,d=z,a3=z,b3=z,c3=z,d3=z)
    def ev(f,cap):
        ans=z
        for powers,c in f.to_dict().items():
            m={s:q for s,q in zip(r.names,powers) if q}
            if any(not mp[s] for s in m if s in mp):continue
            h=cap+m.pop("L",0)-m.pop("k",0)-sum(q for s,q in m.items() if s.startswith("T"))
            order=h-m.get("a",0)-m.get("b",0)
            assert order>=0
            if order>2 or h>5:continue
            q=c*t**order*Z**h
            for key,exponent in m.items():
                for _ in range(exponent):
                    q=mod(q*mp[key])
                    if not q:break
            ans+=q
        return ans
    def take(f,i,e):
        for sym,count in [("t",i),("Z",e)]:
            for a in range(count):
                f=f.derivative(sym)/(a+1)
        return f.subs({"Z":0,"t":0})
    values={}
    for key,cap in zip("QCMN",[2,3,2,4]):
        f=tab[key]
        diff=f-f.subs({v:0 for v in ("a3","b3","c3","d3")})
        assert diff==((3*r.g["c3"]-r.g["a3"])/5 if key=="N" else r.z)
        values[key]=mod(ev(f,cap)*(j*ni**3 if key=="N" else -ni**2))
        assert not take(values[key],1,2)
    print("Cubic increment and the growing Z^2 t response verified.")
    M=sp.Matrix([[-sp.Rational(20,9),2,-sp.Rational(8,3),0],
                 [-sp.Rational(13,2),sp.Rational(33,4),-sp.Rational(37,4),0],
                 [148,-180,219,1],
                 [sp.Rational(3152,135),-sp.Rational(356,15),sp.Rational(1298,45),-sp.Rational(2,15)]])
    source=sp.Matrix([sp.Rational(1,6),sp.Rational(31,16),-39,-sp.Rational(217,90)])
    for i in [4,5]:
        u,v,h=get("u%s v%s h%s"%(i,i,i))
        unknown=[g["x"+str(i)],u-2*T*v/3,T*h,n*T*A*g["x"+str(i-1)]]
        for m,key in enumerate("QCMN"):
            y=mod(take(values[key],2,i)*(-T if key=="C" else one))
            target=sum(Q(str(M[m,j]))*a for j,a in enumerate(unknown))
            if i==4:target+=Q(str(source[m]))*A**2
            assert not mod(y-target),(i,key,y,mod(y-target))
            print("  degree",i,key,y,flush=True)
    print("determinant",M.det())
    sol=-M.inv()*source
    print("response",list(sol))
    assert M.det()==sp.Rational(224,45)
    assert sol[0]==sp.Rational(33,128) and sol[3]==sp.Rational(453,32)
    print("PASS. Degree four forces a nonzero x4, degree five forces zero.")

if __name__=="__main__":
    try:check()
    except Exception:
        traceback.print_exc()
        print("FAIL. Single-polarization endpoint check unfinished.")
        sys.exit(3)
