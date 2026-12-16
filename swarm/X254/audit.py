"""Generate a targeted Lean probe for 23. Run from repository root."""
from pathlib import Path
import re

project = Path('lean-pressure')
probe = project / 'scratch/X254.lean'
probe.parent.mkdir(exist_ok=True)
roots = ['QS.Quartic.Ellipse.Half.' + x for x in
         ('pu23_check', 'pv32_check', 'transferRemainder', 'pu23_rep', 'pv32_rep', 'transferC52')]
roots += ['QS.QuarticRigidity_of', 'QS.PressureRows.proof', 'QS.ParticularConics.proof',
          'QS.QuarticRigidity.proof']
extra = ['QS.Quartic.Ellipse.' + key for key in
         ('Full.checks5', 'Half.y5_check', 'Full.lower', 'Full.last', 'Half.lower', 'Half.last')]
extra += ['QS.Quartic.Tables.' + key for key in ('jc32_check', 'bq3_check', 'bq4_check')]
modules = set()


def visit(mod):
    if mod in modules:
        return
    modules.add(mod)
    path = project / (mod.replace('.', '/') + '.lean')
    for child in re.findall(r'^(?:public )?import (QS\.[\w.]+)', path.read_text(), re.M):
        visit(child)


visit('QS.Proofs.QuarticRigidity')
# Reuse the same graph traversal as the project audit. Load private proof bodies.
source = (project / 'check.py').read_text()
body = source.split('AXIOMS_LEAN = r"""')[1].split('#eval show CommandElabM')[0]
probe.write_text('module\nimport Lean\n' +
    ''.join(f'import all {m}\n' for m in sorted(modules)) +
    ''.join(f'#print axioms {n}\n' for n in roots + extra) + body +
    '#eval show CommandElabM Unit from do\n  let env ← getEnv\n' +
    '  for n in [' + ', '.join('``' + n for n in roots) + '] do\n' +
    '    let s := (qsCheckSorries env n).toList.map toString\n' +
    '    IO.println s!"OPEN {n} {s.mergeSort}"\n')
print(f'{probe} imports {len(modules)} modules')
