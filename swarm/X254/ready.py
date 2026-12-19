"""Scratch proof application check for af7e725, with the new reductions as hypotheses.

Use the launch cache for the two Raw structures. First build the current Recurrence,
Displacement and Last. No production module imports the temporary Lean file.
"""
from pathlib import Path
import re
root=Path('lean-pressure')
def src(tag, cat='Data'):
    return (root / f'QS/{cat}/QuarticRigidity{tag}.lean').read_text()
def proof(tag): return src(tag,'Proofs')
def inputs(s):
    xs=re.findall(r'^def ([a-zA-Z0-9]+) : (CPoly|OTab) := .+',s,re.M)
    return [f'variable ({" ".join(n for n,ty in xs if ty==v)} : {v})' for v in ('CPoly','OTab') if any(ty==v for n,ty in xs)]
def hyp(s):
    return [f'variable ({n} : {t.strip()})\ninclude {n}' for n,t in re.findall(r'^theorem (\w+) :(.+?) := by',s,re.M|re.S)]
out=['''module
import QS.Proofs.QuarticRigidityLast
import QS.Proofs.QuarticRigidityFullRaw
import QS.Proofs.QuarticRigidityHalfRaw
import QS.Proofs.QuarticRigidityJets
import QS.Lib.QuarticRigidityGerm
import QS.Lib.CertUnit
import QS.Lib.PressureQuarticChain
import QS.Lib.PressureRowModelVars
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
noncomputable section
''']
for ns in ('Full','Half'):
    for app,data in [('Lower',['LowerJets','Basis'])]+([('Last',['Fifth'])] if ns=='Full' else []):
        s=proof(ns+app)
        out.append('namespace QS.Quartic.Ellipse.'+ns+'\nopen QS.Cert PressureInput Tables')
        for d in data:
            t=src(ns+d)
            out+=inputs(t)+hyp(t)
        out.append(s.split('open QS.Cert PressureInput Tables')[1])
out+=['namespace QS.Quartic.Ellipse.Half\nopen QS.Cert PressureInput Tables']
s=src('HalfY5')
out+=inputs(s.split('def long5rOp :')[0])
left,right=proof('HalfDirect').split('open QS.Cert PressureInput Tables')[1].split('theorem raw_before_rep')
body = '\n'.join([left]+hyp(s)+['theorem raw_before_rep'+right])
for n in ('rawBf5','rawZ5','long5rOp','wi','ar','y5'):
    ty,expr=re.search('^def '+n+' : (\\w+) := (.+)',left+s,re.M).groups()
    body = re.sub('^def '+n+' : .+','',body,flags=re.M)
    body = re.sub(r'\b'+n+r'\b','('+expr+' : '+ty+')',body)
out.append(body)
s=proof('JetRows')
out.append('namespace QS.Quartic.Tables\nopen QS.Cert PressureInput PressureQuartic')
for d in ('JetQ2','JetC32'):
    t=src(d)
    out+=inputs(t)+hyp(t)
out.append(s.split('open QS.Cert PressureInput PressureQuartic')[1])
for d in ('Deep','DeepInput'):
    out.append('namespace '+proof(d).split('\nnamespace ')[1])
out.append('namespace QS.Quartic.Tables\nopen QS.Cert PressureInput PressureQuartic\nvariable {d : PressureData} {J : Set ℝ} {k : ℝ}')
for d in ('BoundQ3','BoundQ4'):
    t=src(d)
    out+=inputs(t)+hyp(t)
out.append('theorem bound_vanish '+proof('Bounded').split('theorem bound_vanish ')[1].split('end Tables')[0]+'end QS.Quartic.Tables')
for name in ['Ellipse.Full.lower','Ellipse.Half.lower','Ellipse.Full.last','Ellipse.Half.raw_before_rep',
             'Tables.jq2_val','Tables.jc32_val','Tables.bounded_row','Tables.bound_vanish']:
    out.append('#print axioms QS.Quartic.'+name)
(root/'scratch/Ready.lean').write_text('\n'.join(out))
