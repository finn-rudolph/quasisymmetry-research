"""Small Lean elaboration test on an initial segment of the vW40 coefficients."""
from pathlib import Path
import re,sys,subprocess
src = subprocess.check_output(['git','show','9efd254:lean-pressure/QS/Data/TransverseInvRawTangent.lean'],text=True)
seg = src.split('def Jet.vW40 (z : Jet F) : F :=')[1].split('def Jet.coW40')[0].strip()
for _ in range(int(sys.argv[1])):
    assert seg.startswith('(')
    d = 0
    for i, c in enumerate(seg):
        d += (c == '(') - (c == ')')
        if d == 1 and c == '+':
            seg = seg[1:i].strip()
            break
print(seg.count('+')+1,'terms')
header = """module
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Algebra.Basic

@[expose] public section
noncomputable section
structure Profile where
  I : ℝ
  e : ℝ
  P : ℝ
  j : ℝ
  P₁ : ℝ
  A₁ : ℝ
  higher : ℕ → ℕ → ℝ
"""
header += Path('lean-pressure/QS/Proofs/TransverseInvModel.lean').read_text().split('noncomputable section\n')[1].split('variable {R S')[0]
header += """
variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F]
set_option profiler true
set_option profiler.threshold 100
-- Whole prefix of the fourth order jet.
set_option maxHeartbeats 30000000
"""
for variant in sys.argv[2:]:
    body=seg
    if 'exp' in variant:
        body=re.sub(r'\^ (\d+)',r'^ (\1 : ℕ)',body)
    if 'coeff' in variant:
        body=re.sub(r'\((-?\d+(?:/\d+)?)\)', r'(\1 : F)',body)
        body=re.sub(r'(?<![\w/^-])(\d+) \*',r'(\1 : F) *',body)
    header += f'\ndef Jet.test{variant} (z : Jet F) : F :=\n  {body}\n'
if set(sys.argv[2:]) == {'base','expcoeff'}:
    header += '\nexample (z : Jet F) : z.testbase = z.testexpcoeff := rfl\n'
dst=Path('lean-pressure/scratch/X315/Pilot.lean')
dst.parent.mkdir(exist_ok=True,parents=True)
dst.write_text(header+'\nend\n')
