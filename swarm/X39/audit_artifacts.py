# Last updated 2026-11-21 15:10 by X39 (Codex)
"""Validate recorded outputs and write a small local evidence manifest.
Run only via swarm/sw run X39 swarm/X39/audit_artifacts.py.
"""
from pathlib import Path
from datetime import datetime
import hashlib

root=Path('swarm/X39')
stamp=datetime.now().strftime('%Y-%m-%d %H:%M')
def read(name):return (root/name).read_text()
symbolic=read('runs/canonical_corrected.txt')
assert symbolic.rstrip().endswith('DONE')
assert symbolic.count('corrected canonical model and a_m degree law: PASS')==11
assert 'L 19 m 12' in symbolic
independent=read('runs/independent_admissible.txt')
assert independent.count('ALL CHECKS PASS')==5
assert independent.count('CANONICAL IMAGE CHECK')==9
assert 'RESULT 11 K 12 weak 12 admissible_span 10' in independent
assert 'RESULT 17 K 45 weak 45 admissible_span 44' in independent
assert '4300800*h**2*s**2*(5*h + 4*s)*(g - 4*h + 4*s)' in read('runs/defect.txt')
model=read('runs/model_generators.txt')
assert model.count('stage 30 kernel 165 new_generators 0')==2
assert model.rstrip().endswith('DONE')
assert read('runs/admissible.txt').rstrip().endswith('DONE')
allstage=read('runs/allstage_symbolic.txt')
assert 'ALL SYMBOLIC N CANONICAL IDENTITIES PASS' in allstage
assert 'CANONICAL RESIDUAL TERMS 0' in allstage
assert 'SYMBOLIC DEGREE DENOMINATOR ROOTS [-1, 0, 1, 2]' in allstage
for name in ['K CANONICAL','G','SH','SB']:
    assert f'SYMBOLIC N {name} IDENTITY PASS' in allstage
for name in ['moving_blocks','moving_tangent','moving_series','moving_triangular',
             'moving_triangular_L10','moving_triangular_P0','moving_triangular_s0','moving_chart_L10']:
    content=read(f'runs/{name}.txt')
    assert content.rstrip().endswith('DONE'),name
    assert 'Traceback' not in content,name
for name in ['moving_triangular','moving_triangular_L10','moving_triangular_P0','moving_chart_L10']:
    assert 'EXACT SPECIALIZATION ker0 12 kerQa 10 image0 7 limit 7 union 8' in read(f'runs/{name}.txt')
assert 'EXACT SPECIALIZATION ker0 12 kerQa 11 image0 7 limit 7 union 7' in read('runs/moving_triangular_s0.txt')
assert 'MOVING CHART dH(0)' in read('runs/moving_chart_L10.txt')
# The deliberately interrupted large-matrix route is a negative result, not
# one of the successful completion markers required above.
failed=root/'runs/moving_exact.txt'
if 'RECORDED INTERRUPTED' not in failed.read_text():
    with failed.open('a') as out:
        out.write(f'{stamp}:00 RECORDED INTERRUPTED: exit130 by operator after three minutes in Q(a) RREF; no image answer. Superseded by moving_triangular.py.\n')

# Preserve outputs verbatim below an identifying metadata line.
for path in sorted((root/'runs').glob('*.txt')):
    if path.name=='manifest.txt':continue
    content=path.read_text()
    if not content.startswith('Last updated') and not content[:4].isdigit():
        path.write_text(f'Last updated {stamp} by X39 (Codex); captured computation output follows\n'+content)

files=sorted(p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='manifest.txt')
lines=[f'Last updated {stamp} by X39 (Codex)', '',
       'Recorded-output checks: PASS. This manifest checks artifact integrity, not all-stage mathematical validity.',
       'Files are relative to swarm/X39/. Final swarm/sw sync commits this directory.', '',
       'bytes  sha256  file']
for p in files:
    data=p.read_bytes()
    assert len(data)<=2_000_000,(p,len(data))
    lines.append(f'{len(data)}  {hashlib.sha256(data).hexdigest()}  {p.relative_to(root)}')
(root/'runs/manifest.txt').write_text('\n'.join(lines)+'\n')
print('PASS: symbolic-N identities; finite-stage independent controls; exact moving limits/charts; model counts; all artifacts below2MB.')
print('Manifest written: swarm/X39/runs/manifest.txt')
