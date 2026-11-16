import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/h_nonzero.json').read_text());C=fmpq_mpoly_ctx.get(D['variables'],ordering='degrevlex');fs=[fmpq_mpoly(s,C) for s in D['equations']]
for i,f in enumerate(fs):
 print(i,'terms',len(f),'degrees',[(n,int(d)) for n,d in zip(D['variables'],f.degrees()) if d], 'joint_degree_high',max(m[3]+m[5] for m in f.monoms()),flush=True)
print('LOWEQ',str(fs[-1]),flush=True)
