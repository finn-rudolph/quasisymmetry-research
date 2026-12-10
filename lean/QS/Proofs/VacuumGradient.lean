module

public import QS.Proofs.VacuumArcCalculus
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Curl symmetry and transport of a scalar gradient under a vacuum field. -/

public section

namespace QS

open scoped ContDiff
open NWitness

theorem cross_inner_cyclic (a b c : E3) : inner ℝ (cross a b) c = inner ℝ a (cross b c) := by
  simp [inner_eq, cross_eq]
  ring

theorem cross_inner_cyclic_right (a b c : E3) : inner ℝ (cross a b) c = inner ℝ b (cross c a) := by
  rw [real_inner_comm, ← cross_inner_cyclic, real_inner_comm]

theorem inner_cross_repeat_right (a b : E3) : inner ℝ a (cross b a) = 0 := by
  simp [inner_eq, cross_eq]
  ring

private theorem expand_three (v : E3) :
    v = v 0 • EuclideanSpace.single 0 1 + v 1 • EuclideanSpace.single 1 1 +
      v 2 • EuclideanSpace.single 2 1 := by
  ext i
  fin_cases i <;> simp

private theorem linear_apply_coord (M : E3 →L[ℝ] E3) (v : E3) (i : Fin 3) :
    M v i = v 0 * M (EuclideanSpace.single 0 1) i + v 1 * M (EuclideanSpace.single 1 1) i +
      v 2 * M (EuclideanSpace.single 2 1) i := by
  conv_lhs => rw [expand_three v]
  simp

theorem inner_fderiv_eq_of_curl_eq_zero {B : E3 → E3} {x : E3} (hc : curl B x = 0) (v w : E3) :
    inner ℝ (fderiv ℝ B x v) w = inner ℝ v (fderiv ℝ B x w) := by
  have h (i : Fin 3) := congrArg (fun t : E3 => t i) hc
  have h₀ := h 0
  have h₁ := h 1
  have h₂ := h 2
  simp [curl, partialDeriv, sub_eq_zero] at h₀ h₁ h₂
  simp only [inner_eq, linear_apply_coord _ v, linear_apply_coord _ w]
  rw [h₀, h₁, h₂]
  ring

/-- Inserting the derivative of a trace-free field in each slot of the volume form gives zero. -/
theorem triple_fderiv_sum_eq_zero {B : E3 → E3} {x : E3} (hd : divergence B x = 0) (u v w : E3) :
    inner ℝ (cross (fderiv ℝ B x u) v) w + inner ℝ (cross u (fderiv ℝ B x v)) w +
      inner ℝ (cross u v) (fderiv ℝ B x w) = 0 := by
  simp [divergence, partialDeriv, Fin.sum_univ_three] at hd
  simp [inner_eq, cross_eq, linear_apply_coord _ u, linear_apply_coord _ v, linear_apply_coord _ w]
  linear_combination
    ((u 1 * v 2 - u 2 * v 1) * w 0 + (u 2 * v 0 - u 0 * v 2) * w 1 +
      (u 0 * v 1 - u 1 * v 0) * w 2) * hd

/-- The gradient of the squared strength of a curl-free field. -/
theorem gradient_fieldF_eq {B : E3 → E3} {x : E3} (hb : DifferentiableAt ℝ B x) (hc : curl B x = 0) :
    gradient (fieldF B) x = (2 : ℝ) • fderiv ℝ B x (B x) := by
  apply ext_inner_right ℝ
  intro v
  rw [inner_gradient_left]
  change fderiv ℝ (fun y => ‖B y‖ ^ 2) x v = _
  rw [hb.hasFDerivAt.norm_sq.fderiv, real_inner_smul_left,
    inner_fderiv_eq_of_curl_eq_zero hc]
  simp [innerSL_apply_apply, two_mul]

theorem differentiableAt_gradient {f : E3 → ℝ} {x : E3} (hf : ContDiffAt ℝ ∞ f x) :
    DifferentiableAt ℝ (gradient f) x := by
  let D : (E3 →L[ℝ] ℝ) →L[ℝ] E3 := (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  exact D.differentiableAt.comp x ((hf.fderiv_right (m := 1) (by simp)).differentiableAt one_ne_zero)

/-- Directional derivative of a gradient along a curl-free field. -/
theorem fderiv_gradient_along {B : E3 → E3} {f : E3 → ℝ} {x : E3}
    (hb : DifferentiableAt ℝ B x) (hc : curl B x = 0) (hf : ContDiffAt ℝ ∞ f x) :
    fderiv ℝ (gradient f) x (B x) = gradient (fieldDeriv B f) x - fderiv ℝ B x (gradient f x) := by
  let D : (E3 →L[ℝ] ℝ) →L[ℝ] E3 := (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  have hf' := (hf.fderiv_right (m := 1) (by simp)).differentiableAt one_ne_zero
  have hgrad : fderiv ℝ (gradient f) x = D.comp (fderiv ℝ (fderiv ℝ f) x) :=
    (D.hasFDerivAt.comp x hf'.hasFDerivAt).fderiv
  apply ext_inner_right ℝ
  intro v
  rw [hgrad, inner_sub_left, inner_gradient_left]
  unfold fieldDeriv
  rw [fderiv_clm_apply hf' hb,
    inner_fderiv_eq_of_curl_eq_zero hc, inner_gradient_left]
  change inner ℝ ((InnerProductSpace.toDual ℝ E3).symm (fderiv ℝ (fderiv ℝ f) x (B x))) v =
    fderiv ℝ f x (fderiv ℝ B x v) + fderiv ℝ (fderiv ℝ f) x v (B x) - fderiv ℝ f x (fderiv ℝ B x v)
  rw [InnerProductSpace.toDual_symm_apply, hf.isSymmSndFDerivAt (by simp) (B x) v]
  abel

end QS
