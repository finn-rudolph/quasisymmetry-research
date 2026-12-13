"""Direct Euler substitution in Q5 rows for the fast-pole tests."""
from rows import Disk

r=Disk("J X Z0 Z1 Z2 Z3 Z4 Z5 Z6 Z7 Z8 Z9 Z10 U0 U1 U2 U3 U4 U5 U6 U7 U8 U9 U10 d A B C")
J,X,Z,U,d,A,B,C=r.get("J X Z0 U0 d A B C")
n,h,k,t=r.n,r.h,r.k,r.L
r.rules.insert(0,J**2+1)
r.sigma=-X
r.tau=r.g["I2"]+n*Z
r.d.update(X=n*(1+X*X+t**4+2*t*t*Z),k=n*U*k*k,L=-n*U)
for letter in "ZU":
    for j in range(10):
        r.d[letter+str(j)]=n*k*U*r.g[letter+str(j+1)]
    r.block.append(letter+"10")
raw=r.compute(4)
Q=raw["Q2"]
D=r.D(Q)
H=r.red(raw["C32"]-k**2*h*r.D(D)/8)
def wt(f):
    return max(m[r.idx["k"]]-m[r.idx["L"]] for m in f.to_dict())
def lead(f):
    return r.coeff(f,k=wt(f),L=0)
def indicial(f):
    val={"U0":J*h/2}
    for j in range(1,11):
        val["U"+str(j)]=val["Z"+str(j)]=r.z
    g=lead(f)
    constant=r.sub(g,**val)
    coeffs=[r.sub(r.diff(g,"X"),**val)]
    for u in "UZ":
        coeffs.append(r.red(sum((r.sub(r.diff(g,u+str(j)),**val)*(-d)**j for j in range(11)),r.z)))
    return constant,coeffs
R=r.red(H-X*k**2*D/8)
V=r.red(R+5*n*(1+X**2)*k**2*Q/8)
assert {nm:wt(f) for nm,f in raw.items()}==dict(Q2=4,C32=8,Q3=9,C42=13,C43=12,Q4=14)
print("raw weights", {nm:wt(f) for nm,f in raw.items()})
assert [wt(f) for f in (H,R,V)]==[7,6,4]
print("triangular weights H,R,V = 7,6,4")
assert indicial(Q)==(r.z,[r.z,-J*n*(d-2)*(d-1)/3,r.z])
base,(dx,du,dz)=indicial(V)
assert not base and not dx and dz==n*d*(d-2)*(d-3)/16
print("indicial Q_L, V_z pass. V_L =",du)
# Only the degree-one jet of x and the degree-zero jet of z are needed.
# The former is determined by Riccati and cancels from the answer.
top=lead(Q)
assert not r.diff(top,"X") and not r.diff(top,"Z0")
assert all(r.coeff(Q,k=3).degrees()[r.idx["Z"+str(j)]]<=0 and top.degrees()[r.idx["Z"+str(j)]]<=0 for j in range(11))
vals={"U0":J*h/2+t*A+t*t*B,"X":X+2*n*J*t*(1+X**2)}
for j in range(1,11):
    vals["U"+str(j)]=(-1)**j*t*A+(-2)**j*t*t*B
    vals["Z"+str(j)]=r.z
expr=r.sub(top+t*r.coeff(Q,k=3)+t**2*r.coeff(Q,k=2),**vals)
assert not r.coeff(expr,L=0) and not r.coeff(expr,L=1)
b02,b20,b11,p=r.get("b02 b20 b11 pp")
K=b02-2*b20-p/2
test=(8-4*X**2)*K-12*b11*X+12*b20-4*A**2-18*A*X+6*p-12*X**2-1
assert r.red(-6*h*h*r.coeff(expr,L=2))==test
print("first resonance",test)
print("PASS independent fast indicial tests, no signed denominators")
