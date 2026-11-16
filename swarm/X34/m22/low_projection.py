import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/h_nonzero.json').read_text());C=fmpq_mpoly_ctx.get(D['variables'],ordering='degrevlex');fs=[fmpq_mpoly(s,C) for s in D['equations']];u,t=C.gens()[:2]
for i in [7,8]:
 q,r=divmod(fs[i].derivative(5),fs[9].derivative(5));assert not r
 f=fs[i]-q*fs[9];print(i,'multiplier',q,'terms',len(f),'factor',f.factor(),flush=True)
