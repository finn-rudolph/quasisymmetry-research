"""Express the Hessian in amplitude drift and angular drift, eliminating all gauges."""
import sys,json,math
import numpy as np
import sympy as sp
from fractions import Fraction
from mhs_tangent import OUT,P,S3,base,monos,series_log_unit,rank,rref,mdot,inv_mod
from tj import solve_affine

def reconstruct(x):
    x=int(x)%P
    if x==0:return '0'
    bound=math.isqrt(P//2);r0,r1=P,x;s0,s1=0,1
    while abs(r1)>bound:
        a=r0//r1;r0,r1=r1,r0-a*r1;s0,s1=s1,s0-a*s1
    return str(Fraction(r1,s1)) if s1 and abs(s1)<=bound and math.gcd(r1,s1)==1 else 'mod:'+str(x)

M=int(sys.argv[1]);L=5;N=M+3
pair,beta,B,J,p=base(N)
data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz')
ob=np.load(OUT/f'quadratic_M{M}_p{P}.npz')
piv=ob['low_pivots'];Tb=data['Tb'][:,piv]
bl=monos(L);low=monos(L-1);ix=tuple(np.array(low).T)
idx={m:i for i,m in enumerate(bl)}
D=np.array([Tb[c*len(bl)+idx[(m[0],m[1],m[2]+1)]]*(m[2]+1)%P
            for c in range(3) for m in low])
x=1+S3.var(0,N);y=S3.var(1,N);r=(x*x+y*y).sqrt(1);zero=S3.const(0,N)
fields=[B,[zero,zero,B[2]],[zero,zero,r*series_log_unit(r)],
        [zero,zero,r],[v.d(0) for v in B],[v.d(1) for v in B]]
E=np.array([np.concatenate([v.a[ix] for v in field]) for field in fields]).T
C=[]
for j in range(D.shape[1]):
    sol,rk,nf=solve_affine(E,D[:,j],np.random.default_rng(0),particular_only=True)
    assert sol is not None
    C.append(sol)
C=np.array(C).T
Lambda=C[[0,3]]
print('drift coordinates lambda=A_prime, omega=ell_prime have rank',rank(Lambda),flush=True)
Z=[]
for j in range(2):
    rhs=np.eye(2,dtype=np.int64)[:,j]
    sol,rk,nf=solve_affine(Lambda,rhs,np.random.default_rng(0),particular_only=True)
    assert sol is not None
    Z.append(sol)
Z=np.array(Z).T
results=[];forms=[]
for i,H in enumerate(ob['hessians']):
    h=mdot(Z.T,mdot(H,Z))
    factors=np.array_equal(H,mdot(Lambda.T,mdot(h,Lambda)))
    nonzero=np.argwhere(h)
    scale=inv_mod(h[tuple(nonzero[0])]) if len(nonzero) else 1
    normal=h*scale%P
    forms.append(normal)
    det=int((int(normal[0,0])*int(normal[1,1])-int(normal[0,1])*int(normal[1,0]))%P)
    disc=(-det)%P
    symbol=pow(disc,(P-1)//2,P) if disc else 0
    print('obstruction',i,'depends only on lambda,omega:',factors,
          'normalized 2x2 form',[[reconstruct(v) for v in row] for row in normal],
          'isotropic over F_p:',symbol==1,flush=True)
    results.append(dict(index=i,depends_only_on_drift=bool(factors),normal=normal.tolist(),
                        rational_guess=[[reconstruct(v) for v in row] for row in normal],
                        determinant=det,isotropic=bool(symbol==1)))
(OUT/f'physical_M{M}_p{P}.json').write_text(json.dumps(results,indent=2)+'\n')
if forms:
    coeff=np.array([[h[0,0],2*int(h[0,1])%P,h[1,1]] for h in forms],dtype=np.int64)
    t=sp.symbols('t')
    polys=[sp.Poly(int(h[0,0])+2*int(h[0,1])*t+int(h[1,1])*t*t,t,modulus=P) for h in forms]
    gcd=polys[0]
    for poly in polys[1:]:gcd=sp.gcd(gcd,poly)
    no_breaking=(gcd.degree()==0)
    no_screw=any(int(h[1,1])!=0 for h in forms)
    print('span rank of drift quadratics',rank(coeff),
          'gcd for lambda=1 has degree',gcd.degree(),flush=True)
    print('over algebraic closure: every second-order lift has lambda=0:',no_breaking,
          'and omega=0:',no_breaking and no_screw,flush=True)
    summary=dict(prime=P,M=M,span_rank=rank(coeff),gcd_degree=int(gcd.degree()),
                 all_breaking_excluded=bool(no_breaking),all_drift_excluded=bool(no_breaking and no_screw))
    (OUT/f'physical_summary_M{M}_p{P}.json').write_text(json.dumps(summary,indent=2)+'\n')
