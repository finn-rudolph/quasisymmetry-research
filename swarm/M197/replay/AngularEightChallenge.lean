module

public import QS.Lib.AngularEightInput

/-!
M197 comparator challenge (temporary: copied to `lean-pressure/QS/Tests/AngularEightChallenge.lean` only for
the replay, never committed there). States the four public results of the eight-row single-jet check with
`sorry`; the solution is `QS.Lib.AngularEightLink`. The statements mention only the input (`IsInputJet`,
`rowMatrix` from the generated rows and jets) and the conclusion (`angularPoly`, `EightRowCheck`, the
factors), not the checker or the minor table.
-/

public section

namespace QS.AngularEight

open Polynomial

theorem det_rowMatrix :
    rowMatrix.det = C (∏ i : Fin 8, (den i : ℚ)⁻¹) * evalI (X : ℚ[X]) detNum := sorry

theorem eightRowCheck : EightRowCheck := sorry

theorem eightRowCheck_fromInput : EightRowCheckFromInput := sorry

theorem isInputJet_exists : ∃ C0 M, IsInputJet C0 M := sorry

end QS.AngularEight
