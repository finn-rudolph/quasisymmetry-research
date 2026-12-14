"""Recover Gardner's separated energy without W by clearing denominators.
SW_MEM_GB=1 swarm/sw run X170 swarm/X170/review/energy.py
"""
from sympy.polys.rings import ring
from sympy import ZZ
R,h,p,q,m,e,t=ring("h,p,q,m,e,t",ZZ)
T=t*(1-t)
def quartic(x):
    return (1-x*x)*(1-m*x*x)
def check(name,y):
    assert not y.rem(h*h-1+(1-m)*t),name
    print("ok",name,flush=True)
def profile(x,c):
    # real numerator and common denominator, imaginary numerator rc*x'
    # from the complex profile times its conjugate.
    l=1-t+m*x*x*t
    M=(1-t)*x*x+t
    check("modulus", x*x*h*h+T*quartic(x)-M*l)
    return x*h+c*M,l+2*c*x*h+c*c*M
u,a=profile(p,e)
v,b=profile(q,-e)
A=u*b+v*a  # /ab
# Match sum of squares with old ovals, keeping their cross term fixed.
# H = N/D, shift of each old square by H-m(q-p)^2
D=(p+q)**2*a*b
N=m*(q-p)**2*D+(b-a)*(quartic(p)*b-quartic(q)*a)
def dH(x):
    return D*N.diff(x)-N*D.diff(x)
Hp,Hq=dH(p),dH(q)
check("off-diagonal", a*Hp+b*Hq)
check("diagonal", quartic(p)*b*Hp+quartic(q)*a*Hq+
      A*(2*h*dH(t)+(m-1)*dH(h)))
check("longitudinal square",A**2+N*T-h*h*D)
d=(1-e**2)*(m-e**2)
z=e*(2*e**2-m-1)
den=(1-e*q)*(1+e*p)
s=q*(1+e*p)-p*(1-e*q)
assert not (N*den**2-D*(d*s*s+2*z*s*den+4*e**2*den**2)).evaluate(t,0).evaluate(0,1)
print("ok real section")
# H_p^2 = 4(d H + e^2(1-m)^2) * (A^2 / D) / a^2
check("gradient scale",Hp**2*a**2-4*(d*N+e**2*(1-m)**2*D)*A**2*D**2)
