"""Final artifact/scope audit; arithmetic reproductions are separate scripts."""
import json
from pathlib import Path
from collections import Counter

root=Path('swarm/X17')
for path in root.glob('*.py'):compile(path.read_text(),str(path),'exec')
jsons={path.name:json.loads(path.read_text()) for path in (root/'runs').glob('*.json')}
for path in root.rglob('*'):
    if path.is_file():assert path.stat().st_size<2_000_000,(str(path),path.stat().st_size)

for filename in ['gaussian_certificates.json','gaussian_certificates_L11.json']:
    for r in jsons[filename]:
        assert r['independent_assembly_agrees'] and r['background_residual_zero'] and r['mode_residual_zero']
        assert r['augmented']['rank']==r['jacobian']['rank']+1
        for c in [r['jacobian'],r['augmented']]:
            assert c['determinant_residue'] and len(c['rows'])==len(c['columns'])==c['rank']
family=jsons['family_scan.json'];counts=Counter(r['status'] for r in family)
assert counts=={'rigid_Q':31,'outside_U_modp':1}
for r in family:
    if r['status']=='rigid_Q':
        assert r['rank']==735 and r['divided_rank']==15
        for key,n in [('jacobian_certificate',735),('divided_certificate',750)]:
            c=r[key];assert c['rank']==n and c['determinant_residue'] and len(c['rows'])==len(c['columns'])==n
    else:assert r['W_Q']=='0'
mix=jsons['mixed_rational.json'];assert mix['TN_dimension']==44 and mix['mixed_rank']==14 and mix['mixed_augmented_rank']==15
for L,rank in [(10,733),(11,951)]:
    rec=jsons[f'rotation_quadratic_L{L}.json'];assert rec['jacobian_rank']==rank
    assert rec['TN_dimension']==3*L+14 and rec['quadratic_quotient_rank']==6
    assert rec['quadratic_conditions']==[[str(int(i==j)) for j in range(6)] for i in range(6)]
required=['theorem.md','translation.md','tail30.md','structural.md','family_extension.md',
          'spectral_limits.md','rotation_invariant.md','rotation_spectrum.md','rotation_nonlinear.md']
assert all((root/f).exists() for f in required)
rec=dict(status='PASS',syntax_files=len(list(root.glob('*.py'))),json_files=len(jsons),
         family_counts=dict(counts),screw_counts=dict(Counter(r['status'] for r in jsons['screw_scan.json'])),
         profile_counts=dict(Counter(r['status'] for r in jsons['profile_scan.json'])),
         all_files_under_2MB=True,scope='artifact consistency; exact arithmetic reproduction in dedicated scripts')
(root/'runs'/'final_audit.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec),flush=True)
