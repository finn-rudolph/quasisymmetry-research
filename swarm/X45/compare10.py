# Last updated 2026-11-26 22:54 by X45
"""All rational Cartesian rows against the independent M40 engine at the lifting prime."""
from audit import load,LANE,P
import sys
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_engine import Model
names,ctx,rows,om=load()
model=Model(P,10,verbose=False)
data=model.build(0,0,0,params={'ph':(1,0,0),'pg':(0,1,0),'ps':(0,0,1)},verbose=False)
assert model.validate(data,verbose=False)
mod=data['ctx']
source={n:i for i,n in enumerate(names)}
assert all(n in mod.names() for n in names)
lookup=[source.get(n) for n in mod.names()]
def reduce(f):
    return mod.from_dict({tuple(m[j] if j is not None else 0 for j in lookup):int(c.p)*pow(int(c.q),-1,P)%P
                          for m,c in f.to_dict().items()})
rr={(int(level),tuple(map(int,m))):r for level,m,r in data['inv']}
assert rows.keys()==rr.keys()
assert all(reduce(f)==rr[k] for k,f in rows.items())
print(len(rows),'full rational rows agree coefficientwise with the validated native M40 engine mod',P)
