"""Exact finite-field verification of the order4 quotient on one rational chart."""
import sys,json,os
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower,sinv
from rank_mod import rankmod
from order4_projection import columns

def detmod(A,p):
 B=np.array(A,dtype=np.int64).copy()%p;d=1
 for q in range(len(B)):
  z=np.flatnonzero(B[q:,q]);assert len(z)
  z=q+z[0]
  if z!=q:B[[q,z]]=B[[z,q]];d=-d
  v=int(B[q,q]);d=d*v%p
  if q+1<len(B):
   w=B[q+1:,q]*pow(v,-1,p)%p
   B[q+1:,q:]=(B[q+1:,q:]-w[:,None]*B[q,q:])%p
 return int(d%p)
records=[];selected=None
for p in [65537,786433]:
 tw=Tower(5,30,p,True);rng=np.random.default_rng(14)
 x=rng.integers(1,9,size=tw.nfull).astype(float);x[~tw.free]=0;x[tw.sl['sig'].start]=1
 if os.environ.get('X14_NORMALIZED_CHART','0')=='1':
  x[tw.sl['sig'].start+1]=1
  for nm in ('g2','g4','lam2','lam4','j3'):x[tw.sl[nm].start]=0
 col=columns(tw);x[col]=0;x[tw.sl['g4']]=0;x[tw.sl['lam4']]=0
 x[tw.sl['c5']]=0;x[tw.sl['j5']]=0
 D=np.zeros((tw.nfull,len(col)));D[col,np.arange(len(col))]=1
 b,A=tw.residual(x,D)
 if selected is None:
  rk,selected,_=rankmod(A.T,p,True);assert rk==len(col)
 assert len(selected)==25
 rest=[i for i in range(len(b)) if i not in selected]
 mat=A[selected];d=detmod(mat,p);assert d
 y=tw.r.mat(sinv(mat,p),-b[selected])%p
 prediction=(b+tw.r.mat(A,y))%p
 xx=x.copy();xx[col]=y;actual,_=tw.residual(xx)
 assert np.array_equal(actual,prediction)
 assert not np.any(actual[selected])
 lower=[i for i,v in enumerate(tw.labels) if v[0] in ('phi3','phi4')]
 assert len(lower)==48 and len(rest)==99
 assert np.array_equal(actual[lower],b[lower])
 record=dict(p=p,K=30,selected_rows=selected,selected_labels=[tw.labels[i] for i in selected],
  affine_columns=[int(i) for i in col],determinant=d,remaining_rows=rest,
  remaining_labels=[tw.labels[i] for i in rest],remaining_values=[int(actual[i]) for i in rest],
  y=[int(v) for v in y],input=[int(v) for v in x],nonzero_compatibility=int(np.count_nonzero(actual[rest])))
 records.append(record)
 print(json.dumps(dict(p=p,rows=len(b),affine=len(col),lower=len(lower),compatibility=len(rest),determinant=d,
  nonzero_compatibility=record['nonzero_compatibility'],checks='PASS')),flush=True)
suffix='_normalized' if os.environ.get('X14_NORMALIZED_CHART','0')=='1' else ''
json.dump(records,open('swarm/X14/runs/reduced_chart'+suffix+'.json','w'),indent=2)
