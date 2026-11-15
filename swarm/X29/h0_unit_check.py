"""Exact-Q full-row audit of the fixed umbilic W*(W+2)!=0 stage7 chart."""
import json,time
from pathlib import Path
from polynomial_units import PolynomialUnitModel
from model import assemble
start=time.time()
M=PolynomialUnitModel(7,['1','0','1','1','1'],[],prime=0,localize=[],relations={},
                      unit_polynomials=['rankW+2'])
M.span=True
for lev in range(3,8):
    M.step(lev)
    if lev==3:M.use_rank_chart()
assert len(M.eqs)==1,(len(M.eqs),list(map(str,M.eqs)))
C=M.ctx; iw=M.names.index('rankW'); ii=M.names.index('iv_rankW'); ip=M.names.index('iv_poly0')
W=C.gen(iw);P=W+2
assert M.linear_unit is not None and M.linear_unit[:3]==(iw,ii,ip)

def clear(f):
    f=M.reduce_units(f)
    if not f:return f
    a=int(max(0,f.degrees()[ii]));b=int(max(0,f.degrees()[ip]))
    value=C.constant(0)
    for mon,coefficient in f.to_dict().items():
        mm=list(mon);i=mm[ii];j=mm[ip];mm[ii]=mm[ip]=0
        value+=C.from_dict({tuple(mm):coefficient})*W**(a-i)*P**(b-j)
    return value
E=clear(M.eqs[0])
for guard in (W,P):
    while True:
        quotient,remainder=divmod(E,guard)
        if remainder:break
        E=quotient
assert E and not E.is_constant()
S,terms,linear=assemble(7)
assert S.cols==M.S.cols and S.rows==M.S.rows
rt={};rl={}
for (row,cc,uc),value in terms.items():rt.setdefault(row,[]).append((cc,uc,value))
for row,col,value in linear:rl.setdefault(row,[]).append((col,value))
dot0=S.rows.index(('dot',1,0,S.R.idx[(0,0,0)]))
nonzero=0
for row in range(len(S.rows)):
    value=C.constant(-1 if row==dot0 else 0)
    for cc,uc,c in rt.get(row,[]):value+=M.scalar(c)*M.X[cc]*M.X[uc]
    for col,c in rl.get(row,[]):value+=M.scalar(c)*M.X[col]
    value=clear(value)
    if value:
        nonzero+=1
        quotient,remainder=divmod(value,E)
        assert not remainder,(row,S.rows[row],len(remainder))
# Independent pivot reciprocals were verified at acceptance; repeat them.
from flint import fmpq_mpoly
for pivot in M.pivot_records:
    cp=fmpq_mpoly(pivot['coefficient'],C)
    inv=fmpq_mpoly(pivot['inverse'],C)
    assert M.reduce_units(cp*inv)==C.constant(1)
assert M.names.index('rankW') in M.protected
assert not any(p['variable']=='rankW' for p in M.pivot_records)
M.export('swarm/X29/runs/h0_unit_check_Q_L7')
report=dict(second_jet=[1,0,1,1,1],stage=7,arithmetic='Q',
            nonzero_guards=['rankW','rankW+2'],fixed_second_jet=True,
            original_rows=len(S.rows),rows_vanishing_identically=len(S.rows)-nonzero,
            remaining_rows_divisible_by_primitive_residual=nonzero,
            all_original_rows_verified_modulo_retained_equation=True,
            retained_equation=str(M.eqs[0]),primitive_cleared_equation=str(E),
            polynomial_unit_coordinates=M.polynomial_unit_coordinates,
            pivot_records=M.pivot_records,statistics=M.stats,
            rankW_protected=True,seconds=time.time()-start)
Path('swarm/X29/runs/h0_unit_check_Q.json').write_text(json.dumps(report,indent=2))
print('EXACT Q h0 W+2 CHART AUDIT PASSED',len(S.rows),'original rows;',nonzero,
      'reduce to retained principal equation; seconds',time.time()-start,flush=True)
