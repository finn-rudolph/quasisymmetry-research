"""Exact-Q audit of the normalized generic invariant stage-six chart."""
import json
from pathlib import Path
from inv_all_a import AllAModel
from model import laurent_reduce

M=AllAModel(6,0,generic=True);M.span=True
for lev in range(3,7):
    M.step(lev)
    if lev==3:M.use_rank_chart()
assert not M.eqs,[str(e) for e in M.eqs]
for lev in range(1,7):
    residual=[laurent_reduce(e,M.pairs,M.ctx) for e in M.residual(lev)]
    assert not any(residual),lev
active=sorted(set(j for f in M.X for j,d in enumerate(f.degrees()) if d>0))
inverse_indices={k for j,k in M.pairs}
active_parameters=[M.names[j] for j in active if j not in inverse_indices]
result=dict(arithmetic='Q, exact rational Laurent polynomials',stage=6,
            raw_rows_zero=True,remaining_equations=0,
            independent_parameters=active_parameters,parameter_count=len(active_parameters),
            inverse_relations=[f'{M.names[j]}*{M.names[k]}=1' for j,k in M.pairs],
            symbol_denominators=M.symbol_denominators,statistics=M.stats)
assert len(active_parameters)==20,active_parameters
Path('swarm/X27/runs/inv_all_a_rational_audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2),flush=True)
print('EXACT-Q GENERIC STAGE-SIX CHART PASSED',flush=True)
