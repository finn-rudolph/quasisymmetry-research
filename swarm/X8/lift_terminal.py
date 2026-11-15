"""Fit the extra terminal QS gauge to seed the next order (finite Fourier).

This is an affine least-squares fit, not an existence claim. The terminal
lemma permits arbitrary smooth B_N; the next stage requires constant B_N
coefficients, so this independent fit is needed before continuation.
"""
import argparse
import json
import pickle
import numpy as np
import jax
import jax.numpy as jnp
from vacuum_tower import VacuumTower, load, pad, metrics, save
from nae import make_jac

ap=argparse.ArgumentParser()
ap.add_argument('input')
ap.add_argument('out')
ap.add_argument('--nf',type=int)
ap.add_argument('--maxnorm',type=float,default=100.)
args=ap.parse_args()
raw=pickle.load(open(args.input,'rb'))
a=raw['meta']['args']
N,nf,nfp=a['N'],args.nf or a['nf'],a['nfp']
fix={'iota':0}
fix.update({('x',k):0 for k in range(N)})
fix.update({('B',k):0 for k in range(N-1)})
pr=VacuumTower(N,nf,nfp=nfp,fix=fix)
p=pad(load(args.input),pr)
p['x'][-1]=p['x'][-1]*0
p['B'][-1]=p['B'][-1]*0
z=pr.pack(p)
fun=jax.jit(lambda zz:pr.residual(pr.unpack(zz)))
b=np.array(fun(z))
A=make_jac(fun,len(z),chunk=16)(z)
rng=np.random.default_rng(826)
d=rng.normal(size=len(z))*.01
affine=float(np.max(np.abs(np.array(fun(z+d))-b-A@d)))
assert affine<1e-10
U,s,Vt=np.linalg.svd(A,full_matrices=False)
g=U.T@b
choices=[]
best=None
for cutoff in (1e-4,1e-6,1e-8,1e-10,1e-12,1e-14):
    keep=s>cutoff*s[0]
    dz=-Vt[keep].T@(g[keep]/s[keep])
    rr=np.array(fun(z+dz))
    info=dict(cutoff=cutoff,rank=int(keep.sum()),norm=float(np.linalg.norm(dz)),
              F=float(np.linalg.norm(rr)),smallest=float(s[keep][-1]))
    choices.append(info)
    if info['norm']<=args.maxnorm and (best is None or info['F']<best[0]['F']):
        best=(info,z+dz)
    print(json.dumps(info),flush=True)
if best is None:
    raise RuntimeError('No bounded top lift at this resolution')
q=pr.unpack(jnp.array(best[1]))
meta=dict(args=dict(N=N,nf=nf,nfp=nfp),chosen=best[0],affine_error=affine,
          candidates=choices,**metrics(pr,q))
save(args.out,q,meta)
print('LIFT',json.dumps(meta),flush=True)
