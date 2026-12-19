"""X153 H2, d=-3/4. Keep one moving section. Exact implicit coefficients."""
from tilt import *
from h2odd import Odd
from flint import fmpq
from verify_lifts import frac
from odd_check import check_graph

pivs=[0,1,2,3,5]
Q=sp.Rational

def linear(N):
    q=Odd()
    q.build(1,True)
    q.field={k:h.subs(dict(Pi=0)) for k,h in q.field.items()}
    q.R=q.R.subs(dict(Pi=0))
    q.jets(N)
    M=q.M
    proj=M.subs({'m':0})[:,pivs]*q.inv
    assert (M-proj*M[:5,:]).applyfunc(sp.expand).is_zero_matrix
    T=q.inv*M[:5,pivs]
    for j in [0,1,2,4]:
        assert T[:,j]==sp.eye(5)[:,j]
    ci=q.inv*M[:5,-1]
    h=-sp.factor(ci[3])
    z=sp.factor(-T[3,3]*ci[4]-T[4,3]*h)
    m,I2,B=sp.symbols('m I2 b11')
    assert not z.has(m)
    assert not sp.expand(T[3,3]-1+12*m*(I2**2+3*sp.I*B)/5)
    assert sp.expand(17*h+144*z)==0
    print("full linear rank",M.subs({m:0})[:5,pivs].det(),"linear projection vanishes for all ell")
    print("z(ell) *",sp.factor(T[3,3]),"=",z)
    print("U_c/w_c = -144/17 (cross product checked)")
    return z,proj

def mixed(N,z,proj):
    q=Odd()
    q.build(2,True)
    g=q.g
    sub=dict(m=q.zero,Pi=q.zero,c30=g['c30']+(q.combo-g['H']).subs(dict(d=fmpq(-3,4)))/9)
    q.field={k:q.map(h,**sub) for k,h in q.field.items()}
    q.R=q.map(q.R,**sub)
    q.jets(N)
    assert q.M[:,pivs]*q.inv==proj
    sv=-q.inv*q.M[:5,4]
    sc=(-q.inv*q.M[:5,-1]).applyfunc(sp.expand)
    assert sv==sp.Matrix([-Q(5,4),Q(3,4),Q(3,16),1,0])
    assert sp.expand(sc[4]-z)==0
    lv=list(sv[:4,:])+[1,sv[4],0]
    lc=list(sc[:4,:])+[0,sc[4],1]
    bilinear=[]
    for h in q.Fs:
        H=q.parts(h).get(2,q.zero)
        mat=sp.Matrix([[expr(q,H.derivative(q.idx[i]).derivative(q.idx[j]),{'J':sp.I})
                        for j in q.cols] for i in q.cols])
        v=sp.Matrix(lv)
        assert mat==mat.T
        bilinear.append((v.T*mat*sp.Matrix(lc))[0])
    f=sp.Matrix(bilinear)
    f=(f-proj*f[:5,:]).applyfunc(sp.expand)
    assert not any(f[:5,:])
    out=[]
    for j,b in enumerate(f[5:,:]):
        coef=sp.factor(b/z)
        assert not sp.expand(b-z*coef)
        print("[cV]R",j+5,"=",coef,"* z(0)")
        out.append(coef)
    return out

def pure(N,proj):
    q=Odd()
    q.build(4,False)
    q.jets(N)
    assert q.M[:,pivs]*q.inv==proj
    env={k:q.zero for k in q.piv}
    for j in range(1,5):
        f=[q.parts(q.map(h,**env)).get(j,q.zero) for h in q.Fs[:5]]
        for nm,row in zip(q.piv,q.inv.tolist()):
            env[nm]-=sum((h*frac(c) for h,c in zip(f,row)),q.zero)
    v=q.g['v']
    assert q.cut(env['K'],3)==-16*v**3
    assert q.cut(env['u'],3)==v
    out=[]
    for j,h in enumerate(q.Fs):
        r=q.cut(q.map(h,**env),4)
        assert j>=5 or not r
        if j>=5:
            coef,rem=divmod(r,v**4)
            assert not rem
            print("[V^4]R",j,coef)
            out.append(expr(q,coef))
    return out

def test(N=6):
    check_graph()
    z,proj=linear(N)
    b=mixed(N,z,proj)
    a=pure(N,proj)
    eqs=[sp.factor(u+16*v) for u,v in zip(a,b)]
    print("two remaining equations",eqs)
    assert all(v.is_number and v!=0 for v in a)
    assert sp.gcd_list(eqs)==1
    print("PASS")
if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

