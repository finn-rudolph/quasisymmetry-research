"""Find small local control jets in float64 as seeds, never as exact evidence."""
import sys,time,math
import numpy as np
from scipy.optimize import least_squares
from exact_tower import Tower
from rank_mod import rankmod

N,K,planar,seed,maxfev=map(int,sys.argv[1:6]); planar=bool(planar)
tw=Tower(N,K,0,planar); tm=Tower(N,K,65537,planar)
meta=[]
for nm,sz in tw.lay:meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
meta=[meta[i] for i in tw.ifree]
xf=np.zeros(tw.nfull); rng=np.random.default_rng(seed)
for nm,sz in tw.lay:
    sl=tw.sl[nm]
    if sz==K+1:
        xf[sl.start:sl.start+3]=rng.normal(size=3)*.05
    else: xf[sl]=rng.normal(size=sz)*.05
xf[~tw.free]=0; xf[tw.sl['sig'].start]=1; xf[tw.sl['sig'].start+1]=1
xf[tw.sl['kap'].start]=1; xf[tw.sl['j1'].start]=1
xf[tw.sl['P1'].start]=1
# Stable modular pivot selection does not inspect a floating singular-value threshold.
_,Jm=tm.jacobian(tm.random(seed))
priority=sorted(range(tw.nx),key=lambda i:meta[i][1],reverse=True)
rk,cols,_=rankmod(Jm[:,priority],65537,True); pivots=np.array([priority[i] for i in cols])
if len(pivots)!=len(Jm):print('overdetermined square choice rank',rk,'rows',len(Jm),flush=True)
idx=tw.ifree[pivots]
rr,J=tw.jacobian(xf); J=J[:,pivots]
cn=np.maximum(np.linalg.norm(J,axis=0),1e-20); sc=1/cn
rn=np.maximum(np.linalg.norm(J*sc,axis=1),1e-20); rs=1/rn
start=time.monotonic(); best=np.inf; calls=0; cache={}
D=np.zeros((tw.nfull,len(idx))); D[idx,np.arange(len(idx))]=1

def both(x):
    global calls,best
    if 'x' in cache and np.array_equal(cache['x'],x):return cache['r'],cache['J']
    xx=xf.copy(); xx[idx]=x*sc
    r,j=tw.residual(xx,D); r=r*rs; j=j*rs[:,None]*sc
    cache.update(x=x.copy(),r=r,J=j); calls+=1
    nr=np.linalg.norm(r)
    if nr<best:best=nr
    if calls%10==1:print('eval',calls,'norm',nr,'best',best,'sec',round(time.monotonic()-start,1),flush=True)
    return r,j
sol=least_squares(lambda x:both(x)[0],xf[idx]/sc,jac=lambda x:both(x)[1],max_nfev=maxfev,ftol=1e-13,gtol=1e-13,xtol=1e-13,x_scale='jac')
xf[idx]=sol.x*sc
r,_=tw.residual(xf)
print('RESULT norm_scaled',np.linalg.norm(sol.fun),'max_raw',np.max(np.abs(r)),'optimality',sol.optimality,'calls',calls,'message',sol.message,flush=True)
np.savez_compressed(f'swarm/X1/runs/float_N{N}_K{K}_pl{int(planar)}_s{seed}.npz',xf=xf,pivots=pivots,scale=sc,row_scale=rs)
