"""Exact-Q low-chart row identities, separate from modular scalar audits."""
import json
from mhs_model import MHSModel
from rank_model import RankModel

for cls,pars in [(MHSModel,'1,2,1,1,2,1,3'),(MHSModel,'1,0,-1,0,0,0,0'),(RankModel,'1,2,1,1,2,1,3')]:
    M=cls(6,pars.split(','),0)
    for lev in range(3,7):
        M.step(lev)
        if lev==3 and isinstance(M,RankModel):M.rank_chart()
    assert not M.eqs
    ri,rows=M.residual(6,True)
    assert not any(rows),[(int(j),str(f)) for j,f in zip(ri,rows) if f][:2]
    print('EXACT_Q_CHART_PASS',json.dumps(dict(model=cls.__name__,pars=pars,invariant_rows=len(rows),coordinates=len(M.names),equations_identically_zero=True)),flush=True)
print('ALL_LOW_CHARTS_EXACT_Q_PASS')
