"""Resolve the z-linear tangent drift into intrinsic family parameters and axis gauges."""
import sys
import numpy as np
from mhs_tangent import OUT,P,S3,base,monos,series_log_unit,rank,rref,mdot
from tj import solve_affine

M=int(sys.argv[1]);L=5;N=M+3
pair,beta,B,J,p=base(N)
data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz')
Tb=data['Tb'];bl=monos(L);low=monos(L-1);ix=tuple(np.array(low).T)
idx={m:i for i,m in enumerate(bl)}
D=np.array([Tb[c*len(bl)+idx[(m[0],m[1],m[2]+1)]]*(m[2]+1)%P
            for c in range(3) for m in low])
x=1+S3.var(0,N);y=S3.var(1,N)
r=(x*x+y*y).sqrt(1);zero=S3.const(0,N)
fields=[B,[zero,zero,B[2]],[zero,zero,r*series_log_unit(r)],
        [zero,zero,r],[v.d(0) for v in B],[v.d(1) for v in B]]
E=np.array([np.concatenate([v.a[ix] for v in field]) for field in fields]).T
Cs=[]
for j in range(D.shape[1]):
    sol,rk,nf=solve_affine(E,D[:,j],np.random.default_rng(0),particular_only=True)
    assert sol is not None
    Cs.append(sol)
C=np.array(Cs).T
print('drift family rank',rank(E),'drift image',rank(D),'intrinsic image',rank(C[:3]))
rk,piv,R=rref(C[:3].T)
print('intrinsic drift basis (A_prime,alpha_prime,k_prime), mod',P,':',R[:rk].tolist())
print('family span verified exactly on B jets through degree',L-1)
