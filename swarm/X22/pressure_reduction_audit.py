"""Independent exact symbolic audit of the corrected axial screw first pair."""
import sympy as s
x,y,u,v,H,T,I,R,omega,d,e=s.symbols('x y u v H T I R omega d e',nonzero=True)
J=s.Matrix([[0,-1],[1,0]]);r=s.Matrix([x,y]);Omega=J*r
h=s.Matrix([u,v]);g=-J*h;Q=u*u+v*v
avec=(-T*h+H*g)/(2*Q)
Splan=s.Matrix([[u*v/Q,(v*v-u*u)/(2*Q)],[(v*v-u*u)/(2*Q),-u*v/Q]])
Da=Splan+omega*J
assert s.simplify(Splan*h-g/2)==s.zeros(2,1)
assert s.simplify(h.dot(J*avec)-H/2)==0
Rgrad=-g/I
S0=Splan.row_join(Rgrad/2).col_join((Rgrad.T/2).row_join(s.zeros(1,1)))
B0=h.col_join(s.Matrix([I]));B1=(I*Omega).col_join(s.Matrix([-r.dot(g)]))
# W=R Omega; derivative in z forced by [ez+eps Omega,v]=0.
DW=Omega*Rgrad.T+R*J
Wz=J*avec-Da*Omega
# d(1/(2Q))=-2 J a, from grad Q=4 Q^2 J a.
zgrad=-2*J*avec-(Da.T*Omega-J*avec)
zz=-Omega.dot(Rgrad)
S1=((DW+DW.T)/2).row_join((zgrad+Wz)/2).col_join(((zgrad+Wz).T/2).row_join(s.Matrix([[zz]])))
strain=s.simplify(S1*B0+S0*B1)
print('first strain residual',list(strain));assert strain==s.zeros(3,1)
print('first divergence residual',s.simplify(s.trace(S1)));assert s.simplify(s.trace(S1))==0
# The old -r^2/2 term would add -r to zgrad, causing a nonzero z residual.
old=S1.copy()
for k in range(2):old[k,2]-=r[k]/2;old[2,k]-=r[k]/2
oldres=s.simplify(old*B0+S0*B1)
print('old incorrect first strain residual',list(oldres));assert oldres[2]==-r.dot(h)/2
# Independently derive curl B1 from harmonic symmetric D h.
Dh=s.Matrix([[d,e],[e,-d]]);Dg=-J*Dh
B1zgrad=-g-Dg*r
B1zder=J*h-Dh*Omega
curlperp=s.simplify(-J*B1zgrad+J*B1zder)
assert curlperp==s.zeros(2,1)
curl1=curlperp.col_join(s.Matrix([2*I+r.dot(g)]))
curl0=(-h).col_join(s.zeros(1,1))
force=s.simplify(curl1.cross(B0)+curl0.cross(B1))
expected=(-2*I*g).col_join(s.Matrix([-I*r.dot(h)]))
print('first force residual after delta P prime=-2I',list(s.simplify(force-expected)))
assert s.simplify(force-expected)==s.zeros(3,1)
print('CORRECTED AXIAL SCREW FIRST PAIR VERIFIED EXACTLY')
