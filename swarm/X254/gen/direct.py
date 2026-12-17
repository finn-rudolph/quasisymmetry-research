"""Private cluster trial. Copy only the final literal from the checked source.
Run from lean-pressure/, giving one of the case names below."""
from hashlib import sha256
from pathlib import Path
import sys

# The old degree m comparisons use the curl, i.e. (m+1) times the terminal.
# Compare exactly the same jet against the terminal by moving m+1 to the scale.
cases = {
    # suffix, jet, scale of curl, monomial, i, j, input module, terminal
    'zero': ('ZeroQ4','zq4',36,'(4 * 256 ^ 2)',3,0,'Zero',
             'terminalO 4 (zeroIns 4) (shapeO 4 (zeroIns 4) 4) 4'),
    'bound': ('BoundQ4','bq4',36,'(4 * 256 ^ 2)',3,0,'Deep',
              'terminalO 4 deepIns (advT 4 deepIns 4 bounded) 4'),
    'four': ('HalfRow0','jetQ4',12960,'65536',3,0,'Fifth',
             'terminalO 4 (input 2 4) (four 2) 4'),
    'full': ('FullJetQ5','jetQ5',8640,'65536',4,0,'Fifth',
             'terminalO 5 (fifth 1) (advance 1 5 (fifth 1) (four 1)) 5'),
    'half': ('HalfJetC52','jetC52',17280,'0',2,2,'Fifth',
             'terminalO 5 (fifth 2) (bfO 5 (fifth 2) 5 (four 2)) 5'),
}
bounded = '''
-- Keep the full shape for Xu and Xv, as in the clipped X240 comparison.
def bounded : TTab :=
  let x := shapeO 4 deepIns 3
  let t := mulO B (cstO 4 [(1,0)]) (hcO 4 (eulerO 4 deepIns x))
  let y : TTab := ⟨x.N, x.L, subO x.T t⟩
  let a := mulR B deepIns.k2i (hcO 4 (longO 4 deepIns y))
  let z : TTab := ⟨addO x.N a, x.L, y.T⟩
  let det := jacOf 3 deepIns z (xlP 3 deepIns (clip 3 z))
  let b := mulR B deepIns.k (intVO (Nat.factorial 4) (hcO 3 det))
  ⟨z.N, subO z.L b, z.T⟩
'''
conic = '''
open QS.Quartic.Ellipse QS.Quartic.Tables

-- The conic inverse is 1/(aω). Use the existing pivot at every degree.
def advance (a m : ℕ) (I : Ins) (t : TTab) : TTab :=
  let y := bfO m I m t
  addFree y m (pivot a m (terminalO m I y m))

def four (a : ℕ) : TTab :=
  let x₂ := advance a 2 (input a 2) (leadingO (input a 2))
  let x₃ := advance a 3 (input a 3) x₂
  advance a 4 (input a 4) x₃
'''

def emit(case):
    suffix, jet, c, mon, i,j, mod, t = cases[case]
    path = Path(f'QS/Data/QuarticRigidity{suffix}.lean')
    s = path.read_text()
    start = s.index('def '+jet+'_0 : CPoly')
    literal = s[start:s.index('theorem '+jet+'_check',start)]
    assert f'finalCheck 64 64 {jet} {c} {mon} 0 0' in s
    assert literal.count('nat_lit') and 'theorem' not in literal
    body=f'''module

import QS.Proofs.QuarticRigidity{mod}
import QS.Lib.QuarticRigidityJacobian

namespace QS.Quartic.Trial

open QS.Cert QS.PressureInput QS.Quartic.Tables

noncomputable section
{conic if mod=='Fifth' else bounded if mod=='Deep' else ''}
set_option maxRecDepth 1000000
{literal}
-- One reduction from the symbolic shape to the final entry.
set_option maxHeartbeats 240000000 in
theorem check_{case} :
    finalCheck 64 64 {jet} {c*(i+j+2)} {mon} {i} {j} ({t}) = true := by
  decide +kernel

#print axioms check_{case}
end
end QS.Quartic.Trial
'''
    dest = Path('scratch')/f'X254_{case}.lean'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(body)
    print(case, path, sha256(s.encode()).hexdigest(), dest, len(body.encode()),sha256(body.encode()).hexdigest())

if __name__ == '__main__':
    emit(sys.argv[1])
