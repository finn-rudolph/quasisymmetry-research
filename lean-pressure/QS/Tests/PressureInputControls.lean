module

import QS.Lib.PressureInputQ2

/-! M205. Controls for the kernel checks of the input rows (`QS/Lib/PressureInputQ2.lean`): the check of `Q₂`
passes; one coefficient of the jet changed by one, or the scale `3` replaced by `6`, makes it evaluate to
`false`, and `#guard_msgs` requires exactly that error. The generator `gen/pressure_input_tables.py --check`
runs the corresponding controls for all three proved rows (`I₂ → 2 I₂` breaks `Q₂`, `C₃₂` and `Q₃`). -/

open QS.Cert QS.RowLift QS.PressureInput

/-- One coefficient of a polynomial changed by one. -/
noncomputable def bump (p : CPoly) : CPoly := match p with | t :: r => (t.1 + 1, t.2) :: r | [] => []

example : finalCheck 64 64 jet_Q2_0 3 (256 ^ 2) 1 0 termTab2 = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 1 0 termTab2 = true) = true →
    decide (finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 1 0 termTab2 = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 1 0 termTab2 = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 1 0 termTab2 = true) = true →
    decide (finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 1 0 termTab2 = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 1 0 termTab2 = true := by decide +kernel
