"""Stationary amplitude via the envelope gradient of fully relaxed fits."""
import argparse
import json
import pickle
import time
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import least_squares, root_scalar
from vacuum_tower import TerminalTower, load, save, metrics, make_jac

ap=argparse.ArgumentParser()
ap.add_argument('input');ap.add_argument('out')
ap.add_argument('--left',type=float,default=.265)
ap.add_argument('--right',type=float,default=.270)
args=ap.parse_args()
raw=pickle.load(open(args.input,'rb'));a=raw['meta']['args']
pr=TerminalTower(a['N'],a['nf'],nfp=a['nfp'],fix={('x',0,(0,1,0)):0})
p=load(args.input);z=pr.pack(p);amp=float(p['x'][0][0,1,0])
def fun(z,anchor):
    q=pr.unpack(z);q['x'][0]=q['x'][0].at[0,1,0].set(anchor)
    return pr.residual(q)
f=jax.jit(fun)
fa=jax.jit(jax.jacfwd(fun,argnums=1))
jvp=jax.jit(lambda z,anchor,V:jax.vmap(lambda v:jax.jvp(lambda zz:fun(zz,anchor),(z,),(v,))[1])(V))
eye=np.eye(len(z));chunk=16
def jac(z,anchor):
    blocks=[]
    for k in range(0,len(z),chunk):
        vv=eye[k:k+chunk];n=len(vv)
        if n<chunk:vv=np.r_[vv,np.zeros((chunk-n,len(z)))]
        blocks.append(np.array(jvp(z,anchor,vv))[:n])
    return np.concatenate(blocks,axis=0).T
cache={amp:z.copy()};t0=time.monotonic()
def envelope(anchor):
    near=min(cache,key=lambda x:abs(x-anchor));zz=cache[near]
    dz=-np.linalg.lstsq(jac(zz,near),np.array(fa(zz,near)),rcond=1e-12)[0]
    start=zz+(anchor-near)*dz
    sol=least_squares(lambda z:np.array(f(z,anchor)),start,jac=lambda z:jac(z,anchor),
        method='trf',x_scale='jac',max_nfev=150,ftol=1e-15,xtol=1e-15,gtol=1e-14)
    if sol.optimality>1e-10:raise RuntimeError('Inner fit not stationary')
    cache[anchor]=sol.x
    q=pr.unpack(jnp.array(sol.x));q['x'][0]=q['x'][0].at[0,1,0].set(anchor)
    slope=float(np.dot(sol.fun,np.array(fa(sol.x,anchor))))
    meta=dict(args=dict(N=a['N'],nf=a['nf'],nfp=a['nfp'],terminal=True,amp=None),
        nfev=sol.nfev,status=sol.status,optimality=max(sol.optimality,abs(slope)),
        amplitude_gradient=slope,elapsed=time.monotonic()-t0,**metrics(pr,q))
    save(args.out,q,meta)
    print('CHECKPOINT',json.dumps(meta),flush=True)
    return slope
root=root_scalar(envelope,bracket=(args.left,args.right),method='brentq',xtol=2e-10)
envelope(root.root)
print('DONE',root.converged,root.root,flush=True)
