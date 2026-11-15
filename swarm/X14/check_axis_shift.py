"""Exact infinitesimal normalized axis-shift identity, using one extra degree."""
import sys,json
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower
records=[]
for p in [65537,786433]:
 for K in [14,16,25,30]:
  hi=Tower(5,K+1,p,True);lo=Tower(5,K,p,True);xx=hi.random(14)
  x=np.zeros(lo.nfull);v=np.zeros(lo.nfull);sigma1=xx[hi.sl['sig'].start+1]
  for nm,sz in lo.lay:
   hs=hi.sl[nm];ls=lo.sl[nm]
   x[ls]=xx[hs.start:hs.start+sz]
   if nm=='sig':weight=-1
   elif nm in ('kap','tau','q'):weight=1
   elif nm[0] in ('f','g','j'):weight=2*int(nm[1:])-1
   elif nm[0]=='c':weight=2*int(nm[1:])-2
   elif nm.startswith('lam'):weight=2*int(nm[3:])
   elif nm[0]=='P':weight=2*int(nm[1:])
   else:raise ValueError(nm)
   v[ls]=(weight*sigma1*x[ls])%p
   if sz==K+1:
    v[ls]=(v[ls]+np.arange(1,K+2)*xx[hs.start+1:hs.start+K+2])%p
  assert v[lo.sl['sig'].start]==0
  assert v[lo.sl['j1'].start]==sigma1*x[lo.sl['j1'].start]%p!=0
  lower,direction=lo.residual(x,v[:,None]);higher,_=hi.residual(xx)
  lookup={label:i for i,label in enumerate(hi.labels)}
  for i,(tag,h,k) in enumerate(lo.labels):
   assert lower[i]==higher[lookup[(tag,h,k)]]
   n=int(tag[3:]);want=((2*n-2)*sigma1*lower[i]+(k+1)*higher[lookup[(tag,h,k+1)]])%p
   assert direction[i,0]==want,(p,K,tag,h,k,direction[i,0],want)
  rec=dict(p=p,K=K,rows=len(lower),j1_direction=int(v[lo.sl['j1'].start]),status='PASS every row')
  records.append(rec);print(json.dumps(rec),flush=True)
json.dump(records,open('swarm/X14/runs/check_axis_shift.json','w'),indent=2)
