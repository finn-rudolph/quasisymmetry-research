"""Internal exact algebra audit of the moving-frame and polynomial identities.

From the repository root:
SW_MEM_GB=1 swarm/sw run X170 swarm/X170/geometry.py
"""
import sympy as s

def check(label,*values):
    for f in values:
        e=s.cancel(f)
        if e!=0:
            raise AssertionError((label,s.factor(e)))
    print('ok',label,len(values))

def deriv(f,tab):
    return sum(s.diff(f,k)*v for k,v in tab.items())

# The bilinear dot product in (+, -, vertical) components.
def dot(x,y):
    return (x[0]*y[1]+x[1]*y[0])/2+x[2]*y[2]

p,z,r,d,a,b,pt,zt,pu,zu=s.symbols("p z r d a b pt zt pu zu")
T=(p,(1-z**2)/p,z)
W=(r*p,(2*a-2*z*(d+r*z)-r*(1-z**2))/p,d+r*z)
Tt=tuple(deriv(x,{p:pt,z:zt}) for x in T)
check('orbit metric and logarithmic derivative',
      dot(T,T)-1,dot(T,W)-a,dot(W,W)-d**2-2*a*r+r*r,
      dot(Tt,W)-pt/p*(a-r)-p*deriv(z/p,{p:pt,z:zt})*d)
P,Z=s.symbols('P Z')
rule={p:pt,z:zt,P:b*pu,Z:b*zu}
check('time derivative of Delta',
      deriv(Z-P*z/p,rule)-b*p*deriv(z/p,{p:pu,z:zu})+P*deriv(z/p,rule))
p2,z2=s.symbols('p2 z2')
check('congruence kernel', 2*dot(T,(p2,(1-z2**2)/p2,z2))
      -p/p2-p2/p+p*p2*(z/p-z2/p2)**2)

# Scalar Gauss equations along the complex pole geodesic.
d,K,b0=s.symbols('d K b0')
v=s.I*b0
c1=(K+b0**2)/(s.I*(d+1))
v2=-d*(K+s.I*c1)
check('Fermi coefficients and scalar root equation',
      v2/(d+1)-d*v**2/(d+1)**2+(1-1/(d+1)**2)*K)

# Edge products. q_ij denotes the dot product of L^i P and L^j P.
q00,q01,q02,q03,q11,q12=s.symbols('q00 q01 q02 q03 q11 q12')
a,b,c,d,ap,bp=s.symbols('a b c d ap bp')
A,G,A1,G1,A2,G2=s.symbols('A G A1 G1 A2 G2')
L={q00:2*q01,q01:q11+q02,q02:q12+q03,q11:2*q12,
   A:A1,G:G1,A1:A2,G1:G2}
def dl(f):
    return deriv(f,L)
# P_s=A P+G LP, with (LP)^2=P.L^2P.
s00=A*q00+G*q01
s10=A*q01+G*q11
s01=dl(s00)-s10
s20=A*q02+G*q12
s11=dl(s10)-s20
s02=dl(s01)-s11
check('Hamada angular equation',2*(a*q01+b*q11)-dl(a*q00+b*q01)-b*(q11-q02))
check('Hamada radial equation and edge derivative',
      (b*(s10-s01)-ap*q00-bp*q01+(ap+b*A1)*q00+(bp+b*G1)*q01).subs(q11,q02),
      (2*s11-s20-s02+A2*q00+G2*q01).subs({q11:q02,q12:q03}))
M=a*c*q00+(a*d+b*c)*q01+b*d*q11
UU=a*a*q00+2*a*b*q01+b*b*q11
VV=c*c*q00+2*c*d*q01+d*d*q11
det=a*d-b*c
check('force-free edge norms',
      UU-det/d*(a*q00+b*q01)-b/d*M,
      VV+det/b*(c*q00+d*q01)-d/b*M)
alpha,beta,delta=s.symbols('alpha beta delta')
omega_rule={a:alpha*a+beta*c,b:alpha*b+beta*d,c:delta*a,d:delta*b}
check('centered conic ratio',
      deriv(b*d/(a*c),omega_rule).subs(beta,delta*b*a/(d*c)))
# Force-free P_s=G*(c P+d LP), differentiate the dot product M.
subs={A:G*c,A1:G1*c,A2:G2*c,G:G*d,G1:G1*d,G2:G2*d}
dM=(2*a*c*s00+(a*d+b*c)*(s01+s10)+2*b*d*s11).subs(subs,simultaneous=True)
check('force-free differentiated edge',
      dM+deriv(M,omega_rule)-((alpha+2*c*G+d*G1)*M+d*G*dl(M)
                              +(beta+b*G1)*VV+delta*UU))

# Virial identity in cylindrical coordinates (omit 2 pi).
r,L,Z,R,b0,G,f,fp=s.symbols('r L Z R b0 G f fp')
Br=-Z/(L*r)
Bz=R/(L*r)
Bt=G/r
diag=(Br**2+Bt**2+Bz**2-b0**2)/2
stress=2*r*L**2*((Br**2-diag)*fp+(Bt**2-diag)*f/r)
mer=((f-r*fp)*(L**2*G**2-Z**2)+(f+r*fp)*(L**2*b0**2*r**2-R**2))/r**2
check('axisymmetric virial',stress-mer)
lg=s.symbols('lg')
check('logarithmic radial test',
      mer.subs({f:-r*lg,fp:-lg-1})-
      ((L**2*G**2-Z**2-R**2)/r+2*R**2/r-L**2*b0**2*r
       -2*lg*(L**2*b0**2*r-R**2/r)))
v=s.symbols('v')
check('Hardy square with zero boundary values',
      r*(R/r**2-2*v/r**3)**2-(R**2/r**3-4*v**2/r**5)
      +deriv(2*v**2/r**4,{v:R,r:1}))

# Average elimination in the rational transverse return test.
m,W,P,c,F,D,FF,FD,E=s.symbols('m W P c F D FF FD E')
h=m/W-2*D+P*c*F
check('transverse current elimination',
      W*(h**2-2*h*P*c*F+(P*c)**2*FF+2*h*D-2*P*c*FD)-2*P*E
      -(m**2/W-2*m*D+P**2*c**2*W*(FF-F**2)-2*P*(c*W*(FD-F*D)+E)))

# Jacobi / Riccati algebra.
A=s.Matrix(3,3,s.symbols('A:9'))
A=(A+A.T)/2
V=s.Matrix(s.symbols('V:3'))
Vt=s.Matrix(s.symbols('Vt:3'))
H=s.Matrix(3,3,s.symbols('H:9'))
check('Jacobi factorization',
      (Vt-A*V).dot(Vt-A*V)-(
          Vt.dot(Vt)+V.dot(H*V)-2*Vt.dot(A*V)-V.dot((H-A*A)*V)))
# Non-unit angular speed in radial.md.
p,H,z,a,r,d,pt,Ht,zt=s.symbols('p H z a r d pt Ht zt')
U=(p,(H-z**2)/p,z)
W=(r*p,(2*a*H-2*z*(d+r*z)-r*(H-z**2))/p,d+r*z)
rtab={p:pt,H:Ht,z:zt}
Ut=tuple(deriv(x,rtab) for x in U)
check('angular square and derivative',
      dot(U,U)-H,dot(U,W)-a*H,dot(W,W)-d**2-H*(2*a*r-r*r),
      dot(Ut,Ut)-p**2*deriv(z/p,rtab)**2-Ht*pt/p+H*(pt/p)**2)
# Radial orthogonality, using U.V=0, D V = E U and Y perpendicular to both.
ta,ft,Et,Ef,fa,Dt,beta,delta=s.symbols('tau ft Et Ef f Dt beta delta')
U2,V2,V_DV,U_DV,V_DU,U_EV,Y_DV=s.symbols('U2 V2 V_DV U_DV V_DU U_EV Y_DV')
dUV=(beta+Dt)*V2+ta*V_DV+fa*V_DU-Y_DV
dVU=(delta+Ef)*U2+ta*U_EV+fa*U_DV-Y_DV
check('radial derivative of orthogonality',
      (dUV+dVU).subs({V_DU:-U_DV,U_EV:-V_DV})-
      ((beta+Dt)*V2+(delta+Ef)*U2-2*Y_DV))
H,p0,w0,s0=s.symbols('H p_m P_n s_star')
Vtop=-H*w0**2/p0**2
check('leading determinant square and ratio',
      H*Vtop*p0**2*s0**2+H**2*w0**2*s0**2,
      H*w0*s0/Vtop**2-s0*p0**4/(H*w0**3))
# Wronskian comparison of stationary phases, clocks.md §7.
u=s.Matrix(s.symbols('u:2'))
y=s.Matrix(s.symbols('y:2'))
yt=s.Matrix(s.symbols('yt:2'))
def area(v,w):
    return v[0]*w[1]-v[1]*w[0]
check('planar variation',area(u,y)*area(y,yt)-u.dot(y)*y.dot(yt)+y.dot(y)*u.dot(yt))
print('ALL OK')
