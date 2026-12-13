"""Second-order transverse disk recurrence for X157. Run at the repository root:
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/brief/pilot.py
"""
import sympy as sp
x,y,k,u,up,upp,s,sp1,sp2,sp3,C,P,h,b,f,fp=sp.symbols("x y k u u1 u2 s s1 s2 s3 C P h b f f1")
a,d,e,j=sp.symbols("a d e j")
flow={k:k*u,u:up,up:upp,s:sp1,sp1:sp2,sp2:sp3,f:fp}
def D(A):
    return sum(A.diff(v)*dv for v,dv in flow.items())-b*y*A.diff(x)+h*x*A.diff(y)
tau=(C-k**2*(sp1+h+b*s**2)-b/k**2)/2
frame=sp.Matrix([[0,-tau,k],[tau,0,0],[-k,0,0]])
def L(V):
    return (V.applyfunc(D)+frame*V).applyfunc(sp.expand)
X1=sp.Matrix([x/k,k*(s*x+y),0])
H2=(h*x**2+b*y**2)/2
H3=(a*x**3+3*d*x**2*y+3*e*x*y**2+j*y**3)/6
W1=L(X1)
T2=sp.expand(-W1.dot(X1)/2)
N2=sp.expand((D(T2)+P*H2+(W1.dot(W1)-3*x**2)/2)/k)
L2=sp.expand(k*(f*x**2+sp.integrate(-x-k*(N2.diff(x)-s*N2.diff(y)),y)))
X2=sp.Matrix([N2,L2,T2])
W2=(L(X2)-H3.diff(y)*X1.diff(x)+H3.diff(x)*X1.diff(y)+sp.Matrix([0,0,P*H2])).applyfunc(sp.expand)
def curl(A,B):
    return A.diff(x).dot(B.diff(y))-A.diff(y).dot(B.diff(x))
assert sp.expand(curl(W1,X1)-C)==0
assert sp.expand(2*W2[2]+W1.dot(W1)-3*x**2)==0
R=sp.expand(curl(W2,X1)+curl(W1,X2)-(2*P-3*C)*x)
RX,RY=R.coeff(x),R.coeff(y)
assert sp.expand(RX.diff(fp)-2*k**2)==0
assert sp.expand(RX.diff(f)-4*b*s*k**2)==0
assert sp.expand(RY.diff(f)+2*b*k**2)==0
print("Riccati, norm, and second-degree terminal columns pass.")
E=u**2+(tau-C/2)**2+k**2/4
assert sp.expand((RY-4*D(E)-k**2*(d-2*e*s)).subs({b:0,j:0}))==0
print("Kernel L: R_y = 4 E' + k^2 (d - 2 e s).")
for name,rule in [('kernel L',{b:0,j:0}),('transverse',{h:0,a:0})]:
    print(name)
    for label,A in [('x',RX),('y',RY)]:
        print(label,sp.collect(sp.expand(A.subs(rule)),k))
uniform={k:1,s:0,sp1:0,sp2:0,sp3:0,u:0,up:0,upp:0,C:1,P:-1,d:0,e:0,j:0,f:0,fp:0}
for name,rule in [('radial',{b:0,h:1,a:-12}),('vertical',{b:1,h:0,a:0})]:
    assert all(sp.expand(A.subs(uniform | rule))==0 for A in (RX,RY,tau))
    print(name,"control passes.")
