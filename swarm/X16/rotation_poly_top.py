"""Next coefficient after eliminating q^(N-1) in a rotation polynomial."""
import sympy as s
k,n,a,b,c,d,R=s.symbols('k n a b c d R',real=True)
def Dt(v):
    return s.expand(c*s.diff(v,a)-k*k*a*s.diff(v,c)+d*s.diff(v,b)+(-k*k*b-n*(n-1)*a/R)*s.diff(v,d)-2*R*s.diff(v,R))
L=k*k*a*a+c*c
P=R*L
P2=2*R*(c*d+k*k*a*b)+n*n*a*a
Q=s.expand(R*(c*Dt(P)+2*k*k*a*P))
Q2=s.expand(R*(c*Dt(P2)+d*Dt(P)+2*k*k*a*P2+2*k*k*b*P)+2*n*n*a*P)
S=s.expand(R*(c*Dt(Q)+3*k*k*a*Q))
S2=s.expand(R*(c*Dt(Q2)+d*Dt(Q)+3*k*k*a*Q2+3*k*k*b*Q)+3*n*n*a*Q)
top=s.expand(2*k*s.det(s.Matrix([[Dt(P),P2,2*P],[Dt(Q),Q2,3*Q],[Dt(S),S2,4*S]])))
W=a*d-b*c
Pn=n*n*(k**4*a**4+4*k*k*a**3*c+(2*k*k+4)*a*a*c*c+6*a*c**3+c**4)+n*(-k*k*a**3*c-k*k*a*a*c*c+3*a*c**3+c**4)
expected=16*R**5*c*k*(1+k*k)*L**2*(-2*R*k*k*L*W+Pn)
assert s.expand(top-expected)==0
assert s.expand(Dt(W)+n*(n-1)*a*a/R)==0
Rn=s.expand(Dt(Pn)+2*Pn+2*k*k*L*n*(n-1)*a*a)
assert s.expand(s.Poly(Rn,a,c).coeff_monomial(c**4)-n*(8*n+5))==0
# N=1 has b=d=0. This is exactly the z^6 identity from the independent
# complete affine-z determinant (rotation_affine.py).
affine_P=a**4*k**4+3*a**3*c*k*k+a*a*c*c*k*k+4*a*a*c*c+9*a*c**3+2*c**4
assert s.expand(Pn.subs(n,1)-affine_P)==0
print('All-degree polynomial rotation next-coefficient identity: exact PASS')
print('Wronskian derivative identity: exact PASS')
print('Differentiated quartic c^4 coefficient N(8N+5): exact PASS')
print('N=1 agrees with complete affine-z determinant coefficient: exact PASS')
