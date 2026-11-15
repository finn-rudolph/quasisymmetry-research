"""Tiny exact verification of the affine-screw top-coefficient identity."""
import sympy as s
k,h,a,b,c,d,R=s.symbols('k h a b c d R',real=True)
def Dt(v):
    return s.expand(c*s.diff(v,a)-k*k*a*s.diff(v,c)+d*s.diff(v,b)+(-k*k*b+2*k*h*a)*s.diff(v,d)-2*R*s.diff(v,R))
L=k*k*a*a+c*c
M=c*d+k*k*a*b-k*h*a*a
W=a*d-b*c
assert s.expand(Dt(L))==0
assert s.expand(Dt(M))==0
assert s.expand(Dt(W)-2*k*h*a*a)==0
# Only the two highest q coefficients of F,G,H can contribute to [q^7]T.
P2=R*L
P1=2*R*M
Q3=s.expand(R*(c*Dt(P2)+2*k*k*a*P2))
Q2=s.expand(R*(c*Dt(P1)+d*Dt(P2)+2*k*k*a*P1+(2*k*k*b-4*k*h*a)*P2))
S4=s.expand(R*(c*Dt(Q3)+3*k*k*a*Q3))
S3=s.expand(R*(c*Dt(Q2)+d*Dt(Q3)+3*k*k*a*Q2+(3*k*k*b-6*k*h*a)*Q3))
top=s.expand(k*s.det(s.Matrix([[Dt(P2),P1,2*P2],[Dt(Q3),Q2,3*Q3],[Dt(S4),S3,4*S4]])))
expected=-16*k*k*R**6*L**3*(1+k*k)*c*(k*W+h*(L+2*a*c))
assert s.expand(top-expected)==0
assert s.expand(Dt(k*W+h*(L+2*a*c))-2*h*c*c)==0
print('Affine screw leading obstruction identity: exact PASS')
print('D_t[k W+h(L+2ac)]=2 h c^2: exact PASS')
print('No floating point or numerical rank tests used.')
