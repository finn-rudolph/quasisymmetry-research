"""Exact identities for Gardner profiles. SW_MEM_GB=1 swarm/sw run X170 swarm/X170/gardner.py"""
import sympy as sp
p,q,m,e,u,l,H=sp.symbols("p q m e u l H")
v=1-u
d=(1-e**2)*(m-e**2)
D=lambda x:(m*u+e**2*v)*x**2+2*e*l*x+v+e**2*u
N=lambda x:l*x+e*(v*x**2+u)
Q=lambda x:(1-x*x)*(1-m*x*x)
a,b=D(p),D(-q)
J=l*(v-e**2*u+(m*u-e**2*v)*p*q)+e*(v**2-m*u**2)*(p-q)
K=e*(2*e**2-m-1)
W=(m-e**4)*l*(q-p)+K+e*(1-e**2)*(1-m)*u+e*(2*m-e**2*(1+m)-(m-e**2)*(1-m)*u)*p*q
def test(x,name):
    num,den=sp.fraction(x)
    z=sp.rem(sp.expand(num),l*l-1+(1-m)*u,l)
    print(name,'OK' if z==0 else sp.factor(z),flush=True)
    assert z==0
def dot(z):
    return 2*l*z.diff(u)+(m-1)*z.diff(l)
test(N(p)*b-N(-q)*a-(p+q)*J,"sum J")
test(W.diff(p)*a-W*a.diff(p)/2+d*J,"label p derivative")
test(W.diff(q)*b-W*b.diff(q)/2-d*J,"label q derivative")
test((p+q)*(dot(W)*a*b-W*dot(a*b)/2)-d*(Q(p)*b**2-Q(q)*a**2),"material derivative")
t0={u:0,l:1}
test(W.subs(t0)-K*(1+e*p)*(1-e*q)-d*(q-p+2*e*p*q),"initial section")
Hprod=W**2-e**2*(1-m)**2*a*b
test(d*J**2+u*v*Hprod-d*l**2*a*b,"longitudinal square")
test(d*(Q(p)*b*(b-a)+Q(q)*a*(a-b))-(Hprod-d*a*b*m*(q-p)**2)*(p+q)**2,"two transverse squares")
t=sp.symbols('t')
k=sp.symbols('k')
poly=(d*t**2+2*K*t+4*e**2)
s0=1/(k-e)-1/(1+e)
test(sp.cancel(poly.subs({m:k**2,t:s0})-(1-k)**2),"axis H")
test(sp.cancel(poly.diff(t).subs({m:k**2,t:s0})-2*(1-k)*(k+e*e)),"axis H prime")
