"""Replay saved exact rank minors and audit final X20 artifacts."""
import hashlib,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from pressure_scan import seed as continuation_seed,jacobian,diagnostics
from exceptional_seeds import rotation_seed,translation_seed

def main():
    start=time.time();count=0
    for filename in ['pressure_scan.json','exceptional_ranks.json']:
        records=json.loads(Path('swarm/X20/runs',filename).read_text())
        for rec in records:
            L,p=rec['L'],rec['prime']
            if filename=='pressure_scan.json':S,X=continuation_seed(L,p,**rec['parameters'])
            elif rec['case']=='rotation':S,X=rotation_seed(L,p)
            else:S,X=translation_seed(L,p,mu=rec['mu'])
            dg=diagnostics(S,X);assert dg==rec['seed_checks']
            A=jacobian(S,X)
            assert hashlib.sha256(A.astype('<i8').tobytes()).hexdigest()==rec['matrix_sha256']
            minor=A[np.ix_(rec['rows'],rec['columns'])]
            assert minor.shape==(rec['rank'],rec['rank'])
            det=int(nmod_mat(minor.tolist(),p).det())
            assert det==rec['determinant_residue'] and det
            count+=1
        print(f'{filename}: every saved minor replayed',flush=True)
    for case in ['rotation','translation']:
        rec=json.loads(Path(f'swarm/X20/runs/q_mixed_{case}_L10.json').read_text())
        assert (rec['jacobian_rank'],rec['mixed_augmented_rank'],rec['mixed_pure_augmented_rank'])==(900,916,917)
        assert rec['two_prime_full_Jacobian_AD_audit'] and rec['two_prime_full_Hessian_AD_audit']
    for path in Path('swarm/X20').rglob('*'):
        if not path.is_file():continue
        assert path.stat().st_size<2_000_000,str(path)
        if path.suffix=='.py':compile(path.read_text(),str(path),'exec')
        if path.suffix=='.json':json.loads(path.read_text())
    rec=dict(rank_minors_replayed=count,all_minors_passed=True,
             both_complete_Q_AD_audits_present=True,all_python_compiles=True,
             all_json_parses=True,all_artifacts_below_2MB=True,
             seconds=round(time.time()-start,3))
    Path('swarm/X20/runs/final_audit.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
