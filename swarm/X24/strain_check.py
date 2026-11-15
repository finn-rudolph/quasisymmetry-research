"""Universal symbolic 2-jet checks; run only via swarm/sw run X24."""
import sympy as s
from itertools import product

N=range(3)
eps=s.LeviCivita

def syms(prefix,n):
    return s.symbols(' '.join(f'{prefix}{i}' for i in range(n)))
def matrix(prefix):
    return s.Matrix(3,3,syms(prefix,9))
def second(prefix):
    vals={ (i,j,k):s.Symbol(f'{prefix}{i}{j}{k}') for i in N for j in N for k in range(j,3)}
    return lambda i,j,k:vals[(i,min(j,k),max(j,k))]
def cross(x,y): return s.Matrix(x).cross(s.Matrix(y))
def dot(x,y):return (s.Matrix(x).T*s.Matrix(y))[0]
def frob(x,y):return sum(x[i,j]*y[i,j] for i in N for j in N)
def curl(A):return s.Matrix([sum(eps(i,j,k)*A[k,j] for j in N for k in N) for i in N])
def check(label,e):
    z=s.cancel(s.expand(e))
    assert z==0,(label,z)
    print(label,'EXACT SYMBOLIC ZERO',flush=True)

b=s.Matrix(syms('b',3));u=s.Matrix(syms('u',3))
A=matrix('A');U=matrix('U');B2=second('B');U2=second('V')
D=s.Symbol('D');dD=s.Matrix(syms('dD',3))
h=(A+A.T)/2;Om=(A-A.T)/2;S=(U+U.T)/2
F=dot(b,b);gF=2*A.T*b
HF=s.Matrix(3,3,lambda j,k:2*sum(A[i,j]*A[i,k]+b[i]*B2(i,j,k) for i in N))
J=curl(A);om=curl(U)
dJ=s.Matrix(3,3,lambda i,l:sum(eps(i,j,k)*B2(k,j,l) for j in N for k in N))
dom=s.Matrix(3,3,lambda i,l:sum(eps(i,j,k)*U2(k,j,l) for j in N for k in N))
lapu=s.Matrix([sum(U2(i,j,j) for j in N) for i in N])
divS=s.Matrix([sum((U2(i,j,j)+U2(j,i,j))/2 for j in N) for i in N])
dS=lambda i,j,k:(U2(i,j,k)+U2(j,i,k))/2
comm=dot(lapu,gF)+2*frob(U,HF)
gR=s.Matrix([2*sum(A[i,j]*B2(i,j,k) for i in N for j in N)
    +dot(A[:,k],om)+dot(b,dom[:,k])+dD[k]*dot(b,J)
    +D*(dot(A[:,k],J)+dot(b,dJ[:,k])) for k in N])
Phi=comm+2*dot(u,gR)
dSu=s.Matrix(3,3,lambda i,j:sum(dS(i,k,j)*u[k]+S[i,k]*U[k,j] for k in N))
Op=2*(dot(divS,gF)+frob(S,HF))+4*sum(h[i,j]*b[k]*dS(i,j,k) for i,j,k in product(N,repeat=3))
Op+=8*s.trace(h*S*Om)+2*dot(J,S*J)+4*D*dot(b,S*J)+4*dot(b,S*om)+4*dot(b,curl(dSu))
e=A*u-U*b
De=s.Matrix(3,3,lambda i,k:sum(B2(i,j,k)*u[j]+A[i,j]*U[j,k]-U2(i,j,k)*b[j]-U[i,j]*A[j,k] for j in N))
d=s.trace(U);gd=s.Matrix([sum(U2(i,i,k) for i in N) for k in N])
E=J+u+D*b;DE=dJ+U+b*dD.T+D*A
brE=DE*u-U*E
Rem=-dot(gF,gd)+4*frob(h,De)+2*dot(J+D*b,brE)+2*dot(e,om)-2*D**2*dot(b,e)-2*d*dot(b,om)-2*D*F*dot(u,dD)
check('MHS raw strain identity, universal generic 2-jet',Phi-Op-Rem)

# M21 Lemma A: arbitrary harmonic chi 3-jet and arbitrary u 2-jet.
hxx,hxy,hxz,hyy,hyz=s.symbols('hxx hxy hxz hyy hyz')
H=s.Matrix([[hxx,hxy,hxz],[hxy,hyy,hyz],[hxz,hyz,-hxx-hyy]])
a,bb,c,dd,ee,ff,gg=s.symbols('kxxx kxxy kxyy kyyy kxxz kxyz kyyz')
kv={(0,0,0):a,(0,0,1):bb,(0,1,1):c,(1,1,1):dd,(0,0,2):ee,(0,1,2):ff,(1,1,2):gg,(0,2,2):-a-c,(1,2,2):-bb-dd,(2,2,2):-ee-gg}
K=lambda i,j,k:kv[tuple(sorted((i,j,k)))]
g=2*H*b
HH=s.Matrix(3,3,lambda j,k:2*sum(H[i,j]*H[i,k]+b[i]*K(i,j,k) for i in N))
DeltaQ=dot(lapu,g)+2*frob(U,HH)+4*sum(u[k]*H[i,j]*K(i,j,k) for i,j,k in product(N,repeat=3))
DEv=s.Matrix(3,3,lambda i,k:sum(K(i,j,k)*u[j]+H[i,j]*U[j,k]-U2(i,j,k)*b[j]-U[i,j]*H[j,k] for j in N))
rhs=2*(dot(divS,g)+frob(S,HH))+4*sum(H[i,j]*b[k]*dS(i,j,k) for i,j,k in product(N,repeat=3))+4*frob(H,DEv)-dot(g,gd)
check('M21 Lemma A, universal harmonic 3-jet and arbitrary u 2-jet',DeltaQ-rhs)

# Frozen-leading symbolic residual identity used by normalized theorem.
x,y,z=s.symbols('x y z');xx=(x,y,z)
be=s.Matrix(syms('B0',3));ue=s.Matrix(syms('U0',3));ge=cross(be,ue)
# Test all second-derivative symbols for E1 and E2; the identity is linear in them.
EE=s.Matrix([sum(s.Symbol(f'r{i}{j}{k}')*xx[j]*xx[k]/(1 if j!=k else 2) for j in N for k in range(j,3)) for i in N])
rr=sum(s.Symbol(f'q{j}{k}')*xx[j]*xx[k]/(1 if j!=k else 2) for j in N for k in range(j,3))
q=sum(s.Symbol(f't{j}{k}')*xx[j]*xx[k]/(1 if j!=k else 2) for j in N for k in range(j,3))
grad=lambda f:s.Matrix([s.diff(f,t) for t in xx])
div=lambda v:sum(s.diff(v[i],xx[i]) for i in N)
Curl=lambda v:curl(v.jacobian(xx))
Lap=lambda f:sum(s.diff(f,t,2) for t in xx)
BD=lambda f:dot(be,grad(f));UD=lambda f:dot(ue,grad(f))
F0=dot(be,be);C0=dot(be,ue)
# fd=F0*d, and 2a*b=-u x E+ B*d-u*E2 + grad(t) x B.
# The t contribution annihilates the Ricci contraction and is checked independently below.
fd=C0*rr-dot(ge,EE)-q
vv=-cross(ue,EE)+be*(fd/F0)-ue*rr
lhs=-dot(be,s.Matrix([Lap(vv[i]) for i in N]))+2*BD(div(vv))-2*BD(BD(fd/F0))
phi=Lap(q)-2*UD(BD(rr)-dot(be,Curl(EE)))
check('Normalized leading Ricci residual identity',lhs-phi-2*dot(ge,grad(div(EE))))
t=sum(s.Symbol(f'v{i}{j}{k}')*xx[i]*xx[j]*xx[k] for i in N for j in range(i,3) for k in range(j,3))
vt=cross(grad(t),be)
check('Pressure residual gradient-cross term cancels',-dot(be,s.Matrix([Lap(vt[i]) for i in N]))+2*BD(div(vt)))
print('All exact universal checks passed.',flush=True)
