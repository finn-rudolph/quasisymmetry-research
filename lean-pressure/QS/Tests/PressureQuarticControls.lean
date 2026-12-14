module

import QS.Lib.PressureQuarticFinal

/-! M213. Controls for the final comparison of `C₄₃` (`c43_final`, `QS/Lib/PressureQuarticFinal.lean`): with the
scale `71` in place of `72`, or with both literal entries replaced by empty tables (the data removed), the check
evaluates to `false`, and `#guard_msgs` requires exactly that error. The generator
`gen/pressure_quartic_tables.py --check` runs the controls of the stages (corrupted inputs break the identity). -/

open QS.Cert QS.RowLift QS.PressureInput QS.PressureQuartic

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 jet_C43_0 71 0 0 0 (c43O pu04L pv13L) = true) = true →
    decide (finalCheck 64 64 jet_C43_0 71 0 0 0 (c43O pu04L pv13L) = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 jet_C43_0 71 0 0 0 (c43O pu04L pv13L) = true := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (finalCheck 64 64 jet_C43_0 72 0 0 0 (c43O (some (1, [])) (some (1, []))) = true) = true →
    decide (finalCheck 64 64 jet_C43_0 72 0 0 0 (c43O (some (1, [])) (some (1, []))) = true) = true
-/
#guard_msgs in
example : finalCheck 64 64 jet_C43_0 72 0 0 0 (c43O (some (1, [])) (some (1, []))) = true := by decide +kernel
