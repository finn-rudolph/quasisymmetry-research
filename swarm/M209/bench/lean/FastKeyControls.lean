module

import QS.Lib.PressureFastKey
import QS.Lib.PressureInputPilot
import QS.Data.RowLiftJetQ2

/-! M209 benchmark (not part of the package; ~11 s user). Compile from `lean-pressure/` with
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ../swarm/M209/bench/lean/FastKeyControls.lean`
(exit 0, no output). Controls for the keyed helpers of `QS/Lib/PressureFastKey.lean` on a real input (degree 2):
`Q₂` from the single coefficients `[Pu]₁₁`, `[Pv]₂₀` of the shape of degree 2 (`termAtO`, `PuAtOf`, `PvAtOf`)
passes M205's final comparison `jet_Q2_0 = 3 nu [u]`; one coefficient of the jet changed by one, or the scale `3`
replaced by `6`, makes it evaluate to `false`, and `#guard_msgs` requires exactly the kernel's error. The row-3
checks that use these helpers (`PressureFast{BF,TC,Row3}`, M209) are an optional benchmark outside the default
build (`swarm/M209/result.md`). -/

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
