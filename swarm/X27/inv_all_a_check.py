"""Audit generic all-a invariant chart against M16 at two primes."""
import json
from pathlib import Path
import numpy as np
from inv_all_a import AllAModel
from model import laurent_reduce
from vj import Stage

results=[]
for p in (32003,32009):
    M=AllAModel(6,p,generic=True);M.span=True
    for lev in range(3,7):
        M.step(lev)
        if lev==3:M.use_rank_chart()
    assert not M.eqs,[str(e) for e in M.eqs]
    for lev in range(1,7):
        assert not any(laurent_reduce(e,M.pairs,M.ctx) for e in M.residual(lev)),(p,lev)
    rng=np.random.default_rng(p)
    vals={name:int(rng.integers(1,p)) for name in M.names}
    for j,k in M.pairs:vals[M.names[k]]=pow(vals[M.names[j]],-1,p)
    def scalar(f):return int(f.coefficient(0)) if f else 0
    x=np.array([scalar(f.subs(vals)) for f in M.X],dtype=np.int64)
    assert not Stage(6,p).residual(x).any()
    result=dict(prime=p,stage=6,symbol_denominators=M.symbol_denominators,
                symbolic_equations_zero_after_Laurent_reduction=True,
                independent_M16_residual_zero=True,
                parameters={n:vals[n] for n in ('a','h','s','omega','rankW')})
    print(result,flush=True);results.append(result)
Path('swarm/X27/runs/inv_all_a_audit.json').write_text(json.dumps(results,indent=2))
print('ALL GENERIC INVARIANT MODEL CHECKS PASSED',flush=True)
