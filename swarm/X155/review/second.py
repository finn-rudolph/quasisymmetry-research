"""Internal checks of the referee's new proposal in revolution.md.
Execute with SW_MEM_GB=2 swarm/sw run X155 swarm/X155/review/second.py
"""
import sympy as S

def check(expr):
    if S.cancel(expr) != 0:
        raise ArithmeticError(S.cancel(expr))

# Variation on the torus. Differentiate B and the coordinate basis as
# physical vectors. Components below are in the ON frame (T,C/q,N).
q,f,b,ka,mu,nu,j,a,lt,lu,ltt = S.symbols("q f b ka mu nu j a lt lu ltt")
g,gt,gtt,gttt,Q1,Q2 = S.symbols("g gt gtt gttt Q1 Q2")
F=1/(b*f)
l=F/q
A0,B0=S.symbols("A0 B0")
T,V,N=S.eye(3).columnspace()
# Variation of the coordinate basis t and u from (l N)_i.
tx=lt*N-l*(ka*T+mu*V)
ux=lu*N-q*l*(mu*T+nu*V)
Tx=A0*T+q*B0*V+tx
Kx=f*(j*q*V+ux)
solution=S.solve([Tx.dot(T),b*(Tx.dot(f*q*V)+T.dot(Kx))-a],(A0,B0))
check(solution[A0]-l*ka)
check(solution[B0]-F*(a+2*mu)/q**2)
# Normal component of derivative of the ambient T acceleration.
# t,t is geodesic on the initial torus, N.(l N)_{tt}=ltt-l|N_t|^2.
kx=ltt-l*(ka**2+mu**2)+2*(solution[A0]*ka+solution[B0]*q*mu)
check(kx-ltt-l*(ka**2+3*mu**2+2*a*mu))
H=ka/q
ellb_rate=-V.dot(Kx)/(q*f)
bxx=f*b*l*(ka*ellb_rate+kx.subs(ltt,F*(Q2-2*g*Q1+(g*g-gt)/q)))
U=H*nu/q+Q2/q+(ka**2+3*mu**2+2*a*mu)/q**2
check(bxx+H*j-F*(U-2*g*Q1/q+(g*g-gt)/q**2))
print("unit direction, pairing, normal curvature and strength variation OK")

# Use q as the meridian variable on a regular arc, with rho^2=q^2+c^2.
c,d,e,W=S.symbols("c d e W")
rho=S.sqrt(q**2+c**2)
v=q/rho
n=(e+d*q**2)/v
k=-S.diff(n,q)/S.diff(rho,q)
check(v**2*k-c**2*n/rho**3+2*d*q)
check(-c*v/rho*(k+n/rho)-c*(d-e/q**2))
check((k*c**2/rho**2-v**2*n/rho)/q+d+(e+d*c**2)/q**2-c**2*e/q**4)
P=4*(W**3-W*(1+c*c*W)*(e*W+d)**2)
check(S.diff(q**-2,q)**2*(v/S.diff(rho,q))**2*(1-n**2)-P.subs(W,q**-2))
m=c*(d-e*W)
H=-2*d
Y=(a+2*m)*W
U=S.expand(H*(-d-(e+d*c**2)*W+c**2*e*W**2)+
           (P.diff(W)-P/W)/4+H**2+W*(3*m**2+2*a*m))
assert S.degree(U,W)<=2 and S.degree(Y,W)<=2
print("meridian, mixed curvature, quartic and cancellation OK")

# Differentiate the full scalar compatibility relation as an identity
# in (W, W') modulo W'^2=P(W).  Pairs mean even part plus odd part * W'.
class Pair:
    def __init__(self,even,odd=0):
        self.even,self.odd=even,odd
    def __add__(self,b):
        return Pair(self.even+b.even,self.odd+b.odd)
    def __mul__(self,k):
        return Pair(self.even*k,self.odd*k)
    def prime(self):
        return Pair(S.diff(self.odd,W)*P+self.odd*P.diff(W)/2,
                    S.diff(self.even,W))
    def dt(self):
        return self.prime()+Pair(dt(self.even),dt(self.odd))

F,j_u,h1=S.symbols("F j_u h1")
# j and j_u are independent of the polynomial variables until differentiated.
def dt(x):
    return sum(S.diff(x,u)*z for u,z in [(F,-g*F),(g,gt),(gt,gtt),(gtt,gttt)])
L=Pair(U).prime()+Pair(W).prime().prime()*(-g)+Pair(W).prime()*(g**2-gt)
rhs=L*(-c*F)
jt=Pair(Y).prime()*(-c*F)
jut=Pair(Y).prime().prime()*(c*c*F)
leftt=jut*H+jt*(a*g)+Pair(gt*(h1+a*j))
lefttt=jut.dt()*H+jt.dt()*(a*g)+jt*(2*a*gt)+Pair(gtt*(h1+a*j))
result=rhs.dt().dt()+rhs.dt()*(-gtt/gt)+lefttt*(-1)+leftt*(gtt/gt)
poly=S.Poly(S.expand(result.even),W)
assert not poly.as_expr().has(j,h1)
assert poly.degree()==5
check(poly.LC()-24*c*F*g*(-4*c**2*e**2)**2)
print("even part at order two has degree",poly.degree(),"and leading coefficient",poly.LC())
