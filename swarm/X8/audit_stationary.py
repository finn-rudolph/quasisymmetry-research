"""Exact AD objective-Hessian audit at a saved terminal stationary point."""
import argparse
import json
import pickle
import time
import numpy as np
import jax
import jax.numpy as jnp
from vacuum_tower import TerminalTower, load, make_jac

ap=argparse.ArgumentParser()
ap.add_argument('input')
ap.add_argument('--free-amplitude',action='store_true')
args=ap.parse_args()
raw=pickle.load(open(args.input,'rb'))
a=raw['meta']['args']
fix={}
if not args.free_amplitude:
    fix[('x',0,(0,1,0))]=0
pr=TerminalTower(a['N'],a['nf'],nfp=a['nfp'],fix=fix)
p=load(args.input)
z=pr.pack(p)
f=jax.jit(lambda zz:pr.residual(pr.unpack(zz)))
r=np.array(f(z))
J=make_jac(f,len(z),chunk=16)(z)
grad=jax.grad(lambda zz:jnp.dot(f(zz),jnp.array(r)))
hv=jax.jit(lambda zz,v:jax.jvp(grad,(zz,),(v,))[1])
t0=time.monotonic()
H=np.zeros((len(z),len(z)))
for k in range(len(z)):
    v=np.zeros(len(z));v[k]=1.
    H[:,k]=np.array(hv(z,v))
    if k%100==0:
        print('HESSIAN',k,len(z),time.monotonic()-t0,flush=True)
asym=float(np.linalg.norm(H-H.T))
Q=J.T@J+(H+H.T)/2
eigen,vectors=np.linalg.eigh(Q)
scale=1/np.maximum(np.linalg.norm(J,axis=0),1e-10)
se,sv=np.linalg.eigh(Q*scale[:,None]*scale[None,:])
weak=scale*sv[:,0];weak/=np.linalg.norm(weak)
weak_j=float(np.linalg.norm(J@weak)**2)
weak_ad=float(weak@np.array(hv(z,weak)))
weak_checks=[]
for eps in (1e-3,3e-4,1e-4):
    val=float(np.dot(r,np.array(f(z+eps*weak))-2*r+np.array(f(z-eps*weak)))/eps**2)
    weak_checks.append([eps,weak_j+weak_ad,weak_j+val,abs(weak_ad-val)])
ss=np.linalg.svd(J,compute_uv=False)
g=J.T@r
rng=np.random.default_rng(751)
d=rng.normal(size=len(z));d/=np.linalg.norm(d)
ad=float(d@H@d)
checks=[]
for eps in (1e-3,3e-4,1e-4):
    fd=float(np.dot(r,np.array(f(z+eps*d))-2*r+np.array(f(z-eps*d)))/eps**2)
    checks.append([eps,ad,fd,abs(ad-fd)])
report=dict(file=args.input,nvar=len(z),F=float(np.linalg.norm(r)),
            gradient_inf=float(np.max(np.abs(g))),gradient_norm=float(np.linalg.norm(g)),
            hessian_asymmetry=asym,hessian_eigen_min=float(eigen[0]),
            hessian_eigen_max=float(eigen[-1]),negative_count=int(np.sum(eigen<-1e-12)),
            smallest_eigenvalues=[float(v) for v in eigen[:12]],
            J_smallest_singular=float(ss[-1]),directional_checks=checks,
            scaled_hessian_eigen_min=float(se[0]),scaled_hessian_eigen_max=float(se[-1]),
            weakest_direction_curvature=weak_j+weak_ad,weakest_direction_checks=weak_checks,
            elapsed=time.monotonic()-t0)
print('RESULT',json.dumps(report),flush=True)
out=args.input[:-4]+'_hessian'+('_freeamp' if args.free_amplitude else '')+'.npz'
data=dict(z=z,r=r,gradient=g,eigenvalues=eigen,lowest_vectors=vectors[:,:16])
if Q.nbytes<1500000:
    data['H']=Q
np.savez_compressed(out,**data)
