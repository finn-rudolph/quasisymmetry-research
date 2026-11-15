import sympy as s
f,S,U,a,b=s.symbols('f S U a b')
d=a*a+b*b
Dt=lambda p:s.expand(b*s.diff(p,f)+2*U*s.diff(p,S)+(2*S-1)*s.diff(p,U))
Dp=lambda p:s.expand(a*s.diff(p,f))
P=f*f+d*S
Q=s.expand(4*f*P+S*(b*Dt(P)+a*Dp(P)))
H=s.expand(7*f*Q+S*(b*Dt(Q)+a*Dp(Q)))
T=s.expand(s.det(s.Matrix([[-4*P,Dt(P),Dp(P)],[-7*Q,Dt(Q),Dp(Q)],[-10*H,Dt(H),Dp(H)]])))
T=s.rem(T,U*U-S*(S-1),U)
pt=s.Poly(T,f)
print('degree f:',pt.degree(),flush=True)
for (j,),coef in pt.terms(): print('f coefficient',j,s.factor(coef),flush=True)
print('a=0 zero:',s.expand(T.subs(a,0))==0,flush=True)
