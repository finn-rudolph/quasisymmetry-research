module

public import QS.Proofs.VacuumGradient
import QS.Proofs.N_witness_lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Linear algebra of the oriented transverse plane and the trace-free part of the field derivative. -/

public section

namespace QS

open NWitness
open scoped ComplexConjugate

private theorem cross_cross_right (a b c : E3) :
    cross a (cross b c) = inner ℝ a c • b - inner ℝ a b • c := by
  ext i
  fin_cases i <;> simp [inner_eq, cross_eq] <;> ring

private theorem cross_cross_left (a b c : E3) :
    cross (cross a b) c = inner ℝ a c • b - inner ℝ b c • a := by
  ext i
  fin_cases i <;> simp [inner_eq, cross_eq] <;> ring

private theorem cofactor_expansion (a b c v : E3) :
    inner ℝ a (cross b c) • v = inner ℝ v (cross b c) • a +
      inner ℝ v (cross c a) • b + inner ℝ v (cross a b) • c := by
  ext i
  fin_cases i <;> simp [inner_eq, cross_eq] <;> ring

variable {σ e₁ e₂ : ℝ → E3} {I : Set ℝ}

theorem IsBishopFrameOn.cross_e₁_e₂ (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    cross (e₁ s) (e₂ s) = deriv σ s := by
  rw [hf.e₂_eq s hs, cross_cross_right, real_inner_self_eq_norm_sq, hf.norm_e₁ s hs,
    ← real_inner_comm (e₁ s), hf.inner_T_e₁ s hs]
  simp

theorem IsBishopFrameOn.cross_e₂_T (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    cross (e₂ s) (deriv σ s) = e₁ s := by
  rw [hf.e₂_eq s hs, cross_cross_left, real_inner_self_eq_norm_sq, hf.unitSpeed s hs,
    ← real_inner_comm (e₁ s), hf.inner_T_e₁ s hs]
  simp

theorem IsBishopFrameOn.frame_expansion (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) (v : E3) :
    v = inner ℝ v (deriv σ s) • deriv σ s + inner ℝ v (e₁ s) • e₁ s + inner ℝ v (e₂ s) • e₂ s := by
  have he := cofactor_expansion (deriv σ s) (e₁ s) (e₂ s) v
  rw [hf.cross_e₁_e₂ hs, hf.cross_e₂_T hs, ← hf.e₂_eq s hs, real_inner_self_eq_norm_sq, hf.unitSpeed s hs] at he
  simpa using he

theorem IsBishopFrameOn.triple_tangent (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) (v w : E3) :
    inner ℝ (cross v w) (deriv σ s) =
      inner ℝ v (e₁ s) * inner ℝ w (e₂ s) - inner ℝ v (e₂ s) * inner ℝ w (e₁ s) := by
  rw [← hf.cross_e₁_e₂ hs]
  simp [inner_eq, cross_eq]
  ring

/-- The two transverse diagonal entries of DB sum to zero on a unit vacuum arc. -/
theorem IsVacuumArc.transverse_trace {N : Set E3} {B : E3 → E3}
    (hv : IsVacuumArc N B σ I) (hI : IsOpen I) (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₁ s) + inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₂ s) = 0 := by
  have hx := hv.image_subset ⟨s, hs, rfl⟩
  have hT := (hv.arc.hasDerivAt s hs).deriv
  have hz := hv.fieldG_axis hI hs
  change fderiv ℝ (fieldF B) (σ s) (B (σ s)) = 0 at hz
  rw [← inner_gradient_left, gradient_fieldF_eq ((hv.contDiffAt_B hx).differentiableAt (by simp))
    (hv.curl_eq _ hx), real_inner_smul_left] at hz
  have htr := triple_fderiv_sum_eq_zero (hv.div_eq _ hx) (e₁ s) (e₂ s) (deriv σ s)
  rw [cross_inner_cyclic, hf.cross_e₂_T hs] at htr
  rw [cross_inner_cyclic_right (e₁ s), ← hf.e₂_eq s hs, hf.cross_e₁_e₂ hs, hT, ← real_inner_comm (B (σ s))] at htr
  linarith

end QS
