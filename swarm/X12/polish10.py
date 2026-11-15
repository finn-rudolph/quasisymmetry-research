"""90-digit residual / mixed-precision Newton on a candidate stage10 jet.
Independent exact-rational assembly; hard rank-two and magnetic guards.
A small decimal residual is a numerical claim, never an exact-zero certificate.
"""
import sys,json,time
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.linalg import svd
from rational import assemble
sys.path.insert(0,'swarm/X3')
from reduced import SparseStage,LowMetrics
from newton import Model,Guards
source,tag=sys.argv[1:3];budget=int(sys.argv[3]) if len(sys.argv)>3 else 30
mp.mp.dps=90;S,terms,linear=assemble(10);Q=SparseStage(10);E=Model(source);G=Guards(E,.25)
d=json.loads(Path(source).read_text());X=[mp.mpf(str(v)) for v in d['coefficients']]
assert float(X[0])==0 and float(X[1])==0 and float(X[2])==1 and float(X[4])==0 and float(X[5])==1
free=S.R.harmonic_basis()[2];pin=next(j for j in S.chi_cols if free[S.cols[j][2]]==(1,0,1))
active=np.ones(S.nunk,bool);active[[0,1,2,4,5,pin]]=False
items=[(r,c,u,mp.mpf(v.numerator)/v.denominator) for (r,c,u),v in terms.items() if v]

def evaluate(X):
    F=[mp.mpf(0) for _ in S.rows];F[0]=-1
    for r,c,u,v in items:F[r]+=v*X[c]*X[u]
    for r,c,v in linear:F[r]+=v*X[c]
    return F

def merit(F):return mp.sqrt(mp.fsum((f*mp.mpf(float(w)))**2 for f,w in zip(F,Q.rs)))
def allowed(X):
    z=np.array([float(v) for v in X])/Q.cs
    # Spatial scale has the fixed h13 gauge during polishing, so normalize before guards.
    from reduced import normalize
    xx=normalize(S,z*Q.cs);zz=xx/Q.cs
    # Model T is only used to read low coordinates; fixed B0 is canonical.
    y=np.r_[zz[3],zz[np.flatnonzero((S.collev>1)&~E.high)]]
    return bool(np.min(G.value(y)[1:])>0),G.metrics(y).tolist()
t=time.time();hist=[];F=evaluate(X);initial=merit(F)
for it in range(budget):
    val=merit(F);raw=max(abs(f) for f in F);xf=np.array([float(v) for v in X]);J=Q.jacobian(xf/Q.cs)[:,active]
    U,s,Vt=svd(J,full_matrices=False,check_finite=False);k=int(np.sum(s>s[0]*1e-13));Ji=(Vt[:k].T/s[:k])@U[:,:k].T
    rec=dict(it=it,weighted=mp.nstr(val,18),raw=mp.nstr(raw,18),rank=k,gap=float(s[k-1]/s[0]),next=float(s[k]/s[0]) if k<len(s) else 0.,seconds=time.time()-t)
    hist.append(rec);print(json.dumps(rec),flush=True)
    if raw<mp.mpf('1e-65'):break
    step=-Ji@(np.array([float(f) for f in F])*Q.rs);dx=Q.cs[active]*step;inds=np.flatnonzero(active)
    accepted=False
    for bt in range(10):
        Y=X.copy();alpha=mp.mpf(2)**(-bt)
        for j,v in zip(inds,dx):Y[j]+=alpha*mp.mpf(float(v))
        valid,metrics=allowed(Y)
        if not valid:continue
        Fy=evaluate(Y)
        if merit(Fy)<val:X,F=Y,Fy;accepted=True;break
    if not accepted:print('NO ACCEPTED STEP',flush=True);break
F=evaluate(X);valid,metrics=allowed(X)
record=dict(stage=10,source=source,dps=mp.mp.dps,initial_weighted=mp.nstr(initial,20),weighted_residual=mp.nstr(merit(F),30),max_raw_residual=mp.nstr(max(abs(v) for v in F),30),
            metrics=metrics,guards_feasible=valid,history=hist,coefficients=[mp.nstr(v,88) for v in X],seconds=time.time()-t)
Path(f'swarm/X12/runs/{tag}.json').write_text(json.dumps(record,indent=2));print('FINAL',json.dumps({k:v for k,v in record.items() if k not in ['coefficients','history']}),flush=True)
