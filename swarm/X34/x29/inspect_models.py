import sys,json
sys.path.insert(0,'swarm/X13')
from artifacts import read_json,equations
from flint import fmpq_mpoly_ctx,fmpq_mpoly
paths=['swarm/X29/runs/a0_s_Q_L11_compact.json','swarm/X27/runs/inv_loc_Q_L11.json','swarm/X29/runs/restart_h0_redundant_reduced.json']
for p in paths:
 d=read_json(p);C=fmpq_mpoly_ctx.get(d['variables']);es=[fmpq_mpoly(e,C) for e in equations(d)]
 print(p,d['variables'],len(es),[(len(e),int(e.total_degree()),list(e.degrees())) for e in es])
 for i,e in enumerate(es):
  if len(e)<50:print(i,str(e))
