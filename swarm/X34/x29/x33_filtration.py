import json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat
p=Path('swarm/X34/runs/x33_a0_nospan.json');d=json.loads(p.read_text());names=d['variables'];C=fmpq_mpoly_ctx.get(names);fs=[fmpq_mpoly(s,C) for s in d['equations']]
rows={}
for i,f in enumerate(fs):
 for j in range(len(names)):
  for m,c in f.derivative(j).to_dict().items():
   rows.setdefault((i,m),[0]*len(names))[j]=c
report=[]
for deg in range(1,5):
 rr,r=fmpq_mat([v for (i,m),v in rows.items() if sum(m)>=deg]).rref();piv=[next(j for j in range(len(names)) if rr[i,j]) for i in range(r)];basis=[]
 for k in range(len(names)):
  if k in piv:continue
  v=[0]*len(names);v[k]=1
  for i,j in enumerate(piv):v[j]=-rr[i,k]
  basis.append([str(x) for x in v])
 report.append(dict(derivative_degrees_ge=deg,rank=r,basis=basis))
print(json.dumps(dict(names=names,filtration=report),indent=2))
