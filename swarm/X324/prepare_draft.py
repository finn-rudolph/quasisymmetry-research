"""Bundle X325's supplied statements locally for a scratch elaboration.
Read only def/statement bodies. All output goes to the lane's ignored scratch.
swarm/sw run X324 -u swarm/X324/prepare_draft.py
"""
from hashlib import sha256
from pathlib import Path
import sys
import traceback

HERE = Path(__file__).resolve().parent
SCRATCH = HERE/'scratch'
DRAFT = HERE.parent/'M329/x325/lean-pressure/QS'
CURRENT = HERE.parents[1]/'lean-pressure/QS'
HEADER = '''module

public import QS.Defs.PressureArc
public import Mathlib.Algebra.Polynomial.Eval.Defs
public import ConicFifthValues

@[expose] public section

'''


def body(f):
    return f.read_text().split('@[expose] public section\n',1)[1].strip()


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    assert body(DRAFT/'Defs/ConicFifthValues.lean')==body(HERE/'ConicFifthValues.lean')
    print('X325 generated definitions equal the X324 definitions.')
    names = ('Defs/PressureConic', 'Defs/PressureFifthSlots', 'Statements/ConicFifthSlots',
             'Statements/FullSpeedTest','Statements/HalfSpeedTest')
    chunks = []
    for name in ('Defs/ConicFifthValues', *names):
        source = name+'.lean'
        if (CURRENT/source).is_file():
            assert (DRAFT/source).read_bytes() == (CURRENT/source).read_bytes(), name
            print('Current checkout identical to supplied X325 copy:',name)
    for name in names:
        z = body(DRAFT/(name+'.lean'))
        print(name,sha256(z.encode()).hexdigest())
        chunks.append(z)
    out = HEADER+'\n\n'.join(chunks)+'\n'
    SCRATCH.mkdir(exist_ok=True)
    (SCRATCH/'FifthDraft.lean').write_text(out)
    print('FifthDraft.lean sha256',sha256(out.encode()).hexdigest())
    print('PASS. X325 draft bundle written.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
