"""Exact-Q original-row audit of the localized a0(s,w), h!=0 stage-seven chart."""
import json
from pathlib import Path
from polynomial_units import PolynomialUnitModel
from model import assemble

M = PolynomialUnitModel(7, ['0','1','1','2','1'], ['s','w'], prime=0,
                        localize=['s','w'], relations={'h':'2+w','omega':'2-s'},
                        unit_polynomials=['w+2'])
M.span=True
for lev in range(3,8):
    M.step(lev)
    if lev==3:M.use_rank_chart()
C=M.ctx
rank_relation=C.gen(M.names.index('rankW'))-4*C.gen(M.names.index('w'))
assert len(M.eqs)==1
quotient,remainder=divmod(M.eqs[0],rank_relation)
assert not remainder and quotient and quotient.is_constant()
S,terms,linear=assemble(7)
assert S.cols==M.S.cols and S.rows==M.S.rows
row_terms={};row_linear={}
for (row,cc,uc),v in terms.items():row_terms.setdefault(row,[]).append((cc,uc,v))
for row,cc,v in linear:row_linear.setdefault(row,[]).append((cc,v))
dot0=S.rows.index(('dot',1,0,S.R.idx[(0,0,0)]))
for row in range(len(S.rows)):
    val=C.constant(-1 if row==dot0 else 0)
    for cc,uc,v in row_terms.get(row,[]):val+=M.scalar(v)*M.X[cc]*M.X[uc]
    for cc,v in row_linear.get(row,[]):val+=M.scalar(v)*M.X[cc]
    assert not M.reduce_units(val),(row,S.rows[row])
# Runtime checks cp*inverse=1 for every accepted pivot; records retain
# the exact coefficients for independent replay.
assert M.ranktwo()==4*C.gen(M.names.index('w'))
record=dict(arithmetic='Q, exact localized polynomial identities',stage=7,
            original_row_count=len(S.rows),all_original_rows_zero=True,
            physical_low_map=M.physical_low_map,
            nonzero_guards=['s','w','w+2'],ranktwo='4*w',
            remaining_equations=[str(e) for e in M.eqs],
            unit_relations=[str(f*C.gen(iv)-1) for f,iv in M.extra_units],
            statistics=M.stats,pivot_records=M.pivot_records)
Path('swarm/X29/runs/polynomial_units_check_Q.json').write_text(json.dumps(record,indent=2))
print('EXACT Q STAGE7 POLYNOMIAL-UNIT AUDIT PASSED:',len(S.rows),'original rows',flush=True)
