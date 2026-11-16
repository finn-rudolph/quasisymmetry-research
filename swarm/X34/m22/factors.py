import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/h_nonzero.json').read_text());C=fmpq_mpoly_ctx.get(D['variables'],ordering='degrevlex');fs=[fmpq_mpoly(s,C) for s in D['equations']]
for i,f in enumerate(fs):
 c,ff=f.factor();print(i,[(len(q),int(q.total_degree()),str(q) if len(q)<15 else 'long',int(e)) for q,e in ff],flush=True)
