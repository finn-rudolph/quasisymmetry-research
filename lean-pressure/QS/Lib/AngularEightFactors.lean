module

public import QS.Lib.AngularEightInput
import QS.Lib.AngularDetKrylov
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# The eight-row determinant at one jet: the two factors (M197)

The first factor `det [L_f M_f^3; …; L_f M_f^6]` is evaluated by M191's closed form
`firstFactor_firstRow` (`-256 B^6 Δ^5 (β B f^2 Ŝ^2 - J m^2)^2`), never by expanding `M_f^j`; the slow
`4 × 4` determinant by one Laplace step. Also the shared helpers `coeff_evalI_X` and `prod_den`.
Used by both the direct (`AngularEightFactored`) and the truncated (`AngularEightTruncated`) routes;
nothing here uses the determinant of the eight rows.
-/

public section

namespace QS.AngularEight

open Polynomial QS.AngularDet

/-- Coefficients of a dense polynomial evaluated at `X`. -/
theorem coeff_evalI_X : ∀ (p : IPoly) (n : ℕ), (evalI (X : ℚ[X]) p).coeff n = (p.getD n 0 : ℚ)
  | [], n => by simp
  | a :: p, 0 => by
    rw [evalI_cons, coeff_add, coeff_X_mul_zero, ← C_eq_intCast, coeff_C_zero]
    simp
  | a :: p, n + 1 => by
    rw [evalI_cons, coeff_add, coeff_X_mul, coeff_evalI_X p n, ← C_eq_intCast, coeff_C]
    simp

/-- The product of the row denominators. -/
theorem prod_den : ∏ i : Fin 8, (den i : ℚ)⁻¹ =
    (1 : ℚ) / 47341823036009169376154969048858780525734481205737532745820347073508909109714983119780656753080634837996216012452659200000000 := by
  simp only [Fin.prod_univ_eight, den, rowDen]
  norm_num

/-- **Factored route, first factor:** M191's closed form at the jet values. -/
theorem fastFactor_eq : fastFactor =
    -85515264919340610504150390625 / 215032755121823360287434853396866472918122496 := by
  rw [fastFactor, firstFactor_firstRow]
  norm_num [jetBeta, jetAChi, jetB, jetJ, jetF, jetS, jetM, fastDelta]

/-- **Factored route, second factor:** the slow `4 × 4` determinant at the jet. -/
theorem slowFactor_eq : slowFactor = -6548486113125 / 561100949472673792 := by
  rw [slowFactor, slowMatrix, Matrix.det_succ_row_zero]
  simp [Fin.sum_univ_succ, Matrix.det_fin_three, Fin.succAbove]
  norm_num

/-- X155's predicted top coefficient is `a^43 · fast · slow` (no determinant of the eight rows). -/
theorem predictedTop_eq_factored : predictedTop = jetScale ^ 43 * fastFactor * slowFactor := by
  rw [fastFactor_eq, slowFactor_eq, predictedTop, jetScale]
  norm_num

end QS.AngularEight
