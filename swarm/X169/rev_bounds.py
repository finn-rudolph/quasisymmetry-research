"""Rational constants for the reverse 1,3 pressure matching problem."""
import sympy as s
from itertools import product
R=s.Rational
def D(i,l):
    return s.Matrix([[-i,-l],[i*(i+1),i-l]])
def mat(l):
    return s.Matrix([[-8,1],[-48,8-l]])
def src(l):
    return s.Matrix([[28,8-3*l,12-4*l,l],[272,64,144,24*l]])/9
def kron(l):
    return s.kronecker_product(D(1,l),s.eye(2))+s.kronecker_product(s.eye(2),D(3,l))-2*s.eye(4)
def solve(l):
    m=s.symbols("m:8")
    X=s.Matrix(2,4,m)
    res=lambda v: src(v)+mat(v)*X-X*kron(v)
    P=X.subs(s.solve(list(res(l)),m))
    Q=src(1)-src(0)+(mat(1)-mat(0))*P-P*(kron(1)-kron(0))
    return P,Q
def todec(M):
    return M.evalf(8)
if __name__=="__main__":
    P,Q=solve(R(".385"))
    print("low plateau:\nP",todec(P),"\nQ",todec(Q))
    assert P[1,0]>R("4.67") and P[1,1]<-R(".085")
    for z,r in product([R(1,12),R(".089")],[0,R(".10")]):
        L=Q[0,:]-z*Q[1,:]
        l1,l2=[L[k+1]-r*L[k] for k in (0,2)]
        assert 0<l1<R("1.30") and 0<l2<R("1.08")
    for a,r in product([4,R("4.4")],[R(".066"),R(".1")]):
        L=Q[1,:]-a*Q[0,:]
        l1,l2=[L[k+1]-r*L[k] for k in (0,2)]
        print("right",a,r,todec(l1),todec(l2))
        assert abs(l1)<R("2.32") and abs(l2)<R(".6")
    print("low bounds PASS")
    for g in [R(".618"),R(".625")]:
        P,Q=solve(g)
        print("high",g,"\nP",todec(P),"\nQ",todec(Q))
        print("left",todec(Q[0,:]-R(".091")*Q[1,:]))
        print("right",todec(Q[1,:]-R("4.35")*Q[0,:]))

