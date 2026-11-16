import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/two_pivots.json').read_text());C=fmpq_mpoly_ctx.get(D['variables'],ordering='degrevlex');es=[fmpq_mpoly(e,C) for e in D['equations']]
for j in [7,6,5,3]:
 print('VARIABLE',D['variables'][j])
 for i,e in enumerate(es):
  if e.degrees()[j]==1:
   c=e.derivative(j)
   print(i,'coefficient',str(c) if len(c)<20 else f'{len(c)} terms', 'support',[D['variables'][k] for k,d in enumerate(c.degrees()) if d],flush=True)
