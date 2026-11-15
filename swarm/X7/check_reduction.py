"""Exact screw/rotation quotient identities for arbitrary H(r,v), I(r,v)."""
import sympy as s
r,v,h=s.symbols('r v h',real=True,nonzero=True)
H=s.Function('H')(r,v);I=s.Function('I')(r,v);L=r*r+h*h
dr=lambda f:s.diff(f,r)
dz=lambda f:s.diff(f,v)
dp=lambda f:-h*s.diff(f,v)
def curl(V):
    x,y,z=V
    return s.Matrix([dp(z)/r-dz(y),dz(x)-dr(z),(dr(r*y)-dp(x))/r])
def div(V):return dr(r*V[0])/r+dp(V[1])/r+dz(V[2])
gH=s.Matrix([dr(H),-h*dz(H)/r,dz(H)])
gI=s.Matrix([dr(I),-h*dz(I)/r,dz(I)])
K=s.Matrix([0,r,h]);B=(gH.cross(K)+I*K)/L
Q=-(dr(dr(H))+(1/r-2*r/L)*dr(H)+L/r**2*dz(dz(H)))+2*h*I/L
J=(gI.cross(K)+Q*K)/L
a=(dr(H)*dz(I)-dz(H)*dr(I))/r
checks={'div':div(B),'curl':curl(B)-J,'a':B.dot(gI)-a,
        'force':J.cross(B)-(Q*gH-I*gI+a*K)/L,
        'helicity':J.dot(B)-(gH.dot(gI)+I*Q)/L}
for name,value in checks.items():
    out=value.applyfunc(s.simplify) if isinstance(value,s.MatrixBase) else s.simplify(value)
    ok=out==s.zeros(*out.shape) if isinstance(out,s.MatrixBase) else out==0
    print(name,ok,flush=True);assert ok
print('Exact general rotation/screw reduction verified.',flush=True)
