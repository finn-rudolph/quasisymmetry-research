"""Independent raw-system and checkpoint export audit, exact Q.

Run only via swarm/sw run X29. No external solver or network.
"""
import hashlib
import json
import sys
from pathlib import Path
from restart_compact import CompactProjectedModel
from model import assemble, laurent_reduce
sys.path.insert(0,'swarm/X13')
from artifacts import equations

ROOT=Path('swarm/X29/runs')


def core(path):
    d=json.loads(path.read_text())
    return dict(prime=d['prime'],stage=d['stage'],variables=d['variables'],
                equations=equations(d),ranktwo=d['ranktwo'],
                physical_low_map=d['invariant_chart']['physical_low_map'],
                inverse_relations=d['invariant_chart']['inverse_relations'])


original=core(ROOT/'restart_compact_Q_check_L7.json')
resumed=core(ROOT/'restart_compact_Q_resumed_L7.json')
preprojected=core(ROOT/'restart_projected_Q_check_L7.json')
assert original==resumed==preprojected
digest=hashlib.sha256(json.dumps(original,sort_keys=True).encode()).hexdigest()

M,kw=CompactProjectedModel.restore(ROOT/'restart_compact_Q_check_L6.checkpoint.json')
assert M.prime==0 and M.stats[-1]['level']==6
assert kw['pars']==['1']*5 and kw['free']==['s'] and kw['localize']==['s']
S,terms,linear=assemble(M.L)
assert S.cols==M.S.cols and S.rows==M.S.rows
rows=[i for i,r in enumerate(S.rows) if S.rowlev[i]<=6]
positions={r:i for i,r in enumerate(rows)}
raw=[M.ctx.constant(0) for _ in rows]
for (r,c,u),coefficient in terms.items():
    if r in positions:
        raw[positions[r]]+=M.scalar(coefficient)*M.X[c]*M.X[u]
for r,c,coefficient in linear:
    if r in positions:
        raw[positions[r]]+=M.scalar(coefficient)*M.X[c]
normalization=S.rows.index(('dot',1,0,S.R.idx[(0,0,0)]))
raw[positions[normalization]]-=1
assert not any(laurent_reduce(f,M.pairs,M.ctx) for f in raw)
assert not any(M.eqs)
record=dict(result='PASS',field='Q',compacted_resumed_original_core_identical=True,
            semantic_core_sha256=digest,raw_stage6_rows_checked=len(rows),
            all_unfiltered_original_rows_zero=True,checkpoint_exact_field_and_scope_verified=True,
            checkpoint_context_variables=len(M.names),inverse_relations=original['inverse_relations'],
            scope='a=h=k=1,r=t=s,sW!=0; finite-jet representation audit, not exclusion')
(ROOT/'restart_audit.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record,indent=2))
