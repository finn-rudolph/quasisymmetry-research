"""Symbolic radial second harmonic identities, exact Q(p)."""
import sympy as s
p,h,W,d,t,lam=s.symbols("p h W d t lam")
C=p*(p+2)
A=C**2-p**2
B=C**2-4*p**2
Q=s.Rational(3,2)*A*h**2+d*h*W+W**2/2
P=(A*(s.Rational(9,2)*C+3+d)*h**2+(-2*A+(C+2)*d)*h*W+(1-C/2-d)*W**2)/B
def D(f):
    return s.diff(f,h)*(W-C*h)+s.diff(f,W)*((C-lam)*W-A*h)
def fac(expr): return s.factor(s.cancel(expr))
FQ=D(Q+lam*h*W)-(C+2-lam)*(Q+lam*h*W)+B*P-lam/2*(W**2-2*C*h*W+A*h**2)+2*lam*h*W
assert fac(FQ)==0
FP=D(P)+(C-2)*P-Q-lam*h*W
f0,f1,f2=[fac(s.expand(-FP).coeff(W,j).coeff(h,2-j)) for j in range(3)]
disc=fac(f1**2-4*f0*f2)
print(fac(disc.subs(lam,0)))
print(fac(disc.subs(lam,1)))
for j in (1,2,3,4,5,10,20,50,100):
    print(j,'h2>=0 for d>=',float(s.solve(f0.subs(p,j),d)[0]))
    for ll in (0,s.Rational(1,2),s.Rational(7,10),s.Rational(4,5),1):
        print(j,ll,'disc roots',list(map(lambda y:y.evalf(8),s.solve(disc.subs(p,j).subs(lam,ll),d))))
