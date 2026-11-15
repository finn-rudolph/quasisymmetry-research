"""Identify saved P2 background drift by exact rational harmonic multipoles."""
import json,sys
from fractions import Fraction as Q
sys.path.insert(0,'swarm/X17')
from rotation_seed import add,mul,power,derivative,ONE
from flint import fmpq,fmpq_mat
rec=json.load(open('swarm/X19/runs/directional_p2_L11.json'))
rows=rec['pitch_tangent']['potential_low']
N=10
x={(0,0,0):Q(3,5),(1,0,0):Q(1)}
y={(0,1,0):Q(1)}
z={(0,0,0):Q(4,5),(0,0,1):Q(1)}
r2=add(mul(x,x,N),mul(y,y,N),mul(z,z,N))
rr=power(r2,Q(-1,2),N)
polys=[rr]
for j in range(1,5):polys.append(derivative(polys[-1],2))
for k in range(1,6):
    a=fmpq_mat([[fmpq(str(polys[j].get(tuple(r['monomial']),Q(0)))) for j in range(k)]+[fmpq(r['value'])] for r in rows])
    rref,rank=a.rref(); piv=[next(j for j in range(k+1) if rref[i,j]) for i in range(rank)]
    print(k,rank,'consistent',k not in piv,flush=True)
    if k not in piv:
        sol=[fmpq(0)]*k
        for i,j in enumerate(piv):sol[j]=rref[i,k]
        print('coefficients of d_z^j(1/rho)',list(map(str,sol)),flush=True)
        break
from rotation_seed import scale
rr2=add(mul(x,x,N),mul(y,y,N))
grow=[z,add(scale(mul(z,z,N),2),scale(rr2,-1)),add(scale(mul(mul(z,z,N),z,N),2),scale(mul(rr2,z,N),-3))]
for pp in grow:
    basis=[rr,pp]
    a=fmpq_mat([[fmpq(str(p.get(tuple(r['monomial']),Q(0)))) for p in basis]+[fmpq(r['value'])] for r in rows])
    rref,rank=a.rref();piv=[next(j for j in range(3) if rref[i,j]) for i in range(rank)]
    print('growing',rank,2 not in piv,flush=True)
from math import comb,factorial
H={}
for r in rows:
    a,b,c=r['monomial'];val=Q(r['value'])
    for i in range(a//2+1):
        for j in range(b//2+1):
            k=i+j;m=(a-2*i,b-2*j,c+2*k)
            coef=Q((-1)**k*comb(k,i)*factorial(a)*factorial(b)*factorial(c),factorial(a-2*i)*factorial(b-2*j)*factorial(c+2*k))
            H[m]=H.get(m,Q(0))+val*coef
DH=add(mul(x,derivative(H,0),5),mul(y,derivative(H,1),5),mul(z,derivative(H,2),5))
mons=[m for m in H if 1<=sum(m)<=4]
a=fmpq_mat([[fmpq(str(H.get(m,0))),fmpq(str(rr.get(m,0))),fmpq(str(DH.get(m,0)))] for m in mons])
rref,rank=a.rref();piv=[next(j for j in range(3) if rref[i,j]) for i in range(rank)]
print('dilation solve',rank,piv)
if 2 not in piv:print('lambda,a',[str(rref[i,2]) for i in range(rank)])
from rotation_seed import integrate_gradient
invR2=power(rr2,-1,5);invr=power(r2,Q(-1,2),5)
H0=integrate_gradient([scale(mul(mul(z,x,5),mul(invR2,invr,5),5),-1),scale(mul(mul(z,y,5),mul(invR2,invr,5),5),-1),invr],5)
a=fmpq_mat([[fmpq(str(H0.get(tuple(r['monomial']),0))),fmpq(str(rr.get(tuple(r['monomial']),0))),fmpq(r['value'])] for r in rows])
rref,rank=a.rref();piv=[next(j for j in range(3) if rref[i,j]) for i in range(rank)]
print('angular plus center',rank,piv)
if 2 not in piv:print('t,1/rho coefficients',[str(rref[i,2]) for i in range(rank)])
# Verify the complete low projection through level L-2, not only saved display data.
from rotation_seed import seed_polys
from vj import Stage
Sstage=Stage(11)
chi,K,_,_=seed_polys(11,initial=(1,0))
N=11
xx={(0,0,0):Q(3,5),(1,0,0):Q(1)}; yy={(0,1,0):Q(1)}; zz={(0,0,0):Q(4,5),(0,0,1):Q(1)}
R2=add(mul(xx,xx,N),mul(yy,yy,N));rho2=add(R2,mul(zz,zz,N));invR2=power(R2,-1,N)
phi=integrate_gradient([scale(mul(yy,invR2,N),-1),mul(xx,invR2,N),{}],N)
H0=add(chi,scale(phi,-1));invrr=power(rho2,Q(-1,2),N)
a0=Q(181398528,50003910175);b0=Q(45349632,110008602385)
expected=add(scale(H0,a0),scale(invrr,b0))
full=json.load(open('swarm/X19/runs/p2_curvature_L11.json'))['tangent']
free=Sstage.R.harmonic_basis()[2]
bad=[]
for j,col in enumerate(Sstage.cols):
    if col[0]=='u' or col[1]>9:continue
    mon=free[col[2]]
    if Q(full[j][0])!=expected.get(mon,Q(0)):bad.append((col[1],mon))
print('complete levels <=9 match',not bad,'mismatches',bad[:5])
assert not bad
