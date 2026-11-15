"""Replay saved nonzero minors; independently differentiate every L9 column.

No rank search or numerical thresholds.  Reads only X18 and imported M19/M16.
"""
import hashlib,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from seeds import seed,scaled_seed,diagnostics
from linearize import jacobian,directional


def main():
    t0=time.time();count=0;full=0;target=0
    for name in ['rank_certificates','scaled_rank_certificates']:
        records=json.loads(Path(f'swarm/X18/runs/{name}.json').read_text())
        for rec in records:
            L,p=rec['L'],rec['prime'];maker=scaled_seed if rec['case']=='scaled' else seed
            S,X=maker(L,p,**rec['parameters']);A=jacobian(S,X)
            assert diagnostics(S,X)==rec['seed_checks']
            assert rec['seed_checks']['residual_max']==0
            assert hashlib.sha256(A.astype('<i8').tobytes()).hexdigest()==rec['matrix_sha256']
            rr,cc=rec['rows'],rec['columns']
            assert len(rr)==len(cc)==rec['rank']
            det=int(nmod_mat(A[np.ix_(rr,cc)].tolist(),p).det())
            assert det==rec['determinant_residue'] and det
            if L>=9:
                assert rec['nullity']==5*L+13
                target+=1
            else:
                from math import comb
                assert rec['rank']==S.neq-comb(L,3)
            assert rec['two_level_fiber_dim']==L+16
            if L==9 and p==32003 and rec['case'] in ['rotation','scaled']:
                v=np.zeros(S.nunk,dtype=np.int64)
                for j in range(S.nunk):
                    v[j]=1
                    assert np.array_equal(directional(S,X,v),A[:,j]),(rec['case'],j)
                    v[j]=0
                full+=1
                print(f'Independent dual-number ALL {S.nunk} columns agree: {rec["case"]}, L9, p32003',flush=True)
            count+=1
    assert target==24 and full==2
    transfer=json.loads(Path('swarm/X18/runs/transfer_check.json').read_text())
    assert len(transfer)==16
    files=list(Path('swarm/X18').rglob('*'))
    assert all(f.stat().st_size<2_000_000 for f in files if f.is_file())
    result=dict(certificate_replays=count,target_rigidity_certificates=target,
                independent_full_jacobians=full,independent_columns=1462,
                transfer_records=len(transfer),all_artifacts_below_2MB=True,
                seconds=round(time.time()-t0,3))
    Path('swarm/X18/runs/final_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
    print('ALL X18 CERTIFICATE AND ARTIFACT AUDITS PASSED',flush=True)


if __name__=='__main__':main()
