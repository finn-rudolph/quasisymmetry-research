"""Short exact checks supporting the analytic proofs in homogeneous.md."""
import sympy as S
s,f,p,m,l=S.symbols('s f p m l',real=True)
q=1+s*s
Y=-s*p-(m*(m+1)+l*q)*f
def d(a): return S.expand(-q*S.diff(a,s)+p*S.diff(a,f)+Y*S.diff(a,p))
R=(m*m+l*q)*f*f+p*p
T=S.expand(((2*m-2)*m+2*l*q)*f*R+p*d(R))
V=S.expand(((3*m-4)*m+3*l*q)*f*T+p*d(T))
assert S.expand(R.subs(f,0)-p*p)==0
assert S.expand(T.subs(f,0)+2*s*p**3)==0
assert S.expand(V.subs(f,0)-2*p**4*((l+4)*s*s+l+(m-1)**2))==0
print('H2: zero-crossing R,T,V identities: exact PASS')
k=S.symbols('k')
assert S.expand((2*m-2)*3*k-(3*m-4)*2*k-2*k)==0
print('H2: dilation/rotation invariant-weight determinant: exact PASS')
# Test H3 curvature reduction, regarding h,h',h'' and A',A'' as jets.
h,h1,h2,a1,a2=S.symbols('h h1 h2 a1 a2')
Lq=-a1
Lqq=a2
Lp=(h1+a1)/h
Lpp=(h*h2-h1*h1+a2-a1*h1)/(h*h)
assert S.expand(h*h*(Lqq+Lpp)-((1+h*h)*a2-h1*a1+h*h2-h1*h1))==0
assert S.expand(Lq+h*Lp-h1)==0
print('H3: transport and curvature identities: exact PASS')
# Relation (3) reconstructs all three scalar dot/first-integral equations.
Rp,Tp=S.symbols('Rp Tp')
R0,T0=S.symbols('R0 T0')
D=f*(R0*Tp-2*T0*Rp)+p*R0*T0
N=R0*Tp-S.Rational(3,2)*T0*Rp
A=N/D
B=R0*T0/D
kc=(1-m*f*A-p*B)/f
assert S.factor((2*m-2)*R0*A+Rp*B+2*R0*kc)==0
assert S.factor((3*m-4)*T0*A+Tp*B+3*T0*kc)==0
print('H2: rational witness reconstruction: exact PASS')
print('All short exact identities passed. The analytic continuation and rank arguments are in homogeneous.md.')
