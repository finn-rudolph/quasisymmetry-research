"""Bounded-stratum affine-projected search. Constant residual weights, exact reduced derivative.
Usage: search.py seed L budget tag [guard_fraction] [perturb]
"""
import sys,time,json
import numpy as np
from scipy.optimize import least_squares
from reduced import Reduced,LowMetrics,normalize
from vj import Stage
from cont import embed,cosines
from cgn import sigma
f,L,budget,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
guard=float(sys.argv[5]) if len(sys.argv)>5 else .25
perturb=float(sys.argv[6]) if len(sys.argv)>6 else 0.
freea=len(sys.argv)>7 and sys.argv[7]=='free'
S0=Stage(9); S=Stage(L)
if f.endswith('.json'):
    with open(f) as source:X=np.array(json.load(source)['coefficients'],dtype=float)
else:X=np.load(f)
if L>9:X=embed(S0,X,S)
X=normalize(S,X)
E=Reduced(L,X,fixed1=not freea); M=LowMetrics(E.Q); y=E.z0[E.low].copy(); m0=M.values(E.z0)
anchor=np.zeros((0,S.nunk)); atarget=np.zeros(0)
if freea:
    b0=M.b@E.z0
    umap=np.zeros((3,S.nunk))
    for i,c in enumerate(S.cols):
        if c[0]=='u' and c[1]==1:umap[c[2],i]=E.Q.cs[i]
    u0=umap@E.z0
    v=np.cross(b0,u0); v/=np.linalg.norm(v)
    anchor=np.vstack([M.b,v@umap]); atarget=anchor@E.z0
sign=1 if m0[2]>=0 else -1
minimum=m0[1:]*[1,sign,1]*guard
# Retain physical constant coefficients; normalize spatial scale by ||Hess chi||=1.
# Guard penalties enforce lower bounds without choosing their values as equalities.
t0=time.time(); calls=0; cached=None; initial=None

def funjac(y):
    global calls,cached,initial
    if cached is not None and np.array_equal(cached[0],y):return cached[1:]
    r,D=E.evaluate(y); z=E.last[0]
    m=M.values(z); dm=M.jac(z,E.low)
    g=m[1:]*[1,sign,1]; dg=dm[1:]*np.array([1,sign,1])[:,None]
    hinge=np.maximum(0.,1-g/minimum)
    dh=-dg/minimum[:,None]; dh[hinge==0]=0
    # constant weight; no denominator depending on unknown high coefficients.
    rr=np.r_[r,10*(m[0]-1),10*hinge,10*(anchor@z-atarget)]
    JJ=np.vstack([D,10*dm[0],10*dh,10*anchor[:,E.low]])
    calls+=1
    if initial is None:initial=float(np.linalg.norm(r))
    if calls==1 or calls%10==0:
        print('eval',calls,'|r|',np.linalg.norm(r),'objective',np.linalg.norm(rr),'metrics',m,
              'rankA',E.last[3],'gapA',E.last[4],'maxX',np.max(np.abs(z*E.Q.cs)), 'sec',round(time.time()-t0,1),flush=True)
        np.save(f'swarm/X3/runs/{tag}_L{L}.npy',z*E.Q.cs)
    cached=(y.copy(),rr,JJ)
    return rr,JJ
if perturb:y+=np.random.default_rng(273).normal(size=y.size)*perturb
print('START',tag,'stage',L,'free',len(y),'initial metrics',m0,'guard',guard,flush=True)
res=least_squares(lambda y:funjac(y)[0],y,jac=lambda y:funjac(y)[1],method='trf',x_scale='jac',
                  max_nfev=budget,ftol=1e-13,xtol=1e-13,gtol=1e-13)
r,D=E.evaluate(res.x); z=E.last[0]; X=z*E.Q.cs; m=M.values(z)
np.save(f'swarm/X3/runs/{tag}_L{L}.npy',X)
record=dict(tag=tag,stage=L,source=f,guard=guard,freea=freea,initial=initial,weighted_residual=float(np.linalg.norm(r)),
            raw_residual=float(np.linalg.norm(S.residual(X))),max_residual=float(np.max(np.abs(S.residual(X)))),
            objective=float(np.linalg.norm(res.fun)),optimality=float(res.optimality),metrics=m.tolist(),
            sigma=float(sigma(S,X)),cosines=[float(v) for v in cosines(S,X)],calls=calls,nfev=res.nfev,
            status=int(res.status),message=res.message,seconds=time.time()-t0,maxX=float(np.max(np.abs(X))))
print('FINAL',json.dumps(record),flush=True)
record['coefficients']=X.tolist()
with open(f'swarm/X3/runs/{tag}.json','w') as out:json.dump(record,out,indent=2)
