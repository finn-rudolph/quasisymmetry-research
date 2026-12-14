"""Independent coordinate algebra checks of identities used in vertical.md.

Run with SW_MEM_GB=1 swarm/sw run X170 swarm/X170/vertical.py.
"""
import sympy as sp

def check(label, *expr):
    for value in expr:
        diff = sp.cancel(value)
        assert diff == 0, (label, sp.factor(diff))
    print(f"ok {label} ({len(expr)})")

v,h,d,T,a,b = sp.symbols('v h d T a b')
p,q,t,w = sp.symbols('V1 V2 V3 V4')
e,f = sp.symbols('h_E h_EE')
ct,zt = sp.symbols('C_T Z_T')
x,y,ux,uy,vx,vy,r = sp.symbols('x y ux uy vx vy R')

# Rotated at just one generic point to u=(R,0).
# a = R_x, b = R_y.  R phi_x = b + h v, R phi_y = -d-a.
U=sp.Matrix([r,0,0])
C=sp.Matrix([0,r,0])
D=sp.Matrix([r,0,v])
Z=sp.Matrix([0,0,1])
JU=sp.Matrix([[a,b,0],[b+h*v,-d-a,-h*r],[0,0,0]])
rot=sp.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
JC=rot*JU
JD=JU+Z*sp.Matrix([[vx,vy,d]])
check('brackets from Cartesian Jacobians',
      *(JD*Z+h*C-d*Z), *(JC*Z-h*(D-v*Z)),
      *(JC*D-JD*C+2*b*D-(2*a+d)*C-(2*b*v-r*vy)*Z))
check('curl, divergence, phase',
      JU[1,0]-JU[0,1]-h*v, sp.trace(JD),
      (JU*D)[1]/r-b, (JU*C)[1]/r+d+a)
# d_z = -div(-i h u) at that point
grad_h=sp.Matrix([e*v*vx,e*v*vy,e*(p+v*d)])
check('vertical divergence',
      sp.trace(rot*(h*JU+U*grad_h.T))+h*h*v-e*v*r*vy)

S=p+v*d
K=-h**2+e*T
M=(v*d-p)*T+v*(a*T+b*S)
def der(expr,table):
    return sum(sp.diff(expr,j)*dj for j,dj in table.items())

def zder(expr):
    return der(expr,{v:d,h:e*S,d:v*K,T:zt,a:-h*b,b:h*a,
                     p:q,q:t,t:w,e:f*S})

def dder(expr):
    return der(expr,{v:-p,h:0,d:h*T-q-d**2,T:2*b*S+2*a*T,
                     p:q*v,q:t*v,t:w*v,e:0})

def cder(expr):
    return der(expr,{v:T,h:e*v*T,d:zt+h*S,T:ct,e:f*v*T})

eq7=h*zt-t/2+2*h**2*v*d-e*M
check('Z D d - D Z d yields (7)',
      zder(dder(d))-dder(zder(d))+h*cder(d)-d*zder(d)-2*eq7)
zzT=e*T**2+(-2*h*e+f*T)*v**2*T+v*e*ct-2*h*(q+d**2+v**2*K)-e*S**2
check('Z C d yields (8)',
      cder(zder(d))+h*(dder(d)-v*zder(d))-zder(h*S)-zzT)
eq9=(w/2+2*h**2*q-4*h*e*S*v*d+f*(S*M-h*v**2*T**2)
      +e*((d**2+v**2*K-q)*T-2*p*zt+d*(a*T+b*S)
           +v*(-h*b*T+a*zt+h*a*S+b*(q+d**2+v**2*K))
           -h*T**2+2*h**2*v**2*T-h*v*ct+h*S**2))
check('Z of (7) after (8) yields (9)',eq9+zder(eq7)+h*zzT)

dp,k,z,ell=sp.symbols('dprime k z ell')
A=-dp-2*k+a*d
reduced={h:(dp+k+d**2)/T}
check('homogeneous comparison (10)',
      (d**2-k+d*a-h*T).subs(reduced)-A,
      ((k*z+v*d)*((d+a)*v-k*z)-h*v**2*T).subs(reduced)
      -((A+k)*v**2+k*a*z*v-k**2*z**2))
ea=sp.symbols('e_axis')
axis={v:0,p:0,a:0,h:(k+d**2)/T,q:k,zt:ea}
check('constant axis C T and curvature',
      zder(dder(T)).subs(axis),
      ((2*a+d)*ct+(2*b*v-T)*zt).subs(ct,d*ea/h).subs(axis)
      +k*ea*T/(k+d**2))
# Complex-valued calculation of Dv, with the horizontal terms paired
# in the expression for theta = e^{-icz} W_w and its conjugate.
A0,A1,C0,C1,K0,K1=sp.symbols('A0 A1 C0 C1 K0 K1')
check('constant-rate oscillator cancellation',
      (C0+K0-(A0-A1)*A0)-(C1+K1+(A0-A1)*A1)
      -((C0-A0**2+K0)-(C1-A1**2+K1)))
print("ALL OK")
