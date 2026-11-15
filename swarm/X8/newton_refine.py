"""Exact-objective-Hessian trust-region refinement of a terminal fit."""
import argparse
import json
import pickle
import time
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import minimize
from vacuum_tower import TerminalTower, load, save, metrics, make_jac

ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('out')
ap.add_argument('--steps',type=int,default=20)
ap.add_argument('--hchunk',type=int,default=4)
ap.add_argument('--free-amplitude',action='store_true')
args=ap.parse_args();raw=pickle.load(open(args.input,'rb'));a=raw['meta']['args']
fix={} if args.free_amplitude else {('x',0,(0,1,0)):0}
pr=TerminalTower(a['N'],a['nf'],nfp=a['nfp'],fix=fix)
p=load(args.input);z0=pr.pack(p);f=jax.jit(lambda z:pr.residual(pr.unpack(z)))
jac=make_jac(f,len(z0),chunk=16)
weighted_grad=jax.grad(lambda z,r:jnp.dot(f(z),r),argnums=0)
hv=jax.jit(lambda z,r,V:jax.vmap(lambda v:jax.jvp(lambda zz:weighted_grad(zz,r),(z,),(v,))[1])(V))
J0=jac(z0);scale=1/np.maximum(np.linalg.norm(J0,axis=0),1e-8)
cache={};t0=time.monotonic();counter=0
def model(y):
    if 'y' not in cache or not np.array_equal(cache['y'],y):
        z=z0+scale*y;r=np.array(f(z));J=jac(z)
        cache.clear();cache.update(y=y.copy(),z=z,r=r,J=J,g=J.T@r)
    return cache
def objective(y):
    m=model(y);return .5*np.dot(m['r'],m['r'])
def gradient(y):return model(y)['g']*scale
def hessian(y):
    m=model(y)
    if 'H' not in m:
        H=np.zeros((len(z0),len(z0)))
        for k in range(0,len(z0),args.hchunk):
            n=min(args.hchunk,len(z0)-k)
            V=np.zeros((args.hchunk,len(z0)))
            V[np.arange(n),k+np.arange(n)]=1
            H[:,k:k+n]=np.array(hv(m['z'],m['r'],V))[:n].T
        err=np.linalg.norm(H-H.T)
        assert err<1e-7*max(1.,np.linalg.norm(H))
        m['H']=((H+H.T)/2+m['J'].T@m['J'])*scale[:,None]*scale[None,:]
    return m['H']
def checkpoint(y):
    global counter
    counter+=1;m=model(y);q=pr.unpack(jnp.array(m['z']))
    meta=dict(args=dict(a,solver='trust-exact'),iteration=counter-1,status=0,
        optimality=float(np.max(np.abs(m['g']))),elapsed=time.monotonic()-t0,
        **metrics(pr,q))
    save(args.out,q,meta);print('CHECKPOINT',json.dumps(meta),flush=True)
start=np.zeros(len(z0));checkpoint(start)
sol=minimize(objective,start,jac=gradient,hess=hessian,method='trust-exact',
    callback=checkpoint,options=dict(maxiter=args.steps,gtol=1e-13,
                                    initial_trust_radius=.01,max_trust_radius=10.))
checkpoint(sol.x)
print('DONE',json.dumps(dict(status=int(sol.status),success=bool(sol.success),
    message=str(sol.message),niter=int(sol.nit),scaled_gradient=float(np.max(np.abs(sol.jac))))),flush=True)
