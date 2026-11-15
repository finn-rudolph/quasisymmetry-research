"""Final artifact consistency audit; does not replace the mathematical proofs."""
import ast,json
from pathlib import Path

root=Path('swarm/X15')
for p in root.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
files=list((root/'runs').glob('*.json'))
for p in files:
    assert p.stat().st_size<2*1024*1024,p
    json.loads(p.read_text())
cert=json.loads((root/'runs/rank_certificates.json').read_text())
assert len(cert)==18
for r in cert:
    assert r['determinant_residue']%r['prime']
    assert len(r['rows'])==len(r['columns'])==r['rank']
    assert len(set(r['rows']))==len(set(r['columns']))==r['rank']
    assert r['nullity']==3*r['L']+14
    assert r['rank']=={9:553,10:736,11:954}[r['L']]
    assert r['independent_assembly_agrees'] and r['seed_residual_zero']
tail=json.loads((root/'runs/tail_example.json').read_text())
assert tail['stage10_all_amplitude_coefficients_zero']
assert tail['independent_sparse_equation_check']
assert tail['G0']=='-2' and tail['W0']=='-24'
assert tail['selected_obstruction']['monomial']==[0,6,1]
assert tail['selected_obstruction']['coefficient']=='-20160'
assert 'magnetic_symmetry_obstruction' in tail
scan=json.loads((root/'runs/quadratic_scan.json').read_text())['observations']
counts={k:sum(r['status']==k for r in scan) for k in ('maximal','outside_U_modp','exception_modp')}
assert counts==dict(maximal=60,outside_U_modp=4,exception_modp=0)
for name in ('theorem.md','symmetric_geometry.md','tail_geometry.md','tail_example.md','linear_modes.md'):
    assert (root/name).is_file()
out=dict(status='PASS',rank_certificates=len(cert),json_files=len(files),
         quadratic_scan=counts,tail_obstruction='-20160*t',
         scope='Artifact consistency, exact identities checked by dedicated scripts; no universal exceptional-locus result.')
(root/'runs/final_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
