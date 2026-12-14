"""Exact coordinate and cylinder checks for indicial.md.

Run with SW_MEM_GB=1 swarm/sw run X170 swarm/X170/indicial.py.
"""
import sympy as sp

s,theta,phi=sp.symbols("s theta phi",real=True)
def scalar(name):
    return sp.Function(name)(s,theta,phi)

def checked(label,z):
    assert sp.cancel(z)==0, (label,sp.factor(z))
    print(label,"OK")

H,I,U,Vt,Vp,W,u=map(scalar,"H I U Vt Vp W u".split())
P=sp.Function("P")(s)
q=sp.Function("q")(s)
B=sp.Matrix([0,1/H,q/H])
J=I*B-sp.Matrix([0,0,P])
b=sp.Matrix([U,Vt,Vp])/H
j=sp.Matrix([I*U+P*H*u.diff(phi), I*Vt+W, I*Vp+q*W+P*H*Vt-H*(P*u).diff(s)])/H
force=H*(j.cross(B)+J.cross(b))-sp.Matrix([(P*u).diff(x) for x in (s,theta,phi)])
D=lambda y:y.diff(theta)+q*y.diff(phi)
for i,x in enumerate(("s","theta","phi")):
    checked("force "+x,force[i].subs(U,-D(u)))
div=lambda y:sum((H*y[i]).diff(x) for i,x in enumerate((s,theta,phi)))
rhs=-I.diff(s)*U-I.diff(theta)*Vt-I.diff(phi)*Vp-P*H.diff(s)*u.diff(phi)+H.diff(phi)*(P*u).diff(s)-P*(H*Vt).diff(phi)
checked("divergence identity",div(j)-I*div(b)-(D(W)-rhs))
checked("current transport",div(J)-D(I)+P*H.diff(phi))

k,l,A,C,E,D0,p=sp.symbols("k l A C E D_0 p")
R=sp.Matrix([[(k+1)*l+p*D0,-A],[-p*E+p**2*C,k*l-p*D0]])
checked("indicial determinant",R.det()-k*(k+1)*l**2+p*(A*E+D0*l)-p**2*(A*C-D0**2))

r=sp.symbols("r",positive=True)
h=sp.Function("h")(r)
f=sp.Function("f")(r)
pr=-f*f.diff(r)-2*r*h**2-r**2*h*h.diff(r)
pitch=h/f
qc=f/h
values={A:(1+qc**2/r**2)/h,D0:-qc/(h**2*r**2),C:1/(h**3*r**2),E:-h.diff(r)/(r*h**3),l:qc.diff(r)/(r*h),p:pr/(r*h)}
ratio=(p*(A*E+D0*l)-p**2*(A*C-D0**2))/l**2
checked("periodic cylinder",ratio.subs(values)-2*pitch**2*pr/(r*f**2*pitch.diff(r)**2))
