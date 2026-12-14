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
print("Coefficients of FP in h,W")
for j in range(3):print(j,fac(s.expand(FP).coeff(W,j).coeff(h,2-j)))
print("Coefficients of FP in t=h' -ph, W")
FT=s.expand(FP.subs(h,(W-t)/(C+p)))
for j in range(3):print(j,fac(FT.coeff(W,j).coeff(t,2-j)))
print("regular test")
d0=fac(s.solve(FT.subs(t,0).subs(lam,0),d)[0])
print("d0",d0)
print("FT",fac(FT.subs(d,d0)))
print("P",fac(P.subs(d,d0)))
print("Q",fac(Q.subs(d,d0)))
for l in (1,2,3,4):print(l,fac(FT.subs(d,d0).subs(p,l)))
