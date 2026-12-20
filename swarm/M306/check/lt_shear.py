import sympy as sp
L,m,e,v,C=sp.symbols('L m e v C')
S=sp.symbols('S')  # sin theta, S^2 = 1-C^2
k0,k1,k2,j0=sp.symbols('k0 k1 k2 j0')
Xp=v**2+4*v+4*e**2
P=2*L/m
K=P*m*(2-v)/4; A2=P**2*m**3*v*(1-e**2)/4; al=A2/m
e1=4*e*(v+2)/(m*L*(v**2-4*e**2))
mu=-v*e1/(e*(2+v)); m1=mu*m
v1=(2*e*e1+mu*(2*e**2-v-v**2))/(2+v)
P1=sp.Rational(3,2)*P**2
a1=(2*P*P1*m**3*v*(1-e**2)+3*P**2*m**2*m1*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)/4
U=(1-e**2)/(1-e*C)
Ue=sp.diff(U,e)
W2=U+v
lhs=(a1*m*(U-al)/2+A2*(A2*P-2*K))*U*W2/(m**3*L*(1-e**2)*(U-al)**2)
rhs=P/2*(-(v/2)*Ue*e1+U*v1/2)
# Q = rho(C) * S / (sqrt v (U-al) W);  Q' * sqrt v * W^3
rho=k0+k1*C+k2*C**2
rhod=sp.diff(rho,C)  # d rho/dtheta = rhod * (-S)
Uth=-e*S*U**2/(1-e**2)
Qd=(rho*C - S**2*rhod)*W2/(U-al) - rho*S*Uth*W2/(U-al)**2 - rho*S*Uth/(2*(U-al)) + j0*v*(C*W2 - S*Uth/2)
def red(x):
    x=sp.together(x)
    n=sp.expand(sp.numer(x)).subs(S**2,1-C**2)
    n=sp.expand(n)
    q=sp.Poly(n,L); r=0
    for (k,),cf in q.terms():
        r+=cf*(4/Xp)**(k//2)*L**(k%2)
    return sp.numer(sp.together(sp.expand(r)))
rn=red(lhs-rhs-Qd)
pc=sp.Poly(sp.expand(rn),C)
sol=sp.solve(pc.coeffs(),[k0,k1,k2,j0],dict=True)
print('sol',[{k:sp.factor(vv) for k,vv in s.items()} for s in sol])
import mpmath as mp
vals={e:sp.Rational(1,2),v:sp.Rational(1,4),m:sp.Rational(9,10)}
Lv=2/sp.sqrt(Xp.subs(vals))
th=sp.symbols('th')
f=((lhs-rhs)/(sp.sqrt(v)*W2**sp.Rational(3,2))).subs(vals).subs(L,Lv).subs(C,sp.cos(th))
fl=sp.lambdify(th,f,'mpmath')
print('int (lhs-rhs)/(sqrt v W^3) =', mp.quad(fl,[0,mp.pi]))
g=(lhs/(sp.sqrt(v)*W2**sp.Rational(3,2))).subs(vals).subs(L,Lv).subs(C,sp.cos(th))
print('int lhs part', mp.quad(sp.lambdify(th,g,'mpmath'),[0,mp.pi]))
