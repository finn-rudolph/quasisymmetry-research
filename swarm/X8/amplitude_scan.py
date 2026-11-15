"""Small-step continuation of stationary terminal fits in one compiled model."""
import argparse
import json
import pickle
import time
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import least_squares
from vacuum_tower import TerminalTower, load, save, metrics

ap=argparse.ArgumentParser()
ap.add_argument('input')
ap.add_argument('prefix')
ap.add_argument('targets',help='comma-separated amplitudes, traversed in order')
ap.add_argument('--step',type=float,default=.005)
ap.add_argument('--max-nfev',type=int,default=100)
ap.add_argument('--gradient-limit',type=float,default=1e-10)
args=ap.parse_args()
raw=pickle.load(open(args.input,'rb'))
a=raw['meta']['args']
pr=TerminalTower(a['N'],a['nf'],nfp=a['nfp'],fix={('x',0,(0,1,0)):0})
p=load(args.input)
amp=float(p['x'][0][0,1,0]);z=pr.pack(p)
def fun(z,anchor):
    q=pr.unpack(z)
    q['x'][0]=q['x'][0].at[0,1,0].set(anchor)
    return pr.residual(q)
fj=jax.jit(fun)
anchor_jac=jax.jit(jax.jacfwd(fun,argnums=1))
jvp=jax.jit(lambda z,anchor,V:jax.vmap(lambda v:jax.jvp(lambda zz:fun(zz,anchor),(z,),(v,))[1])(V))
eye=np.eye(len(z));chunk=16
def jac(z,anchor):
    blocks=[]
    for k in range(0,len(z),chunk):
        vv=eye[k:k+chunk];n=len(vv)
        if n<chunk:vv=np.r_[vv,np.zeros((chunk-n,len(z)))]
        blocks.append(np.array(jvp(z,anchor,vv))[:n])
    return np.concatenate(blocks,axis=0).T
t0=time.monotonic()
for target in map(float,args.targets.split(',')):
    step=args.step
    while abs(amp-target)>1e-10:
        nxt=amp+np.sign(target-amp)*min(step,abs(target-amp))
        # First-order minimizer predictor avoids leaving narrow valleys when
        # the stationary geometry varies steeply with axis amplitude.
        tangent=-np.linalg.lstsq(jac(z,amp),np.array(anchor_jac(z,amp)),rcond=1e-12)[0]
        start=z+(nxt-amp)*tangent
        sol=least_squares(lambda zz:np.array(fj(zz,nxt)),start,jac=lambda zz:jac(zz,nxt),
                          method='trf',x_scale='jac',ftol=1e-14,xtol=1e-14,gtol=1e-14,
                          max_nfev=args.max_nfev)
        change=float(np.linalg.norm(sol.x-z))
        if sol.optimality>args.gradient_limit or change>3.:
            step*=.5
            print('RETRY',json.dumps(dict(amp=nxt,F=float(np.linalg.norm(sol.fun)),
                  gradient=sol.optimality,change=change,next_step=step)),flush=True)
            if step<1e-5:
                raise RuntimeError('Stationary branch continuation unresolved at %.8g'%amp)
            continue
        amp=nxt;z=sol.x
        q=pr.unpack(jnp.array(z))
        q['x'][0]=q['x'][0].at[0,1,0].set(amp)
        meta=dict(args=dict(N=a['N'],nf=a['nf'],nfp=a['nfp'],terminal=True,amp=amp),
                  nfev=sol.nfev,status=sol.status,optimality=sol.optimality,
                  accepted_gradient_limit=args.gradient_limit,
                  elapsed=time.monotonic()-t0,change=change,**metrics(pr,q))
        save(args.prefix+'_last.pkl',q,meta)
        print('CHECKPOINT',json.dumps(meta),flush=True)
        step=min(args.step,step*1.5)
    fn=args.prefix+'_a'+str(target).replace('.','p')+'.pkl'
    save(fn,q,meta)
    print('TARGET',fn,flush=True)
print('DONE',flush=True)
