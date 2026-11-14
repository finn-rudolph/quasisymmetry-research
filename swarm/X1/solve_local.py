"""Float64 exploratory local solve, with exact finite-field structure diagnostics elsewhere."""
import sys,time
import numpy as np
from scipy.optimize import least_squares
from exact_tower import Tower
N,K,planar,seed,maxfev=map(int,sys.argv[1:6]); planar=bool(planar)
tw=Tower(N,K,0,planar); rng=np.random.default_rng(seed); xf=np.zeros(tw.nfull)
for nm,sz in tw.lay:
    sl=tw.sl[nm]
    xf[sl]=rng.normal(size=sz)*(.1*.5**np.arange(sz) if sz==K+1 else .1)
xf[~tw.free]=0; xf[tw.sl['sig'].start]=1; xf[tw.sl['sig'].start+1]=1
xf[tw.sl['kap'].start]=1; xf[tw.sl['j1'].start]=1; xf[tw.sl['P1'].start]=1
if len(sys.argv)>6:
    d=np.load(sys.argv[6]); old=Tower(int(d['N']),int(d['K']),0,bool(d['planar']))
    x0=d['xf']
    for nm,sl in old.sl.items():
        if nm in tw.sl:
            ns=tw.sl[nm]; m=min(sl.stop-sl.start,ns.stop-ns.start)
            xf[ns.start:ns.start+m]=x0[sl.start:sl.start+m]
fixed={tw.sl['sig'].start+1,tw.sl['kap'].start,tw.sl['j1'].start,tw.sl['P1'].start}
idx=np.array([i for i in tw.ifree if i not in fixed]); D=np.zeros((tw.nfull,len(idx))); D[idx,np.arange(len(idx))]=1
r,J=tw.residual(xf,D)
# Remove exact structural zero columns using a modular sample (not floating tolerance).
mod=Tower(N,K,65537,planar); _,Jm=mod.jacobian(mod.random(seed)); live=np.any(Jm,axis=0)
live_set=set(mod.ifree[live]); idx=np.array([i for i in idx if i in live_set]); D=np.zeros((tw.nfull,len(idx))); D[idx,np.arange(len(idx))]=1
r,J=tw.residual(xf,D)
rs=1/np.maximum.reduce([np.abs(r),np.max(np.abs(J),axis=1),np.ones(len(r))])
start=time.monotonic(); calls=0; best=np.inf; cache={}

def both(x):
    global calls,best
    if 'x' in cache and np.array_equal(x,cache['x']):return cache['r'],cache['J']
    xx=xf.copy();xx[idx]=x
    r,J=tw.residual(xx,D);cache.update(x=x.copy(),r=r*rs,J=J*rs[:,None]);calls+=1
    nr=np.linalg.norm(r*rs);best=min(best,nr)
    if calls%20==1:print('eval',calls,'scaled',nr,'best',best,'raw',np.max(np.abs(r)),'sec',round(time.monotonic()-start,1),flush=True)
    return cache['r'],cache['J']
sol=least_squares(lambda x:both(x)[0],xf[idx],jac=lambda x:both(x)[1],max_nfev=maxfev,ftol=1e-14,gtol=1e-14,xtol=1e-14,x_scale='jac')
xf[idx]=sol.x;r,_=tw.residual(xf)
print('RESULT','scaled',np.linalg.norm(sol.fun),'rawmax',np.max(np.abs(r)),'optimality',sol.optimality,'evals',calls,'message',sol.message,flush=True)
name=f'swarm/X1/runs/local_N{N}_K{K}_pl{int(planar)}_s{seed}.npz'
np.savez_compressed(name,xf=xf,N=N,K=K,planar=planar,rs=rs)
