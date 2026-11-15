import sympy as S
s,f,p,m,l=S.symbols('s f p m l')
q=1+s*s
Y=-s*p-(m*(m+1)+l*q)*f
def d(a): return S.expand(-q*S.diff(a,s)+p*S.diff(a,f)+Y*S.diff(a,p))
R=(m*m+l*q)*f*f+p*p
T=S.expand(((2*m-2)*m+2*l*q)*f*R+p*d(R))
V=S.expand(((3*m-4)*m+3*l*q)*f*T+p*d(T))
Q=S.expand((d(V)*R+V*d(R))*T-2*V*R*d(T))
print('Q at f=0:',S.factor(Q.subs(f,0)),flush=True)
D=S.expand(f*(R*d(T)-2*T*d(R))+p*R*T)
N=S.expand(R*d(T)-S.Rational(3,2)*T*d(R))
# div of exp(-h)(A,B,C): (3-m)A+B'+sB-kC, kC=(1-mfA-pB)/f.
# divergence numerator f[(3-m)ND + (RT)'D-RT D'+s RT D] - (D-mfN-pRT)D
P=S.expand(f*((3-m)*N*D+d(R*T)*D-R*T*d(D)+s*R*T*D)-(D-m*f*N-p*R*T)*D)
print('P divisible f:',S.rem(P,f,f)==0,flush=True)
P=S.cancel(P/f)
print('P at f=0:',S.factor(P.subs(f,0)),flush=True)
print('R,T,D,N at f=0:',*[S.factor(a.subs(f,0)) for a in [R,T,D,N]],flush=True)
print('Q theta derivatives at f=0:')
for i in range(3):
 print(i,S.factor(Q.subs(f,0)),flush=True);Q=d(Q)
