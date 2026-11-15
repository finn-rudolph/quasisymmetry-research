"""Check the completed audit set and write a compact machine-readable summary."""
import json
from pathlib import Path

root=Path('swarm/X4/runs')
audits=[]
for p in [16777213,4194301]:
    for mode in ['cone0','cone1']:
        a=json.loads((root/f'cubic_audit_M10_p{p}_{mode}.json').read_text())
        s=json.loads((root/f'second_M10_p{p}_{mode}.json').read_text())
        assert s['F1_solvable'] and s['full_solvable']
        assert a['all_nuisance_excluded'] and a['high_dependence_zero']
        assert a['k_gcd_degree']=='0' and a['family_rank']==9
        audits.append(a)
tangents=[json.loads(f.read_text()) for f in sorted(root.glob('tangent_M*_p*.json'))]
for a in tangents:
    if a['M']>=10:
        assert (a['low_tangent'],a['low_B_tangent'],a['symmetry_breaking'])==(11,10,1)
summary=dict(status='complete',tangent_results=tangents,cubic_audits=audits,
             characteristic_zero_cubic_proof=False,toroidal_candidate=False)
(root/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print('Completed: four exact cubic audits (two roots, two primes), all high lifts accounted for.')
print('Stable projected tangent dimensions 11/10, one Killing-breaking direction, through M14.')
print('No characteristic-zero cubic theorem and no toroidal candidate claimed.')
