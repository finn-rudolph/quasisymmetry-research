"""Test revised applications on cached launch tables, with only the new checks as inputs.

Run on the unmodified cache before rebuilding the QuarticRigidity modules.
The final proofs do not use this scratch file or these hypotheses.
"""
from pathlib import Path
import re

project = Path('lean-pressure')
def src(tag, group='Proofs'):
    return (project/f'QS/{group}/QuarticRigidity{tag}.lean').read_text()

out = ['''module

import QS.Proofs.QuarticRigidityBounded
import QS.Proofs.QuarticRigidityFullLast
import QS.Proofs.QuarticRigidityHalfLast
import QS.Proofs.QuarticRigidityEntry
import QS.Lib.PressureQuarticChain

open QS
open QS.Cert PressureInput QS.Quartic.Tables QS.Quartic

set_option maxRecDepth 65536
''']


def check(app, theorem, inputs, namespace, variables='', stop=None):
    text = src(app)
    a = text.index('theorem '+theorem+' ')
    b = text.index(stop, a) if stop else text.index('\nend', a)
    proof = text[a:b].strip()
    out.append('namespace QS.Quartic.'+namespace+'\nsection\n'+variables)
    for mod, key in inputs:
        body = src(mod, 'Data').split('theorem '+key+' : ')[1].split(' := by')[0].strip()
        assert 'eqvO' in body and body.endswith('= true')
        out.append(f'variable (new_{key} : {body})\ninclude new_{key}')
        proof = proof.replace(key, 'new_'+key)
    out.append(proof.replace('theorem '+theorem+' ', 'theorem test_'+theorem+' ',1))
    out.append('end\nend QS.Quartic.'+namespace+'\n')


check('Bounded','bound_quartic',[('BoundQ4',n+'_check') for n in
      ('ba4','bb4','bu22','bv31','bu31','bv40')],
      'Tables','variable {d : PressureData} {J : Set ℝ} {k : ℝ}', '\nopen Pole')
# The original lastT is private.
out[0]+='''
private theorem lastT (t : TTab) (f : OTab) (I : Ins) :
    (wP 4 I (addFree t 4 f)).T = (wP 4 I t).T := rfl
'''
check('HalfLower','stage4',[('HalfFourth','a4_check'),('HalfFourth','b4_check')],
      'Ellipse.Half','variable {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}', '\ntheorem lower')
check('FullBefore5','before_rep',[('FullBefore5','a5_check'),('FullBefore5','b5_check')],
      'Ellipse.Full')
for p in ('FullFree5','FullLast'):
    for name in re.findall(r'^theorem (p\w\d\d)_rep ',src(p),re.M):
        mod = {'pu32':'Free5', 'pv41':'Free5', 'pu23':'C52', 'pv32':'C52', 'pu14':'C53',
               'pv23':'C53', 'pu05':'C54', 'pv14':'C54', 'pu41':'Q5', 'pv50':'Q5'}[name]
        check(p,name+'_rep',[('Full'+mod,name+'_check')],'Ellipse.Full',stop='\ntheorem ')
(project/'scratch/links.lean').write_text('\n'.join(out))
