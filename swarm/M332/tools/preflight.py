"""Local conditional check of 26C, 23H or 23F when the jets are not in the local cache.

    python3 swarm/M332/tools/preflight.py third|half|full
    swarm/sw lean-pressure M332 lake lean scratch/M332<speed>.lean

One scratch module: the rows and checks2 of the jets, every pivot identity and the proof.
Only checks3 and checks4 are `sorry` (and, at half speed, the stand-in HalfShape.check), so
the warnings name exactly these declarations and every other sorryAx comes through them.
"""
import re
import sys
from pathlib import Path

LP = Path(__file__).resolve().parents[3] / 'lean-pressure'
SPEC = {
    'third': ('ThirdSpeed', 'ThirdSpeedLowerJets', 'ThirdSpeedPivots', 'ThirdSpeedExclusion',
              ['QS.ThirdSpeed.excluded', 'QS.ThirdSpeedExclusion.proof']),
    'half': ('HalfSpeed', 'HalfSpeedLowerJets', 'HalfSpeedPivots', 'HalfSpeedTest',
             ['QS.HalfSpeedTest_of']),
    'full': ('FullSpeed', 'FullSpeedLowerJets', 'FullSpeedPivots', 'FullSpeedTest',
             ['QS.FullSpeedTest_of']),
}
HEAVY = {'QS.Data.FifthShapeHalf', 'QS.Proofs.ConicFifthSlots'}


def parts(path):
    text = path.read_text()
    imports = re.findall(r'^(?:public )?import (\S+)', text, re.M)
    body = text.split('noncomputable section\n', 1)[1].rsplit('\nend\n', 1)[0]
    return imports, body


def main(speed):
    ns, jets, pivots, proof, roots = SPEC[speed]
    ji, jb = parts(LP / f'QS/Data/{jets}.lean')
    pi, pb = parts(LP / f'QS/Data/{pivots}.lean')
    jb, n = re.subn(r'(theorem checks[34] :.*?= true := by\n)  decide \+kernel', r'\1  sorry', jb, flags=re.S)
    assert n == 2
    ptext = (LP / f'QS/Proofs/{proof}.lean').read_text()
    pimports = re.findall(r'^(?:public )?import (\S+)', ptext, re.M)
    rest = ptext[ptext.index('/-!'):]
    data = {f'QS.Data.{jets}', f'QS.Data.{pivots}'}
    stand_in = ['QS.Lib.ConicRecurrence', 'QS.Lib.PressureInputEqv']
    imports = [i for i in dict.fromkeys(pimports + ji + pi + stand_in) if i not in data | HEAVY]
    out = ['module', ''] + [f'public import {i}' for i in imports] + ['']
    if 'QS.Data.FifthShapeHalf' in ji:
        out += ['@[expose] public section', 'namespace QS.Conic.HalfShape',
                'open QS.Cert QS.Conic QS.PressureInput',
                '/-- Stand-in for the generated table (same type). -/',
                'noncomputable def displacement : TTab := four .half',
                'theorem check : eqvT (four .half) displacement = true := sorry',
                'end QS.Conic.HalfShape', 'end', '']
    out += ['@[expose] public section', f'namespace QS.{ns}',
            'open QS.Cert QS.Conic QS.PressureInput', 'noncomputable section', jb, pb, 'end',
            f'end QS.{ns}', 'end', '']
    if 'QS.Proofs.ConicFifthSlots' in pimports:
        rest = re.sub(r'\npublic theorem \w+\.proof : \w+ := \w+_of ConicFifthSlots\.proof\n', '\n', rest)
    out.append(rest)
    checks = re.findall(r'^theorem (\w+_check|checks2) ', pb + jb, re.M)
    out += [f'#print axioms QS.{ns}.{c}' for c in checks] + [f'#print axioms {r}' for r in roots]
    dst = LP / f'scratch/M332{speed}.lean'
    dst.parent.mkdir(exist_ok=True)
    dst.write_text('\n'.join(out) + '\n')
    print(dst, len(checks), 'checks')


if __name__ == '__main__':
    main(sys.argv[1])
