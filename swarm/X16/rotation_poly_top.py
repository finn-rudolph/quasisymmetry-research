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
print('next coefficient:',s.factor(top),flush=True)
W=a*d-b*c
at_b0=s.factor(top.subs(b,0))
print('d coefficient:',s.factor(s.diff(top,d)),flush=True)
print('constant b=d=0:',s.factor(top.subs({b:0,d:0})),flush=True)
