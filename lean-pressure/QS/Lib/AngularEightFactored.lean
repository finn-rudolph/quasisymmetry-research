module

public import QS.Lib.AngularEightDirect
public import QS.Lib.AngularEightFactors
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# The eight-row determinant at one jet: direct route against the factored side (M197)

The two factors are evaluated in `AngularEightFactors` (M191's closed form for the fast factor, one
Laplace step for the slow `4 × 4`). `eightRowCheck` combines them with the direct route
(`det_rowMatrix`): degree 21, top coefficient `a^43 · fast · slow`, and the rigid-motion factor.
-/

public section

namespace QS.AngularEight

open Polynomial QS.AngularDet

/-- The coefficients of `𝒟(D)` at the jet, from the direct route. -/
theorem coeff_rowMatrix_det (n : ℕ) :
    rowMatrix.det.coeff n = (∏ i : Fin 8, (den i : ℚ)⁻¹) * (detNum.getD n 0 : ℚ) := by
  rw [det_rowMatrix, coeff_C_mul, coeff_evalI_X]

theorem detNum_length : detNum.length = 22 := rfl

theorem detNum_top : detNum.getD 21 0 =
    1932741289292089690570250352923679232423981771266842917364760375119320191818281558530761718750000000000000000000000000 := by
  decide +kernel

/-- The top coefficient of `𝒟(D)` at the jet, from the direct route. -/
theorem coeff_top : rowMatrix.det.coeff 21 = predictedTop := by
  rw [coeff_rowMatrix_det, prod_den, detNum_top, predictedTop]
  norm_num

/-- Degree exactly 21. -/
theorem natDegree_rowMatrix_det : rowMatrix.det.natDegree = 21 := by
  refine natDegree_eq_of_le_of_coeff_ne_zero ?_ ?_
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [coeff_rowMatrix_det, List.getD_eq_getElem?_getD,
      List.getElem?_eq_none (by rw [detNum_length]; omega)]
    simp
  · rw [coeff_top, predictedTop]
    norm_num

/-- **Recombination:** the top coefficient of the actual eight-row determinant is `a^43 · fast · slow`. -/
theorem top_eq_factored : rowMatrix.det.coeff 21 = jetScale ^ 43 * fastFactor * slowFactor := by
  rw [coeff_top, predictedTop_eq_factored]

/-- The rigid-motion factor `D^2 (D^2 + 1)^2`, by a kernel check of the quotient. -/
theorem rigid_dvd : X ^ 2 * (X ^ 2 + 1) ^ 2 ∣ rowMatrix.det := by
  have h : eqI (mulI [0, 0, 1, 0, 2, 0, 1] detQuot) detNum = true := by decide +kernel
  have h2 := evalI_eq_of_eqI (X : ℚ[X]) _ _ h
  rw [evalI_mulI] at h2
  have h3 : evalI (X : ℚ[X]) [0, 0, 1, 0, 2, 0, 1] = X ^ 2 * (X ^ 2 + 1) ^ 2 := by
    simp only [evalI_cons, evalI_nil]; push_cast; ring
  rw [det_rowMatrix, ← h2, h3]
  exact ⟨C (∏ i : Fin 8, (den i : ℚ)⁻¹) * evalI (X : ℚ[X]) detQuot, by ring⟩

/-- **The single-jet check of X155** (`EightRowCheck`), proved. -/
theorem eightRowCheck : EightRowCheck :=
  ⟨natDegree_rowMatrix_det, top_eq_factored, rigid_dvd⟩

end QS.AngularEight
