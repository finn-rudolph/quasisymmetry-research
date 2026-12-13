"""Forced quadratic K vs f, t coordinate and Q2 on a sinusoid."""
import sympy as s
from functools import lru_cache
from sympy import Rational as rat
r,t,v,m,W,d,g,E,b,c,U,h,z,Y=s.symbols('r t v m W d g E b c U h z Y')
def params(j):
    return [-s.S.One,-s.S.One,-rat(2,3),-rat(7,16)][j]
@lru_cache(None)
def orbit(rr):
    D0=t*(t-v)-v*m
    q=t*(1-t)+m
    a2=m*m*v*(v-1)
    af=t-v+(1-2*v)*m
    A=(t-v)
    assert s.expand(A**2*q-D0*(af-D0)+a2)==0
    def delta(y,p=0):
        return s.cancel(rr*(q*y.diff(t)+(1-2*t)*y/2 if p else y.diff(t)))
    X=A/D0
    P=((1+rr)*A+rr*v/2)/D0
    Z=s.cancel((delta(A,1)-af)/2+a2/D0-A*q*delta(D0)/(2*D0))
    assert s.cancel(2*Z*D0-(delta(X,1)-X**2*q-1+a2/D0**2)*D0**2)==0
    G=s.cancel(a2*P**2*q+Z**2)
    assert G.is_polynomial(t)
    print('orbit',rr,'Z',s.factor(Z),'G',s.collect(s.expand(G),t),flush=True)
    return D0,q,a2,X,P,Z,G,delta
@lru_cache(None)
def base(rr):
    D0,q,a2,X,P,Z,G,delta=orbit(rr)
    # sqrt(q) omitted from X, P
    dd=delta(G)
    X,P,Z=(s.cancel(w*D0) for w in [X,P,Z])
    dp=delta(P,1)*D0-q*P*delta(D0)
    H=(4*delta(dd,1)+2*G)*D0**2-(8*P+2*X)*q*dd*D0-4*X*P*q*G+8*a2*G
    N=4*a2*(Z*delta(P,1)-P*q*delta(Z))
    val,rem=s.div(N,D0,t)
    assert not rem
    H+=-12*Z*G+val
    B2=4*X*P*q+4*Z-2*D0**2
    B1=4*D0**2-8*c*G*D0
    f=d-3-6*E
    H0=c*(a2*d + D0**2*f +d*X**2*q-6*X*P*q+2*dp-4*Z*(1+d))*D0-2*(2-2*b+2*E-d)*D0**2
    Q=s.expand(c**2*H+W**2*B2+W*B1+H0)
    print('Q length',len(str(Q)),flush=True)
    return Q
def sub(j):
    rr=params(j)
    if j<2:
        gg=(2*v-1)/(4*v-1) if j==0 else -s.S.Half
        P=2*v
        d0=P*(gg+s.S.Half)-(19*gg+1)/2
        b0=-(162*P*gg**2+111*P*gg+3*P+72*W*gg+72*W-59*gg**2-70*gg-35)/72
        H=0
    elif j==2:
        gg=-s.S.One
        U=(28*W+35*d-172)/56
        P=(28*U-63*d+459)/126
        d0=d
        b0=-(70*W+160*d-932)/196
        H=0
    else:
        gg=rat(1,32)
        H=11*(29355868800*W+11165684160*d-11260948711)/481623654400
        U=(-50380800*H+31881600*W+13080640*d-12842817)/82000
        P=(-1025*U+167936*d+24960)/147600
        d0=d
        b0=-(-162283274240*H+120768681600*W+45819737280*d-52933595507)/11965440000
    # v=2 eta= -[(r+2)P-2(1+r)]/(2r)
    cond=s.factor(2*rr*v+(rr+2)*P-2*(1+rr))
    w0=None
    if cond:
        assert j>=2
        w0=s.factor(W-cond/cond.diff(W))
        assert W not in w0.free_symbols
    return {E:rr+s.S.Half+(1+4*rr)*gg,b:s.factor(b0),d:s.factor(d0),c:16*gg/(rr+2)**2},w0,H
def test(j,show=True):
    rr=params(j)
    su,w0,H=sub(j)
    print("sub",j,su,w0,H,flush=True)
    Q=base(rr)
    QQ=s.cancel(Q.subs(su))
    if w0 is not None:QQ=s.cancel(QQ.subs(W,w0))
    num,den=QQ.as_numer_denom()
    print('den',s.factor(den),flush=True)
    assert t not in den.free_symbols
    p=s.Poly(num,t)
    rs=[]
    for (i,),val in p.terms():
        val=s.factor(val)
        if show:print(i,len(str(val)),val if len(str(val))<560 else str(val)[:280]+"...",flush=True)
        rs.append(val)
    print('common',s.factor(s.gcd_list(rs)),flush=True)
    return rs
if __name__=='__main__':
    import sys
    for k in sys.argv[1:] or [0,1,2,3]:test(int(k))
