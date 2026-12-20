"""Small test of the residual untyped wC calls. Only tests elaboration of a
subtree of 'have t := ...' in wforceLowN with simplified Weight parameters.
It never imports or checks EndForceN. No inference about its total time.
"""
import re
import subprocess
import sys
from pathlib import Path
src = subprocess.check_output(['git', 'show',
    '2df7ddd:lean-pressure/QS/Data/TransverseEndForceN.lean'], text=True)
seg = src.split('theorem wforceLowN ')[1].split('have t := ')[1].split('\n  apply t.eq')[0]
for _ in range(int(sys.argv[1])):
    d = 0
    for i, c in enumerate(seg):
        d += (c == '(') - (c == ')')
        if d == 1 and seg.startswith('.add',i):
            seg = seg[1:i].strip()
            break
print(seg.count('f.wC '), 'terms')
if sys.argv[2] == 'typed':
    seg = re.sub(r'(f\.wC \()\((-?\d+(?:/\d+)?)\)',r'\1(\2 : ℝ)',seg)
    seg = re.sub(r'\^(\d+)',r'^(\1 : ℕ)',seg)
    assert seg.count(' : ℝ)') == seg.count('f.wC ')
else:
    assert sys.argv[2] == 'base'
src = '''module
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Algebra.Basic
public import Mathlib.Logic.Function.Iterate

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
structure Jet (F : Type*) where
  c : Profile
  D : F → F
  rate : F
  X : F
  T : F
  defB : F
  force : F
  r : F

variable {F : Type*} [Field F] [Algebra ℝ F]
inductive Weight (z : Jet F) : ℤ → F → Prop where
  | add {p x y} : Weight z p x → Weight z p y → Weight z p (x+y)
  | mul {p q x y} : Weight z p x → Weight z q y → Weight z (p+q) (x*y)
  | pow {p x} : Weight z p x → (n : ℕ) → Weight z (n*p) (x^n)
  | lift {p x} : Weight z p x → (q : ℤ) → (p ≤ q) → Weight z q x
  | raiseN {p x} : Weight z p x → True → (i : ℕ) → Weight z (p+2*i) (z.D^[i] x)
structure FastSpin (z : Jet F) : Prop where
  data : True
  wC : ∀ u : ℝ, Weight z 0 (algebraMap ℝ F u)
  wW : Weight z 2 z.rate
  wX : Weight z (-6) z.X
  wr : Weight z (-4) z.r
  wt : Weight z 0 z.T
  wB : Weight z 0 z.defB
  wdt : Weight z (-2) (z.D z.T)
set_option profiler true
set_option profiler.threshold 100
-- Elaborate the prefix and infer the bound proved by this expression.
set_option maxHeartbeats 24000000

example {z : Jet F} (f : FastSpin z) (v : Weight z (-4) z.force) :
    ∃ a : F, Weight z 0 a := by
  have t := '''+seg+'''
  exact ⟨_, t⟩
end
'''
dst=Path('lean-pressure/scratch/X315/WeightPilot.lean')
dst.parent.mkdir(exist_ok=True,parents=True)
dst.write_text(src)
