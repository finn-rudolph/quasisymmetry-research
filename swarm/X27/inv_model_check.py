"""Independent finite-field check of invariant exporter; sw run X27 only."""
import json
from pathlib import Path
import numpy as np
from inv_model import InvariantModel
from vj import Stage


def scalar(f):
    return int(f.coefficient(0)) if f else 0


results=[]
for p in (32003,32009):
    M=InvariantModel(6,['1','1','1','1','1'],prime=p)
    M.span=True
    rng=np.random.default_rng(p)
    # Independent M16 convolution vs X12 rational factorial assembly.
    # Assign all invariant coefficients arbitrarily; both computations use
    # different equation assembly paths.
    keep=M.X.copy()
    raw=rng.integers(0,p,size=M.S.nunk,dtype=np.int64)
    raw[~M.cm]=0
    M.X=[M.ctx.constant(int(v)) for v in raw]
    ref=Stage(6,p).residual(raw)
    for lev in range(1,7):
        got=np.array([scalar(f) for f in M.residual(lev)])
        assert np.array_equal(got,ref[(M.S.rowlev==lev)&M.rm]),(p,lev)
    assert not ref[~M.rm].any()
    M.X=keep
    for lev in range(3,7):M.step(lev)
    # Stage6 in this slice is solved by the constant substitutions.
    assert not M.eqs,[str(e) for e in M.eqs]
    for lev in range(1,7):assert not any(M.residual(lev)),(p,lev)
    vals={name:int(rng.integers(0,p)) for name in M.names}
    x=np.array([scalar(f.subs(vals)) for f in M.X],dtype=np.int64)
    assert not Stage(6,p).residual(x).any()
    result=dict(prime=p,stage=6,independent_raw_assembly=True,
                anti_invariant_rows_zero=True,eliminated_raw_rows_zero=True,
                independent_solution_residual_zero=True)
    print(result,flush=True);results.append(result)
Path('swarm/X27/runs/inv_model_audit.json').write_text(json.dumps(results,indent=2))
print('ALL INVARIANT MODEL CHECKS PASSED',flush=True)
