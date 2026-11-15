"""Exact bounded ansatz for the weak translation reduction, D=1.
No inference about arbitrary analytic f or Q follows from this calculation.
"""
import sympy as s
H,V=s.symbols('H V');a,C=s.symbols('a C',nonzero=True)
q0,q1,q2,f0,f1=s.symbols('q0 q1 q2 f0 f1')
W=q0+q1*(V+H)+q2*(V+H)**2-V**2
f=f0+f1*H;T=f*V-C-(W+V**2)
WV=s.diff(W,V);A=s.diff(W,H)/2+s.diff(T,V)
# Flatness of theta1=dH/sqrt(W), theta2=(sqrt(W)dV-T dH/sqrt(W))/a.
omegaV=-A+T*WV/(2*W)
omegaH=T*A/W-(a*a+T*T)*WV/(2*W*W)
num=s.cancel(2*W**3*(s.diff(omegaV,H)-s.diff(omegaH,V))).expand()
poly=s.Poly(num,H,V)
eq=list(dict.fromkeys(s.factor(c) for c in poly.coeffs()))
print('flatness degree',poly.total_degree(),'equations',len(eq),flush=True)
gb=s.groebner(eq,f0,f1,q0,q1,q2,domain=s.QQ.frac_field(a,C))
print('Groebner basis over Q(a,C):',len(gb.polys),flush=True)
for p in gb.polys:print(s.factor(p.as_expr()),flush=True)
print('solutions',s.solve([p.as_expr() for p in gb.polys],[f0,f1,q0,q1,q2]),flush=True)
