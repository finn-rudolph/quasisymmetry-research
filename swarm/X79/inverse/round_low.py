"""Derive the degree-four invariant necessary condition for a round axis, alpha=1."""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axis'))
from design import Poly, mon, inverse_radius
from jordan import poisson
g,h,j,v,c,e=sp.symbols('g h j v c e',real=True)
Poly.scalar=staticmethod(sp.sympify)
Poly.degree=4
R,Ri=mon(1)+mon(1,1),inverse_radius()
w2=mon(sp.Rational(1,2),2,0)+mon(sp.Rational(1,2),0,2)
w3=mon(c,3)+mon(e,2,1)+mon((1-2*v-6*c)/2,1,2)-mon(e/3,0,3)

def az(w,order,A,Z,hfresh):
    q,r=w.dx(),w.dy()
    A=A+(R*(r*r*(A.dx()-1)-q*r*(A.dy()+Z.dx())+q*q*(Z.dy()+1))*g).hom(order)
    Z=Z+(-A.dx()-Ri*A).hom(order-1).int_y()+mon(hfresh,order)
    return A,Z

def twist(w,A,Z,degree):
    q,r=w.dx(),w.dy()
    common=A.dy()+Z.dx()
    return ((Ri*(q*common-2*r*(A.dx()-1))).dy()
            -(Ri*(-r*common+2*q*(Z.dy()+1))).dx()).hom(degree)
w=w2+w3
A,Z=az(w,2,Poly(),mon(h,1),j)
eq=twist(w,A,Z,1)
sol=sp.solve(list(eq.values()),(c,e),dict=True)[0]
w=Poly((k,sp.factor(t.subs(sol))) for k,t in w.items())
q,r=w.dx(),w.dy()
slope=(q*q+r*r)*g
# The S1 and harmonic W4 columns have zero projected response at a round axis.
rhs=(Ri*q+2*(1+slope)-v*(R*R-1-slope)).hom(2)
w+=poisson(4,rhs)
A,Z=az(w,3,A,Z,0)
eq=twist(w,A,Z,2)
res=sp.factor(eq.dx().dx().get((0,0),0)+eq.dy().dy().get((0,0),0))
print('W3 radial and mixed coefficients:',{str(x):str(sp.factor(y)) for x,y in sol.items()})
print('projected residual:',res)
print('coefficient on V0:',sp.factor(sp.diff(res,v)))
print('at h=0:',sp.factor(res.subs(h,0)))
