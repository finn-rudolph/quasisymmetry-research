module

import QS.Lib.PressureFastRow3
import QS.Data.RowLiftJetQ2

/-! M209. Controls for the keyed kernel checks of the fast route (`QS/Lib/PressureFast{Key,TC,Row3}.lean`).

Degree 2 (cheap): `Q₂` from the single coefficients `[Pu]₁₁`, `[Pv]₂₀` of the shape of degree 2 (`termAtO`,
`PuAtOf`, `PvAtOf`, as in row 3) passes M205's final comparison `jet_Q2_0 = 3 nu [u]`; one coefficient of the jet
changed by one, or the scale `3` replaced by `6`, makes it evaluate to `false`. Row 3: the check of `C₃₂` with the
scale `24` replaced by `48` evaluates to `false`. `#guard_msgs` requires exactly the kernel's error. The generator
`gen/pressure_fast_tables.py --check` runs the corresponding controls for `Q₂`, `C₃₂`, `Q₃` (`I₂ → 2 I₂` breaks all
three; a checkpoint changed by one is not equivalent). -/

open QS.Cert QS.RowLift QS.PressureInput

/-- One coefficient of a polynomial changed by one. -/
noncomputable def bump (p : CPoly) : CPoly := match p with | t :: r => (t.1 + 1, t.2) :: r | [] => []

/-- `Q₂` from two single coefficients of `Pu`, `Pv` of the shape of degree 2 (a constant table). -/
noncomputable def keyQ2 : OTab :=
  termAtO 2 1 0
    (PuAtOf 1 1 (pilotIns 2) (WO 2 (pilotIns 2) (shapeO 2 (pilotIns 2) 2)) (shapeO 2 (pilotIns 2) 2))
    (PvAtOf 2 0 (pilotIns 2) (WO 2 (pilotIns 2) (shapeO 2 (pilotIns 2) 2)) (shapeO 2 (pilotIns 2) 2))

example : finalCheck 64 64 jet_Q2_0 3 (256 ^ 2) 0 0 keyQ2 = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 0 0 keyQ2 = true) = true →
    decide (finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 0 0 keyQ2 = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 (bump jet_Q2_0) 3 (256 ^ 2) 0 0 keyQ2 = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 0 0 keyQ2 = true) = true →
    decide (finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 0 0 keyQ2 = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 jet_Q2_0 6 (256 ^ 2) 0 0 keyQ2 = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 jet_C32_0 48 0 0 0 fastC32 = true) = true →
    decide (finalCheck 64 64 jet_C32_0 48 0 0 0 fastC32 = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 jet_C32_0 48 0 0 0 fastC32 = true := by decide +kernel
