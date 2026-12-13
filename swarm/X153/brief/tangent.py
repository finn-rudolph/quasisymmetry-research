"""Exact fixed-profile linearization of S6 Appendix E along X31 section 2."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path("rounds/R22/strategy/review").resolve()))
from rows import Disk
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

jets=[u+str(i) for i in range(7) for u in ('P','T')]
raw=Disk("s "+" ".join(jets))
k,L,n,h,s,P,T,I=raw.get("k L n h s P0 T0 I2")
raw.sigma=s
raw.tau=-2+T-n*L**2
raw.d.update(s=-n*(1+s**2-L**4)-2*L**2*T,k=k*(P+n*s),L=-L*(P+n*s))
for nm in jets:
    if nm[-1]=="6": raw.block.append(nm)
    else: raw.d[nm]=raw.g[nm[0]+str(1+int(nm[-1]))]
raw.p.update(I2=-2,b20=fmpq(5,4),b11=0,b02=-fmpq(1,4),pp=-4,
             c30=-fmpq(5,48),c12=-fmpq(31,16),c21=0,c03=0,j2=-15,I4=-fmpq(77,4))
rows=raw.compute(3)
Q=rows["Q2"]
F=raw.D(Q)
H=raw.red(rows["C32"]-k**2*h*raw.D(F)/8)
R=rows["Q3"]

# X31 frequency separated family with A=2, omega=2, J=0, nu=1.
ring=fmpq_mpoly_ctx.get(("p","y","z"))
p,y,z=ring.gens()  # p=P=sigma, y=1/k, z=k
zero=ring.constant(0)
one=ring.constant(1)
def red(f):
    return divmod(divmod(f,p**2-4*y**2+1+y**4)[1],y*z-1)[1]
def D(f):
    return red(2*(y**4-1-p**2)*f.derivative(0)-2*y*p*f.derivative(1)+2*z*p*f.derivative(2))
arc=dict(s=p,k=z,L=y,n=one,h=one,P0=p,T0=2-y**2)
for j in jets[2:]:
    arc[j]=D(arc[j[0]+str(int(j[-1])-1)])
vals=[arc.get(v,zero) for v in raw.names]
def ev(f):
    assert all(v in arc or d<=0 for v,d in zip(raw.names,f.degrees()))
    return red(f.compose(*vals))
assert ev(Q)==ev(F)==ev(H)==ev(R)==0
assert all(ev(raw.d[v])==D(arc[v]) for v in arc if v in raw.d)
names=['k','s']+jets[:6]
velocity=[D(arc[v]) for v in names]
def part(f,v):
    return ev(raw.diff(f,v)-L**2*raw.diff(f,"L")) if v=="k" else ev(raw.diff(f,v))
def grad(f):
    return [part(f,v) for v in names]
# Differentiate unrestricted equations at fixed constants before restricting
# the nominal orbit. This does not impose the ellipse ansatz on variations.
a,b,c,d=(part(f,v) for f in (F,H) for v in ('P3','T3'))
assert red(a*d-b*c)==-8*one  # P^2+T^2=3
A=[grad(raw.d[v]) for v in names[:6]]
A.append([red((d*i-b*j)/8) for i,j in zip(grad(F),grad(H))])
A.append([red((a*j-c*i)/8) for i,j in zip(grad(F),grad(H))])
def advance(row):
    return [red(D(v)+sum(e*w for e,w in zip(row,col))) for v,col in zip(row,zip(*A))]
def dot(row):
    return red(sum(e*w for e,w in zip(row,velocity)))
assert [dot(row) for row in A]==list(map(D,velocity))
q=grad(Q)
assert not any(advance(q))
dr=grad(R)
for j in range(3,7):
    for i,t in enumerate("PT"):
        v=t+str(j)
        Arow=A[6+i]
        for _ in range(3,j): Arow=advance(Arow)
        dr=[red(w+part(R,v)*e) for w,e in zip(dr,Arow)]
J=[q]
for _ in range(6):
    J.append(dr)
    dr=advance(dr)
assert not any(map(dot,J))
# In Q[sqrt(2)] at k=1, P=+sqrt(2), T=1. Embed in 2 by 2 rationals.
def block(v):
    w=v.subs(dict(y=1,z=1))
    a,b=w(0,0,0),w.derivative(0)(0,0,0)
    return ((a,2*b),(b,a))
def mat(rows):
    return fmpq_mat([[x for v in r for x in block(v)[j]] for r in rows for j in range(2)])
ranks=[mat(J[:i]).rank()//2 for i in range(1,8)]
norm=mat([row[1:] for row in J]).det()
print("X31 A=omega=2, J=0, nu=1. Q2, DQ2, H, Q3 vanish on the curve.")
print("The full tangent is in the fixed-profile kernel as an identity on the curve.")
print("Ranks from dQ, dQ3, ..., dD^5Q3 at k=1, P=sqrt(2):", ranks)
print("Norm of 7 by 7 minor (omit k) =",norm)
assert norm and ranks==list(range(1,8))
