"""X153 H2, d=0, using the derivative of the N row through normal order two."""
from tiltfull import *
from flint import fmpq
import sympy as sp

def verify():
    r,F=build()
    h,T=signed(r,dict(N=F["N"]))
    q=Normal()
    q.prepare(2,1,True)
    N=make(q,h,T["N"])
    o,a=shift(q,overlap(q))
    assert o==N.subs(dict(m=0,c=0))
    assert not q.parts(N).get(0,q.zero)
    g=q.g
    p=point(q,0)
    assert (N.subs(dict(d=0))-9*p.R/5)==27*g['K']/20
    assert p.cut(p.D(p.R)+p.R/2,1)==27*g["K"]/8
    print("full linear identities for N and R passed, all ell, y and profiles")
    pchart=Normal("u").extend()
    assert q.combo-pchart.combo==31*g["d"]/16-17*q.one/8
    q=Normal()
    q.prepare(2,2,False)
    N=make(q,h,T['N'],False)
    o,a=shift(q,overlap(q))
    assert N==o
    print("profile conversion and boundary through degree two agree")
    q=point(q,0)
    g=q.g
    f=N.subs(dict(d=0))-9*q.R/5
    D=q.cut(q.D(f)+(2*g['a']+5)*f,2)
    E=q.cut(q.D(q.R)+q.R/2,2)
    L=q.cut(q.D(E)+5*E,2)
    assert not q.parts(D).get(1,q.zero) and not q.parts(L).get(1,q.zero)
    U,V,W,J,t,H=sp.symbols('U V W J t H')
    env=dict(y=t**4,a=-U*t**2*(1+3*t**4/10),u=U*t**2,v=V*t**2,b=V*t**2+W*t**4+J*t**7,s=-W*t**4-sp.Rational(5,2)*J*t**7,J=sp.I,K=0)
    for k,z in q.field.items():
        degree=int(k!="y")
        p0=q.parts(z).get(degree,q.zero)
        assert not sp.expand(expr(q,p0,env)+t*sp.diff(env[k],t)/2)
    tabs=[]
    for k,z in [('E',E),('L',L),('D',D)]:
        v0=expr(q,q.parts(z)[2],env)
        T={a[0]:sp.factor(v) for a,v in sp.Poly(v0,t).terms()}
        print(k,T,flush=True)
        tabs.append(T)
    E,L,D=tabs
    assert L[14]==-364*J**2
    assert not sp.expand(10*L[8]+47*U**2-20*V**2-35*W**2)
    assert not sp.expand(40*L[12]-220*H*(U*U-V*V)+129*U*U)
    assert not sp.expand(60*D[12]-116*H*(U*U-V*V)+69*U*U)
    assert E[10]==18*V*W
    assert 220*69-116*129==216
    print("PASS")
if __name__=="__main__":
    try:verify()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

