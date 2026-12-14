import sympy as s
from rev_bounds import R,D
from itertools import product
C=R(45,4)
B=C*C-25
def mat(l):return s.Matrix([[-C,1],[-B,C-l]])
def src(l):
    return s.Matrix([[R(522,180),(-36*l+135)/180,(-40*l+168)/180,16*l/180],[R(25*70,48),R(25*17,48),R(25*24,48),25*4*l/48]])
def kron(l):
    return s.kronecker_product(D(2,l),s.eye(2))+s.kronecker_product(s.eye(2),D(3,l))-2*s.eye(4)
def solve(l):
    m=s.symbols("m:8")
    X=s.Matrix(2,4,m)
    res=lambda v: src(v)+mat(v)*X-X*kron(v)
    P=X.subs(s.solve(list(res(l)),m))
    Q=src(s.Integer(1))-src(s.Integer(0))+(mat(1)-mat(0))*P-P*(kron(1)-kron(0))
    return P,Q
if __name__=='__main__':
    g=R(".618")
    print("B",B,"bounds at .63",((2*C-R(".63"))-s.sqrt((2*C-R(".63"))**2-4*B)).evalf()/2)
    P,Q=solve(g)
    print("P",P.evalf(9),"\nQ",Q.evalf(9))
    print((Q[0,:]-R(".065")*Q[1,:]).evalf(9), (Q[1,:]-R("6.7")*Q[0,:]).evalf(9))

