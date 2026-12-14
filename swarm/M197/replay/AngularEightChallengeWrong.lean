module

public import QS.Lib.AngularEightInput

/-!
M197 NEGATIVE comparator challenge (temporary: copied to `lean-pressure/QS/Tests/AngularEightChallenge.lean`
only for the replay, never committed there). As `AngularEightChallenge.lean` but with the sign of
`det_rowMatrix` flipped; the comparator must reject the solution `QS.Lib.AngularEightLink` against it.
-/

public section

namespace QS.AngularEight

open Polynomial

theorem det_rowMatrix :
    rowMatrix.det = -(C (∏ i : Fin 8, (den i : ℚ)⁻¹) * evalI (X : ℚ[X]) detNum) := sorry

theorem eightRowCheck : EightRowCheck := sorry

theorem eightRowCheck_fromInput : EightRowCheckFromInput := sorry

theorem isInputJet_exists : ∃ C0 M, IsInputJet C0 M := sorry

end QS.AngularEight
