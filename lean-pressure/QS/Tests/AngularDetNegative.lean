module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# M191 negative tests for the first factor of `a_21`

A wrong sign and a perturbed matrix are refuted at a rational point. Both certificate routes (the factored
rewrite and the direct expansion) fail on the wrong sign.
-/

open Matrix QS.AngularDet

namespace QS.AngularDetTests

/-- The wrong sign is false: at `β = J = x = 1`, `a = z = 0`, `B = -1` the first factor is `-1`. -/
theorem wrong_sign_false :
    ¬ ∀ β a B J x z : ℚ, (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2 := by
  intro h
  have h1 := h 1 0 (-1) 1 1 0
  rw [firstFactor_eq] at h1
  norm_num [fastDelta, krylovQuad] at h1

/-- A perturbed block (`J` replaced by `J + 1` in the matrix only) breaks the closed form. -/
theorem perturbed_block_false :
    ¬ ∀ β a B J x z : ℚ, (shiftedKrylov (fastBlock β a B (J + 1)) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) := by
  intro h
  have h1 := h 1 0 (-1) 1 1 0
  rw [firstFactor_eq] at h1
  norm_num [fastDelta, krylovQuad] at h1

/-- Both certificates reject the wrong sign: the factored rewrite and the direct expansion each leave a goal
that `ring` cannot close. -/
example : True := by
  fail_if_success
    have : ∀ β a B J x z : ℚ, (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
        B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2 := by
      intro β a B J x z
      rw [det_shiftedKrylov_fastBlock]; ring
  fail_if_success
    have : ∀ β a B J x z : ℚ, (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
        B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2 := by
      intro β a B J x z
      simp [shiftedKrylov, fastBlock, duRow, fastDelta, krylovQuad, pow_succ, vecMul, dotProduct,
        Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
      ring
  trivial

end QS.AngularDetTests
