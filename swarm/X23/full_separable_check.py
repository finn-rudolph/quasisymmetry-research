"""Short independent assembly and withheld interpolation checks."""
import json,time
from pathlib import Path
from flint import nmod_mat,nmod_poly,fmpq_mat
from full_separable_pencil import build

start=time.time();records=[]
for R0,z0 in [(1,1),(2,1)]:
    S,A0,A1,scales=build(R0,z0,audit=True)
    data=json.loads(Path(f'swarm/X23/runs/full_separable_profile_{R0}_{z0}.json').read_text())
    p=data['prime'];rows=data['rows'];cols=data['columns'];poly=nmod_poly(data['coefficients'],p)
    _,rankA1=fmpq_mat([[A1[i][j] for j in cols] for i in rows]).rref()
    assert rankA1<=data['matching_bound']
    for d0 in [-1,577,p-17]:
        det=int(nmod_mat([[A0[i][j]+d0*A1[i][j] for j in cols] for i in rows],p).det())
        assert int(poly(d0))==det
    records.append(dict(R0=R0,z0=z0,rank_A1_Q=rankA1,interpolation_degree_bound=data['matching_bound'],exact_parameter_seed_residuals_zero=True,
                        independent_assembly_parameters=[0,1,7,13403],withheld_interpolation_parameters=[-1,577,p-17],passed=True))
    print('PASS',R0,z0,'seconds',time.time()-start,flush=True)
Path('swarm/X23/runs/full_separable_check.json').write_text(json.dumps(dict(records=records,seconds=time.time()-start),indent=2)+'\n')
