"""Bounded exact modular linear-span probes, never a Groebner solve."""
import json,time,sys
from pathlib import Path
from flint import nmod_mpoly,nmod_mpoly_ctx,nmod_mat
from compact_model import compact
sys.path.insert(0,'swarm/X13')
from artifacts import equations
start=time.time();prime=32003
records=[]
for level in (7,8,9,10,11):
    d=json.loads(Path(f'swarm/X29/runs/h0_1_p{prime}_L{level}.json').read_text())
    c=compact(d,[('rankW','-2')]);names=c['variables']
    C=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
    fs=[nmod_mpoly(e,C) for e in equations(c)]
    fs=[f for f in fs if f]
    dd=[f.to_dict() for f in fs]
    monomials=sorted(set().union(*(set(d) for d in dd),{(0,)*len(names)}))
    A=[[int(d.get(m,0)) for m in monomials] for d in dd]
    rank=nmod_mat(A,prime).rank()
    target=[int(m==(0,)*len(names)) for m in monomials]
    aug=nmod_mat(A+[target],prime).rank()
    low=[]
    for row,f in enumerate(fs):
        active=[names[i] for i,v in enumerate(f.degrees()) if v>0]
        if all(n.startswith(('k3','k4')) for n in active):low.append(row)
    rec=dict(level=level,variables=len(names),equations=len(fs),
             terms=sum(len(f) for f in fs),max_degree=max(int(f.total_degree()) for f in fs),
             monomials=len(monomials),polynomial_span_rank=rank,span_with_one_rank=aug,
             constant_linear_certificate=(rank==aug),low34_rows=low,
             low34_degree_counts=[int(fs[i].total_degree()) for i in low])
    records.append(rec);print(rec,flush=True)
Path('swarm/X29/runs/h0_low_decision_probe.json').write_text(json.dumps(dict(prime=prime,records=records,seconds=time.time()-start),indent=2))
print('DONE',time.time()-start,flush=True)
