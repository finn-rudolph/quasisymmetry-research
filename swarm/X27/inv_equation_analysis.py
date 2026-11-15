"""Small exact structure report for an exported invariant system."""
import json,sys
from pathlib import Path
from flint import nmod_mpoly_ctx,nmod_mpoly
d=json.loads(Path(sys.argv[1]).read_text());names=d['variables'];p=d['prime']
C=nmod_mpoly_ctx.get(names,p,ordering='degrevlex')
eqs=[nmod_mpoly(e,C) for e in d['equations']]
report=[]
for i,e in enumerate(eqs):
    degrees=dict(zip(names,map(int,e.degrees())))
    linear=[]
    for j,name in enumerate(names):
        if degrees[name]==1:
            coeff=e.derivative(j)
            linear.append(dict(variable=name,coefficient_terms=len(coeff),
                               coefficient_degree=int(coeff.total_degree()),
                               coefficient=str(coeff) if len(coeff)<12 else None))
    report.append(dict(equation=i,terms=len(e),degree=int(e.total_degree()),degrees=degrees,linear=linear))
out=dict(source=sys.argv[1],variables=names,equations=report)
target=Path('swarm/X27/runs')/(Path(sys.argv[1]).stem+'_structure.json')
target.write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
