"""Light exact stats for a single-equation directional pivot; no solver."""
import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
p=Path('swarm/X34/runs/x33_a0_nospan.json');d=json.loads(p.read_text());names=d['variables'];C=fmpq_mpoly_ctx.get(names);g=C.gens();fs=[fmpq_mpoly(s,C) for s in d['equations']]
v=[0]*8;v[5]=v[7]=1;directional=[f.derivative(5)+f.derivative(7) for f in fs]
print('derivative_stats',[(i,len(h),int(h.total_degree())) for i,h in enumerate(directional)])
sub=list(g);sub[5]=g[5]+g[7];new=[f.compose(*sub) for f in fs]
assert new[0].derivative(7).total_degree()==0
c=new[0].derivative(7).to_dict()[(0,)*8];rhs=-(new[0]-c*g[7])/c
print('pivot',0,'coefficient',c,'rhs_terms',len(rhs),'rhs_degree',rhs.total_degree())
sub2=list(g);sub2[7]=rhs
for i,f in enumerate(new):
 h=f.compose(*sub2);assert h.degrees()[7]<=0
 print('after',i,'terms',len(h),'degree',int(h.total_degree()))
