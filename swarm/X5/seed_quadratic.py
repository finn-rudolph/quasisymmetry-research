"""Second-order obstruction of the two extra base tangents at the exact chart seed.

Float64 CLAIM only. Uses exact AD second derivatives, projected onto the full
stage-11 Jacobian cokernel. Includes analytic-family controls and mixed terms.
"""
import time
from chart_seed import *

t0=time.time();S=mk(11,.3,free=True);S.chunk=64
y,T,info=build(S);Bk=Blocks(Stage(S));D=structure(Bk,y,base_dim=8)
V,W=lifts(Bk,D)
ua,sa,va=np.linalg.svd(D['Abt'],full_matrices=False)
Ns=va[3:].T
params=np.array([-.75,1.,1.]);P=[]
for i in range(3):
    pp=params.copy();pm=params.copy();pp[i]+=1e-5;pm[i]-=1e-5
    yp,_,_=build(S,parameters=pp);ym,_,_=build(S,parameters=pm)
    P.append((yp[Bk.cL]-ym[Bk.cL])/(2e-5))
P=np.array(P).T
uf,sf,vf=np.linalg.svd(Ns.T@(D['B6'].T@P),full_matrices=True)
E=Ns@uf
TV=V@E  # columns 0:3 family controls, 3:5 extra base directions
# Full left cokernel from structured multipliers, then orthonormalise.
ua,sa,va=np.linalg.svd(D['Af'],full_matrices=True)
Q=ua[:,233:]
ub,sb,vb=np.linalg.svd(Q.T@D['Abt'],full_matrices=True)
Q=Q@ub[:,3:]
weights=[]
for col in Q.T:
    dd=D.copy();dd['bt']=col
    ww,gg,err=multipliers(Bk,dd);weights.append(ww)
weights=np.array(weights).T
left,_=np.linalg.qr(weights)
print('Jacobian cokernel defect',np.linalg.norm(left.T@D['J']),
      'tangent defects c/full',np.linalg.norm(D['J']@TV),flush=True)
keep=np.where(Bk.St.keep)[0]
def F(x):return S.residual(x)[keep]
second=jax.jit(lambda x,v,w:jax.jvp(lambda z:jax.jvp(F,(z,),(v,))[1],(x,),(w,))[1])
qq={}
for i in range(5):
    for j in range(i,5):
        z=np.asarray(second(jnp.asarray(y),jnp.asarray(TV[:,i]),jnp.asarray(TV[:,j])))
        qq[i,j]=left.T@z
        print('pair',i,j,'projected norm',np.linalg.norm(qq[i,j]),'unprojected',np.linalg.norm(z),flush=True)
Q3=np.column_stack([qq[3,3],2*qq[3,4],qq[4,4]])
sv=np.linalg.svd(Q3,compute_uv=False)
print('transverse quadratic coefficient singular values',sv,flush=True)
angles=np.linspace(0,2*np.pi,10001)
vals=np.column_stack([np.cos(angles)**2,np.cos(angles)*np.sin(angles),np.sin(angles)**2])
norms=np.linalg.norm(Q3@vals.T,axis=0)
print('unit-circle quadratic norm min/max',norms.min(),norms.max(),flush=True)
out=os.path.join(os.path.dirname(__file__),'runs')
np.savetxt(os.path.join(out,'seed_quadratic_coefficients.txt'),Q3,fmt='%.17e')
np.savetxt(os.path.join(out,'seed_quadratic_base_directions.txt'),D['B6']@E[:,3:],fmt='%.17e')
print('END elapsed',time.time()-t0,flush=True)
