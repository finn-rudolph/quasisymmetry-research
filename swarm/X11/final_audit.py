"""Check final artifact consistency; not a mathematical certificate."""
import ast,json,math,re
from pathlib import Path

root=Path('swarm/X11');runs=root/'runs'
scripts=list(root.glob('*.py'))
for path in scripts:ast.parse(path.read_text(),filename=str(path))
json_count=0
for path in runs.glob('*.json'):
    json.loads(path.read_text());json_count+=1
trace_count=0
for path in runs.glob('*.jsonl'):
    for line in path.read_text().splitlines():
        if line.strip():json.loads(line)
    trace_count+=1
tags=['unit_B','face_B','face_B_finer','pin_curve','unit_E_new3',
      'unit_D_new3','unit_M2_equil2','unit_C_polish4','unit_D_phi_restart',
      'unit_x5_equil6','face_x5_2']
for tag in tags:
    r=json.loads((runs/(tag+'_last.json')).read_text())
    assert math.isfinite(r['normal_objective']) and r['normal_objective']>0,tag
    assert r['constraint']<=1e-10,tag
    assert min(r['guards'].values())>=1,tag
    assert 'reason' in r,tag
    coeff=[float(s) for s in (runs/(tag+'_coefficients.txt')).read_text().split()]
    assert all(map(math.isfinite,coeff)),tag
lineages=json.loads((runs/'lineages.json').read_text())
assert next(r for r in lineages if r['name']=='X5 endpoint')['accepted']==80
assert next(r for r in lineages if r['name']=='X5, E=.004')['accepted']==17
assert len(json.loads((runs/'face_x5_2_last.json').read_text())['hessian_eigenvalues'])==7
assert len(json.loads((runs/'face_x5_normal.json').read_text())['base']['hessian_eigenvalues'])==8
mp=json.loads((runs/'face_x5_final_refined_mp.json').read_text())[-2]
assert float(mp['constraint'])<1e-40
assert mp['projected_float_fiber']>1e-12
report=(root/'result.md').read_text()
assert 'PENDING' not in report and 'lane closed' in report
for link in re.findall(r'\]\(([^)]+)\)',report):
    assert (root/link).is_file(),link
for path in root.rglob('*'):
    if path.is_file():assert path.stat().st_size<2_000_000,path
print(f'PASS: {len(scripts)} Python files parse; {json_count} JSON and {trace_count} JSONL files parse.')
print(f'PASS: {len(tags)} retained endpoints meet their recorded numerical guards/feasibility and have finite decimal inputs.')
print('PASS: X5 accepted counts80+17, face/full Hessian dimensions7/8, MP audit scope and result links are consistent.')
print('PASS: every individual X11 artifact is below2MB. These checks are not existence, nonexistence, or interval certificates.')
