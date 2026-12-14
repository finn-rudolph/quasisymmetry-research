"""Symbolic signed third-order pressure tests for adjacent indices."""
import sympy as s
import mixed
import axis_zero as axis
from itertools import product
d,W,e,V,X,Y,L,Lp,t=axis.d,axis.W,axis.e,axis.V,axis.X,axis.Y,axis.L,axis.Lp,axis.t
def data(p,q):
    p,q=s.Integer(p),s.Integer(q)
    k=2*p-q
    assert k>=0 and q==p+1
    h=(W-d)/(p*(p+3))
    g=(V-e)/(q*(q+3))
    v=2*h+d/p
    w=2*g+e/q
    T,U=[s.expand(m.subs({mixed.h:h,mixed.g:h,mixed.e:d})/2) for m in mixed.forms(p,p)]
    c=p*(p+2)
    def prime(f):
        vals=(-p*d-L*W,p*(p+1)*d+(p-L)*W,-q*e-L*V,q*(q+1)*e+(q-L)*V,
              Y-c*X+t*T,(c-L)*Y+(4*p*p-c*c)*X+t*U,-2*t,Lp)
        return s.expand(sum(a*f.diff(z) for a,z in zip(vals,(d,W,e,V,X,Y,t,L))))
    def mode(n,m,H,K):
        return {'n':n,'k':m,'h':H,'l':K,
                'A':prime(H)-H, 'B':m*H-K,'C':prime(K)-K,'D':H-m*K,
                'u':-(1+n*n)*H-2*n*K,'v':(1+n*n)*K+2*n*H}
    a=mode(1,p,h,prime(h)/p)
    b=mode(-1,-q,g,-prime(g)/q)
    H0=-2*t*v*w
    L0=axis.pair(a,b)[3]-prime(H0)
    z=mode(0,-1,H0,L0)
    assert s.expand(z['A']+z['D']-axis.pair(a,b)[3])==0
    # 2p(f-X)=4(X+L)+t S_*, f=Y/p^2.
    SX=axis.pair(a,a)[2]/2
    L11=s.expand((2*p*(Y/(p*p)-X)-SX)/4-X)
    m=mode(2,2*p,X,L11)
    assert s.expand(m['A']+m['D']-axis.pair(a,a)[3]/2)==0
    H,R,S,D=map(s.expand,axis.pair(a,z)+axis.pair(m,b))
    if k==0:
        assert s.expand(prime(H)-D)==0
        assert s.expand(H-axis.H)==0
        raw=s.Matrix([prime(H)-3*H-2*S-R])
        M=s.Matrix([[-L]])
    else:
        C=k*(k+2)
        M=s.Matrix([[-C,1],[k*k-C*C,C-L]])
        raw=s.Matrix([D-k*S,k*k*(D-(1+2/k)*S-R)])
    raw=raw.applyfunc(s.expand)
    corr=raw.applyfunc(lambda f:s.integrate(f.coeff(Lp),L))
    src=(raw+M*corr-corr.applyfunc(prime)).applyfunc(s.expand)
    assert all(not f.has(Lp) for f in src)
    # Lift the system to [t^2 d^2 e, ..., t X e, ..., adjusted cubic].
    mon=[t*t*a*b for a,b in product((d*d,d*W,W*W),(e,V))]+[t*a*b for a,b in product((X,Y),(e,V))]
    def row(f):
        poly=s.Poly(f,d,W,e,V,X,Y,t)
        v=[poly.coeff_monomial(m) for m in mon]
        assert s.expand(f-s.Matrix(v).dot(mon))==0
        return v
    A=s.Matrix([row(prime(z)) for z in mon])
    B=s.Matrix([row(f) for f in src])
    C=s.Matrix([row(f) for f in corr])
    return A,B,C,M,T,U,L0,L11,raw,src
if __name__=="__main__":
    for p in (1,2):
        A,B,C,M,T,U,L0,L11,raw,src=data(p,p+1)
        print("p",p)
        print("L0",s.factor(L0),"L11",s.factor(L11))
        print("corr",C,"M",M,"sources",B)
        print("initial past forcing",B.subs(L,0)[:,5],"with pure square",B.subs(L,0)[:,7]+(2*p+p*(p+2))*B.subs(L,0)[:,9])
        print('checks passed')

