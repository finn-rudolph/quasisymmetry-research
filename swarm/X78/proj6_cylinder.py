"""Coefficient of the spin rate in C3 when the quadrupole product q is algebraic in t."""
import sympy as s

t,c,q,delta,o,og,h,f,y,w,e,j,C=s.symbols('t c q delta o og h f y w e j C',nonzero=True)
d=q/c
a=c+d-delta*t/2-y/2
b=a+delta*t
u=w-delta*t-2*(c-d)
v=e*y/q-w+delta*t+2*(c-d)
dy=2*((c-d)*w+d*e*y/q-delta*t*y/2-h+a*a+2*delta*t*c)
dq=e*y
ddq=e*dy+j*y*y
C3=(8*ddq+16*(c+d)*dq-(c*u+d*v)/t+4*q*(b*u+a*v)
    +4*q*(1/t-h)-8*q*(d*a+c*b)-2*(c*c+d*d)/t
    +(17*(d*b+c*a)-23*(d*a+c*b))/(2*t)+4*a*b/t+(5*h-f)/t
    -o*(a*b/t+2*delta*(d-c))-og*(h*(a+b)/t+2*delta*(d*a-c*b)))
p=s.Poly(C3,w,y)
coef=lambda iw,iy:s.factor(p.coeff_monomial(w**iw*y**iy))
L=(c-d)*(16*e-1/t)+4*delta*t*q
A=8*j+2*e+(4-o)/(4*t)
assert set(p.monoms())=={(1,0),(0,2),(0,1),(0,0)}
assert not s.cancel(coef(1,0)-L)
assert not s.cancel(coef(0,2)-A)
B=coef(0,1)
print('C3 = L w + A y^2 + B y + C0')
print('B =',s.collect(s.expand(B),[c,1/c]))
# a-dominant top direction with unbarred rate order < y, so B=0.
B1=s.Poly(s.cancel(B.subs({e:-(o-4)/(24*t),j:(o-4)/(24*t)})*c),c)
print('P2=P1=0 branch: [c^2,c^1,c^0] c B =',[s.factor(B1.nth(i)) for i in (2,1,0)])

# Cross-check the displayed formula against the uncollected C3 row, including
# the independent acceleration Dw, which must cancel out.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X73'))
from pole_symbols import RESIDUALS
acc=s.Symbol('acc')
def D(expr):
    return (t*y*expr.diff(t)+c*w*expr.diff(c)+e*y*expr.diff(q)+j*y*expr.diff(e)
            +acc*expr.diff(w)+dy*expr.diff(y))
env=dict(K0=1,Kb0=1/t,g0=a,gb0=b/t,Q0=t*c,Qb0=d/t,Q1=t*c*u,Qb1=d*v/t,
         Q2=t*c*(D(u)+u*u),Qb2=d/t*(D(v)+v*v),hF=h,hFF=f,omF=o,omG=og)
raw=sum(s.Rational(n,h)*s.prod(env[k]**i for k,i in m) for n,h,m in RESIDUALS['C3'])
assert s.cancel(t*raw-C3)==0
print('C3/k formula agrees identically with raw C3 including arbitrary Dw.')
