"""Last three P5 rows on the two full-speed families. Internal exact checks."""
import sys
import traceback
from pathlib import Path
import sympy as sp
from regular import Regular
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"M185"/"brief"))
from branches import A,r,x,F,D0,D1,PP,VN

K,b,n=sp.symbols('K b n')
even=["e04","e22","e40","pp2"]
odd=["e13","e31"]


def column(s,f):
    env=dict(A=A,Ai=1/A,I2=r*n,om=n,omi=1/n,Ki=1/K,K=K,B=b)
    return sum((sp.Rational(str(c))*sp.prod(env[u]**int(d) for d,u in zip(m,s.names) if d)
                for m,c in f.to_dict().items()),sp.S.Zero)


def response(s):
    rows=[s.reduce(5*s.ni**(2 if k=="Q4" else 1)*s.data[k]) for k in ("Q4","C42","C43")]
    # Coordinates are q0,qK,c0,cK,dB and qB,cB,d0,dK.
    def variation(name):
        q,c,d=(sp.expand(column(s,s.d(p,name))) for p in rows)
        v=sp.Matrix([q.subs({K:0,b:0}),q.coeff(K),c.subs({K:0,b:0}),c.coeff(K),d.coeff(b),
                     q.coeff(b),c.coeff(b),d.subs({K:0,b:0}),d.coeff(K)])
        check=[v[0]+K*v[1]+b*v[5], v[2]+K*v[3]+b*v[6],v[7]+K*v[8]+b*v[4]]
        assert all(not sp.expand(p-z) for p,z in zip((q,c,d),check))
        return v
    tab=sp.Matrix.hstack(*(variation(name) for name in even+odd))
    E=sp.Matrix([[0,12*A,-48*A,-6*A-6/n**2],[0,-18,12,-6],[-24*A,16*A,0,2*A-2/n**2],
                 [12,-14,24,2],[8,-sp.Rational(16,3),0,-sp.Rational(2,3)]])
    O=sp.Matrix([[12,-18],[12,-18],[10*A,0],[-7,3]])
    assert tab==sp.diag(E,O)
    print("even response",E)
    print("odd response",O)
    ell=sp.Matrix([[-1/(12*A),0,1/(4*A),-sp.Rational(1,6),1]])
    assert (ell*E).applyfunc(sp.cancel)==sp.zeros(1,4)
    assert not sp.cancel(E[:4,:].det()+69120*A/n**2)
    assert O[[0,2],:].det()==180*A
    print("even rank 4, odd rank 2 for A n units, one even compatibility")
    L,M,N=sp.symbols("L M N")
    d0=sp.Matrix([2*A*L,-L,2*A*M,-M,0])
    assert not sp.cancel((ell*d0)[0]-(4*M-L)/6)
    assert not sp.cancel(
            (ell*sp.Matrix([L,0,M,0,0]))[0]-(3*M-L)/(12*A))
    assert O*sp.Matrix([N/5,2*N/15])==sp.Matrix([0,0,2*A*N,-N])
    print("target (L,M,N) (2A-K) pairs with compatibility by (4M-L)/6")
    # δK=2b, δb=2(A-K). Coordinates q=5Q4/n², c=5C42/n, d=5C43/n.
    z=sp.symbols("q0 qK c0 cK dB qB cB d0 dK")
    q=z[0]+z[1]*K+z[5]*b
    c=z[2]+z[3]*K+z[6]*b
    d=z[7]+z[8]*K+z[4]*b
    D=lambda f:2*b*f.diff(K)+2*(A-K)*f.diff(b)
    def extract(poly,t):
        poly=sp.expand(poly)
        v=poly.subs({K:0,b:0})+t*A*poly.coeff(b)
        return sp.Matrix([[v.diff(j) for j in z]]).applyfunc(sp.simplify)
    for sign in (-1,1):
        m=sign*sp.sqrt(2)
        P=q-3*c-3*m*d+D(c)/m-3*D(d)
        w=extract(P,m)
        assert w[:,:5]==-12*A*ell and (w*tab).applyfunc(sp.cancel)==sp.zeros(1,6)
    w=extract(q-3*c+D(D(c))/2-6*D(d),0)
    assert w[:,:5]==-12*A*ell and (w*tab).applyfunc(sp.cancel)==sp.zeros(1,6)
    print("both first derivative projections and constant rational second derivative projection verified")


def check():
    s=Regular(1)
    s.complete3()
    # Reinstate the third pole. F is free for this test.
    x3,y3,t3=s.V[3]
    s.V[3]=(x3,y3+s.u**3*s.g['Ki']*s.B*s.y3,t3)
    s.step(4)
    response(s)
    for key in [("C43",0,0,"e13"), ("C42",0,1,"e31"),
                ("C43",0,1,"e04"), ("C42",1,0,"e22"),
                ("Q4",1,0,"e40"), ("Q4",0,0,"pp2")]:
        s.pivot(*key)
    for j,D in enumerate((D0,D1)):
        V=j*s.n*(1-2*s.A*s.I**2)/4
        def value(poly):return column(s,s.replace(poly,{"V":V}))
        assert not sp.cancel(value(s.source["j2"])-(1-j)*n*VN.subs(x,n*n))
        assert not sp.cancel(value(s.source["pp"])-PP.subs(x,n*n))
        assert not sp.cancel(value(V)-j*n*VN.subs(x,n*n))
        assert not value(s.data["C43"])
        q=5*value(s.data["Q4"])/n**2
        c=5*value(s.data["C42"])/n
        assert not sp.cancel(q-F.subs(x,n*n)*(2*A*K*n**2*r**2-5*K+4*n**2*r**2)/(2*A*K**2))
        assert not sp.cancel(c-D.subs(x,n*n)/(3*A))
        print("family",j,"canonical q,c,d exact F factor, D/(3A), 0")
        assert F.subs(A,1)==8*r-3
        assert sp.expand(D.subs({A:1,x:0}))==5+12*j-56*r
        assert D.subs({A:1,x:0,r:sp.Rational(3,8)})==-16+12*j
    # Regular helix meeting number one, F=0. Need only the matched family.
    r0=sp.Rational(3,8)
    for repeat in (1,2):
        X=1/((2*repeat)**2-(r0-1)**2)
        base={A:1,r:r0,x:X}
        print("helix",repeat,"X",X,"D1",D1.subs(base),"V/n",VN.subs(base),"slope",PP.subs(base))
        assert F.subs(base)==0 and D1.subs(base)!=0 and VN.subs(base)!=0 and PP.subs(base)>0
    print("PASS. Exact rows, projections and nonzero helix inputs for the analytic construction.")


if __name__=="__main__":
    try:check()
    except Exception:
        traceback.print_exc()
        print("FAIL. Short-row checks incomplete.")
        raise SystemExit(3)

