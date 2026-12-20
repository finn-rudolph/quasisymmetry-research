"""M296: the six definite P4-P5 rows (Q2,C32,Q3,C42,C43,Q4) from X312's definite flat-metric recurrence
(metricd.Definite on X151's ring with X87's sources; particular degrees, i.e. no pairs).  Saves strings."""
import sys, pickle, time
sys.path.insert(0,"swarm/X151")
from speed import raw
from swarm.X87.boozer import Sources
from swarm.X312.metricd import Definite, View
t0=time.time()
r,prev=raw(4)
print('X151 raw(4) keys:',list(prev.keys()))
m=Definite(View(r,Sources(r)),3)
m.run()
s={}
for i in (2,3,4): s.update(m.fixed(i))
names=list(r.g.keys())
idx={n:i for i,n in enumerate(names)}
for k,v in s.items():
    deg=v.degrees()
    used=[n for n in names if deg[idx[n]]>0]
    print(k,len(v),'terms; vars:',' '.join(used))
    if k in prev: print('   equals X151 raw row:',prev[k]==v)
print('derivative rules:',{k:str(v) for k,v in r.derivatives.items() if k in ('k','ki','x','nu','ni')})
pickle.dump(dict(rows={k:str(v) for k,v in s.items()},names=names),open('scratch/M296_review/drows.pkl','wb'))
print('time %.1f'%(time.time()-t0))
