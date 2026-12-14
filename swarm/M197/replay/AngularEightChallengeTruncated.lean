module

public import QS.Lib.AngularEightInput

/-!
M197 comparator challenge for the truncated route (temporary: copied to
`lean-pressure/QS/Tests/AngularEightChallengeTruncated.lean` only for the replay, never committed there).
States degree 21 and `coeff 21 𝒟 = a^43 · fast · slow` for the actual rows with `sorry`; the solution is
`QS.Lib.AngularEightTruncated`, which does not compute the full determinant (no `det_rowMatrix`,
no `minorTable`).
-/

public section

namespace QS.AngularEight

open Polynomial

theorem topCheck_truncated : rowMatrix.det.natDegree = 21 ∧
    rowMatrix.det.coeff 21 = jetScale ^ 43 * fastFactor * slowFactor := sorry

end QS.AngularEight
