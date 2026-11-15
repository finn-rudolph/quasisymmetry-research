"""Exact implementation audit of the 18 columns proved unused in solution_rank_bound.md."""
import sys,json
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower,harms
from operator_jacobian import operator_jacobian,differential_orders
for p in [65537,786433]:
 for K in [16,25,26,30]:
  tw=Tower(5,K,p,True);x=tw.random(14)
  rr,J=operator_jacobian(tw,x,orders=differential_orders(tw))
  slots=[tw.sl['sig'].start+K]
  slots += [tw.sl['kap'].start+k for k in [K-1,K]]
  slots += [tw.sl['g2'].start+k for k in [K-2,K-1,K]]
  slots += [tw.sl['g4'].start+k for k in range(K-7,K+1)]
  slots += [tw.sl['c5'].start+j for j,h in enumerate(harms(5,kmin=1)) if h[1]=='s']+[tw.sl['j5'].start]
  assert len(slots)==18
  lookup={c:j for j,c in enumerate(tw.ifree)}
  assert not np.any(J[:,[lookup[c] for c in slots]])
  assert set(slots)==set(tw.ifree[~np.any(J,axis=0)])
  assert tw.nx==4*K+18 and len(rr)==6*K-56
  print(json.dumps(dict(p=p,K=K,columns=tw.nx,rows=len(rr),inactive=18,status='PASS')),flush=True)
