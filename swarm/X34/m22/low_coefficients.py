import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/h_nonzero.json').read_text());C=fmpq_mpoly_ctx.get(D['variables'],ordering='degrevlex');fs=[fmpq_mpoly(s,C) for s in D['equations']]
for i in [7,8,9]:
 a=fs[i].derivative(5)
 print(i,'dcoef factors',a.factor(),flush=True)
