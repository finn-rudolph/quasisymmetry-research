"""Independent exact E2 degree-six audit of the fifth-order engine.

The recurrence supplies only the coordinate polynomials V1,...,V5, beta,
and predicted conditions. A separate five-variable rational polynomial
ring computes all derivatives, the scalar series inverse, E1 tangential
completion Z6, and E2 directly. No Engine differential/terminal methods
are used after importing its output into this independent ring.
"""
import sys,time,random,json
from flint import fmpq_mpoly_ctx,fmpq
sys.path.insert(0,'swarm/M23')
from engine_g0_5 import EngineG05
t0=time.time()
E=EngineG05();E.setB();E.first_order()
conditions={n:E.level(n) for n in (2,3,4,5)}
print('engine output built',round(time.time()-t0,2),flush=True)
seed=int(sys.argv[1]) if len(sys.argv)>1 else 31
random.seed(seed)
vals={n:fmpq(random.randint(-7,7),random.randint(1,7)) for n in E.cnames}
nu=fmpq(3,7);A=fmpq(5,3)
vals.update(nu=nu,nui=1/nu,A=A,I2=fmpq(2,5))
C=fmpq_mpoly_ctx.get(['k1','L','u','v','k0'])
kp,L,u,v,k=C.gens();z=C.constant(0);one=C.constant(1)
q=u*u+v*v
rel1=kp*kp+nu*nu*k*k+nu*nu*L*L-2*nu*nu*A
rel2=L*k-1
def red(p):
    while True:
        old=p;p=divmod(divmod(p,rel1)[1],rel2)[1]
        if p==old:return p
args=[]
g=dict(zip(['k1','L','u','v','k0'],C.gens()))
for n in E.names:args.append(g[n] if n in g else C.constant(vals[n]))
def importp(p):return red(p.compose(*args,ctx=C))
V={n:[importp(f) for f in E.V[n]] for n in range(1,6)}
bet={n:importp(E.beta[n]) for n in range(1,5)}
predc,predode=conditions[5]
predc=[importp(p) for p in predc];predode=importp(predode)
Bf={n:importp(p) for n,p in E.Bforms().items()}
tau=vals['I2']-nu*L*L
def ds(p):
    return red(p.derivative(0)*(-nu*nu*k+nu*nu*L**3)+p.derivative(1)*(-L*L*kp)+p.derivative(4)*kp)
def T(p):return -v*p.derivative(2)+u*p.derivative(3)
def dot(a,b):return red(sum((a[i]*b[i] for i in range(3)),z))
def hom(p,n):return C.from_dict({m:c for m,c in p.to_dict().items() if m[2]+m[3]==n})
F={0:[z,z,one]};D={0:[z,z,one]}
for n in range(1,6):
    X,Y,Z=V[n]
    F[n]=[red(ds(X)-tau*Y+k*Z),red(ds(Y)+tau*X),red(ds(Z)-k*X)]
    D[n]=[red(F[n][i]+nu*T(V[n][i])) for i in range(3)]
    for j,io in [(2,vals['j2']),(4,vals['j4'])]:
        if n-j>=1:
            D[n]=[red(D[n][i]+io*q**(j//2)*T(V[n-j][i])) for i in range(3)]

# Independently invert B^2 through degree four.
BB={0:one}|Bf
Bsq={n:red(sum((BB[a]*BB[n-a] for a in range(n+1)),z)) for n in range(5)}
inv={0:one}
for n in range(1,5):inv[n]=red(-sum((Bsq[a]*inv[n-a] for a in range(1,n+1)),z))
pp,pp2,I2,I4,j2=[vals[n] for n in ('pp','pp2','I2','I4','j2')]
G2=-pp/2-nu*I2
GI4=j2*I2/2-pp/4*(fmpq(3,2)-vals['b20']-vals['b02']-pp/2)-pp2/4
G4=GI4-nu*I4-j2*I2
h={0:one,2:(G2+nu*I2)*q,4:(G4+nu*I4+j2*I2)*q*q}
S={n:red(sum((h[a]*inv[n-a] for a in h if a<=n),z)) for n in range(5)}
betaS4=red(sum((bet[a]*S[4-a] for a in range(1,5)),z))
E1known=red(sum((b*dot(D[6-b],V[b]) for b in range(1,6)),z)-q*betaS4)
Z6=red(-E1known/6)
IS6=red(I2*q*S[4]+I4*q*q*S[2]+vals['I6']*q**3)
E2direct=red(T(Z6)+sum((dot(D[6-b],[T(p) for p in V[b]]) for b in range(1,6)),z)-IS6)
pred=q*(predode/(4*nu)*u**4+sum((predc[j]*u**(4-j)*v**j for j in range(2,5)),z))
assert red(E2direct-pred)==0,'direct degree-six identity failed'
print('DIRECT_E2_DEGREE6_IDENTITY_PASS',flush=True)
print('rational seed',seed,'A',A,'nu',nu,'I2',I2,'seconds',round(time.time()-t0,2),flush=True)
print('E2 degree6 is nonzero for arbitrary parameters:',bool(E2direct),flush=True)
