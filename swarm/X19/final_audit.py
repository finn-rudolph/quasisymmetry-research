"""Small artifact and exact saved-matrix audit; run through swarm/sw run X19."""
import ast
import json
from pathlib import Path
from fractions import Fraction as Q
from flint import fmpq, fmpq_mat

root=Path('swarm/X19')
for path in root.glob('*.py'):
    ast.parse(path.read_text(),filename=str(path))
assert all(p.stat().st_size<=2_000_000 for p in root.rglob('*') if p.is_file())
out={'python_scripts_parsed':len(list(root.glob('*.py'))),'files_below_2MB':True,'stages':[]}
for L in [10,11,12]:
    rec=json.loads((root/'runs'/f'directional_L{L}.json').read_text())
    bs=[fmpq_mat(b) for b in rec['mixed_blocks']]
    qc=fmpq_mat(rec['quadratic_block'])
    union=fmpq_mat([[b[i,j] for b in bs for j in range(b.ncols())] for i in range(bs[0].nrows())])
    allc=fmpq_mat([[union[i,j] for j in range(union.ncols())]+[qc[i,j] for j in range(6)] for i in range(union.nrows())])
    stack=fmpq_mat([row for b in rec['mixed_blocks'] for row in b])
    assert union.rref()[1]==rec['mixed_union_rank']
    assert allc.rref()[1]==rec['mixed_union_rank']+6
    assert stack.rref()[1]==rec['TN_dimension']-rec['common_mixed_kernel_dim']
    assert rec['jacobian_rank']==rec['nunk']-rec['TN_dimension']-3
    for test in rec['directional_tests']:
        w=[fmpq(t) for t in test['direction']]
        C=sum((bs[i]*w[i] for i in range(3)),fmpq_mat(bs[0].nrows(),bs[0].ncols()))
        assert C.rref()[1]==test['mixed_rank']
    out['stages'].append({'L':L,'saved_quotient_ranks_verified':True})
for name,L in [('pitch',11),('pitch',12),('p2',11)]:
    rec=json.loads((root/'runs'/f'{name}_curvature_L{L}.json').read_text())
    assert not rec['summary']['outside_all_mixed']
    assert rec['summary']['quadratic_quotient_coordinates']==['0']*6
out['finite_curvature_checks']='pitch L11/L12 and P2 L11 lie in mixed span; no extra obstruction'
new=json.loads((root/'runs/profiles_resonance_ranks.json').read_text())
assert len(new)==4
for r in new:
    assert r['jacobian_rank']==r['nunk']-(3*r['L']+15)
    if r['L']==11:
        assert (r['mixed_increment'],r['mixed_plus_pure_increment'])==(20,21)
    for c in r['certificates'].values():
        assert c['determinant_mod_p']%r['prime']
out['new_resonance_certificates_consistent']=True
audit=json.loads((root/'runs/profiles_resonance_audit.json').read_text())
out['independent_resonance_audit_saved']=True
pencil=json.loads((root/'runs/pencil_certificate.json').read_text())
assert pencil['projective_degree_bound_over_Q']==4 and pencil['distinct_Qbar_candidates']==4
out['pencil_certificate_consistent']=True
(root/'runs/final_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
