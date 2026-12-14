module

import QS.Lib.AngularDetKrylov
import QS.Lib.AngularDetSecond
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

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

/-- The second factor: the certificates of (21) and (19) reject a wrong coefficient and a wrong sign. -/
example : True := by
  fail_if_success
    have : ∀ (D : Derivation ℤ ℚ ℚ) (G : ℚ),
        (observability D (secondLeading G) ![1, 0, 0, 0]).det = 2 * D G ^ 2 - 2 * G * D (D G) := by
      intro D G
      rw [det_observability_secondLeading]; ring
  fail_if_success
    have : ∀ {A χ β J f c H B Cd Vu m pu Δ : ℚ}, J * c = β * f → H * c = χ →
        Δ = β * J - A ^ 2 * χ ^ 2 * B → Δ ≠ 0 → J ≠ 0 →
        (pu + Cd * (A ^ 2 * χ * H / Δ) + Vu * (-(A * β * H) / Δ)) - pu =
          (H / J) * (A * (Vu * c * B * (A ^ 2 * χ * H / Δ) + Cd * f * (-(A * β * H) / Δ) + Vu - m) + A * m) := by
      intro A χ β J f c H B Cd Vu m pu Δ hJc hHc hΔ hΔ0 hJ
      field_simp
      subst hHc
      linear_combination (Cd * A ^ 2 * H ^ 2) * hJc + (A * H * Vu) * hΔ
  trivial

end QS.AngularDetTests
