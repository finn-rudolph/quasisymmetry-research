"""Test both constant-curvature uses against the launch cache, given the six revised checks.
Run before rebuilding QuarticRigidity modules. No production module imports this scratch file.
"""
from pathlib import Path
import re
lp = Path('lean-pressure')
qs = lp/'QS/Proofs'
bounded = (qs/'QuarticRigidityBounded.lean').read_text()
line = (qs/'QuarticRigidityLine.lean').read_text()
data = (lp/'QS/Data/QuarticRigidityBoundQ4.lean').read_text()
imports = re.findall(r'^(?:public )?import (.*)$',bounded,re.M)
imports += ['QS.Lib.QuarticRigidityProject','Mathlib.Algebra.Polynomial.Roots']
text = 'module\n' + ''.join('import '+m.replace('QS.Data.', 'QS.Proofs.')+'\n' for m in imports)
text += '\n'+bounded[bounded.index('namespace QS.Quartic'):]
text += '\n'+line[line.index('namespace QS.Quartic'):].replace('public theorem','theorem')
keys = ['ba4','bb4','bu22','bv31','bu31','bv40']
hyp = []
for k in keys:
    check = k+'_check'
    stmt = data.split('theorem '+check+' : ')[1].split(' := by')[0].strip()
    assert stmt.startswith('eqvO') and stmt.endswith('= true')
    text = text.replace(check, 'new_'+check)
    hyp.append(f'variable (new_{check} : {stmt})')
args = ' '.join('new_'+k+'_check' for k in keys)
for name in ['bound_quartic', 'bound_vanish', 'FixedK.bounded_rows', 'exclude_zero_T']:
    text = text.replace('theorem '+name+' ', 'include '+args+' in\ntheorem '+name+' ')
for name in ['bound_quartic','bound_vanish']:
    text = text.replace(name+' h',name+' '+args+' h')
text = text.replace('namespace QS.Quartic\n', '''open QS QS.Quartic
open QS.Cert QS.PressureInput QS.Quartic.Tables
''' + '\n'.join(hyp)+'\nnamespace QS.Quartic\n', 1)
text += '\n#print axioms QS.Quartic.FixedK.bounded_rows\n#print axioms QS.Quartic.FixedK.exclude_zero_T\n'
(lp/'scratch/BoundedUse.lean').write_text(text)
