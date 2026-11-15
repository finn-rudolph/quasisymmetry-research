import sympy as S
s,y,m,l=S.symbols('s y m l', real=True)
q=1+s*s
Y=-s*y-m*(m+1)-l*q-y*y
def d(p): return S.expand(-q*S.diff(p,s)+Y*S.diff(p,y))
R=m*m+y*y+l*q
Rp=d(R)
T=S.expand(2*(R*(R-m)+y*y*Y-l*s*q*y))
# direct defining formula: T=(2m(m-1)+2k²q+2y²)R+y R'
T=S.expand((2*m*(m-1)+2*l*q+2*y*y)*R+y*Rp)
Tp=d(T)
V=S.expand((3*R-4*m)*T+y*Tp)
D=S.expand(Tp*R-2*T*Rp)
# K=D/(T R); div condition K' - (s+3R'/2R)K -2K²=0
P=S.expand(2*d(D)*T*R-2*D*(Tp*R+T*Rp)-(2*s*R+3*Rp)*D*T-4*D*D)
# (V R / T²)'=0
Q=S.expand((d(V)*R+V*Rp)*T-2*V*R*Tp)
for name,p in [('R',R),('T',T),('D',D),('P_div',P),('Q_comm',Q)]:
 print(name, 'terms',len(S.Poly(p,s,y,m,l).terms()),'factor',S.factor(p),flush=True)
for mv in [0,1,-1,2,-2,S.Rational(1,2)]:
 for name,p in [('P',P),('Q',Q)]: print(name,'m=',mv,S.factor(p.subs(m,mv)),flush=True)
