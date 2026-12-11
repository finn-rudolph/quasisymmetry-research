"""List artifacts of the QS import closure for a completed row job.

From the repository root, e.g. python3 swarm/X134/cluster/cache_manifest.py curve_rows.
Output paths are relative to lean/.lake/build, for rsync --files-from. The individual
job cache should first pass lake build --no-build on the targets. Copy to an idle cache.
"""
import re
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[3]/'lean'
rows=['R0Xi','R1W12','R2W21','R3H04','R4H13','R5H22','R6H31','R7H40']
if sys.argv[1]=='curve_rows':
    jobs=[('M152CurveIiFull',['Dv',*rows])]
elif sys.argv[1]=='finite_rows':
    jobs=[('M155Alt1R1Finite',rows[3:]),('M155Alt1R2Finite',rows[3:]),
          ('M155Alt1R2SqrtFiniteW2ne1',rows),('M155Alt1R43SqrtFinite',rows[1:])]
else:
    raise SystemExit('expected curve_rows or finite_rows')
seen=set()

def imports(mod):
    if mod in seen or not mod.startswith('QS.'):
        return
    seen.add(mod)
    file=root/Path(*mod.split('.')).with_suffix('.lean')
    for dep in re.findall(r'^(?:(?:public|meta) )*import ([\w.]+)',file.read_text(),re.M):
        imports(dep)

for chart,names in jobs:
    for row in names:imports('QS.Proofs.'+chart+'Series'+row+'Accept')
if '--modules' in sys.argv:
    print('\n'.join(sorted(seen)))
else:
    build=root/'.lake/build'
    for mod in sorted(seen):
        part=Path(*mod.split('.'))
        for sub in ('lib/lean','ir'):
            for p in sorted((build/sub/part.parent).glob(part.name+'.*')):
                if p.is_file() and not p.name.endswith('.nobuild'):
                    print(p.relative_to(build))
