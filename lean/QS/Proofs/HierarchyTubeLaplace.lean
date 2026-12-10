module

public import QS.Proofs.HierarchyTube
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The vacuum divergence equation in Bishop coordinates, in the flux form of M145 (6).
This identity is valid at every tube point in the field domain. -/

@[expose] public section

namespace QS.BishopTube

open scoped ContDiff Topology

noncomputable section

variable {σ e₁ e₂ : ℝ → E3} {N : Set E3} {B : E3 → E3} {I : Set ℝ}

theorem tangent_deriv_normal (hf : IsBishopFrameOn σ e₁ e₂ I) (hI : IsOpen I) {s : ℝ} (hs : s ∈ I) :
    deriv (deriv σ) s = (complexCurvature σ e₁ e₂ s).re • e₁ s + (complexCurvature σ e₁ e₂ s).im • e₂ s := by
  have hT := (hf.differentiableAt_T s hs).hasDerivAt
  have he : (fun t => inner ℝ (deriv σ t) (deriv σ t)) =ᶠ[nhds s] fun _ => (1 : ℝ) :=
    Filter.eventuallyEq_of_mem (hI.mem_nhds hs) fun t ht => by simp [real_inner_self_eq_norm_sq,hf.unitSpeed t ht]
  have hz := (hT.inner ℝ hT).unique ((hasDerivAt_const s (1 : ℝ)).congr_of_eventuallyEq he)
  have hperp : inner ℝ (deriv (deriv σ) s) (deriv σ s) = 0 := by
    rw [real_inner_comm (deriv σ s) (deriv (deriv σ) s)] at hz
    rw [real_inner_comm]
    linarith
  simpa [hperp,complexCurvature] using hf.frame_expansion hs (deriv (deriv σ) s)

private theorem trace_zero (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) {x : E3}
    (hd : divergence B x = 0) :
    let M := fderiv ℝ B x
    inner ℝ (M (deriv σ s)) (deriv σ s) + inner ℝ (M (e₁ s)) (e₁ s) + inner ℝ (M (e₂ s)) (e₂ s) = 0 := by
  have ht := triple_fderiv_sum_eq_zero hd (e₁ s) (e₂ s) (deriv σ s)
  rw [cross_inner_cyclic,hf.cross_e₂_T hs,cross_inner_cyclic_right (e₁ s),← hf.e₂_eq s hs,
    hf.cross_e₁_e₂ hs,← real_inner_comm (deriv σ s)] at ht
  linarith

def flux (σ e₁ e₂ : ℝ → E3) (B : E3 → E3) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  inner ℝ (B (tube σ e₁ e₂ s y)) (deriv σ s)

def normalFlux (σ e₁ e₂ : ℝ → E3) (B : E3 → E3) (s : ℝ) (v : E3) (y : ℝ × ℝ) : ℝ :=
  inner ℝ v (B (tube σ e₁ e₂ s y))

private theorem partial_normalFlux (s : ℝ) (y : ℝ × ℝ) (v : E3)
    (hB : DifferentiableAt ℝ B (tube σ e₁ e₂ s y)) :
    let M := fderiv ℝ B (tube σ e₁ e₂ s y)
    partialFG (normalFlux σ e₁ e₂ B s v) 1 0 y = inner ℝ v (M (e₁ s)) ∧
    partialFG (normalFlux σ e₁ e₂ B s v) 0 1 y = inner ℝ v (M (e₂ s)) := by
  have d := ((innerSL ℝ v).hasFDerivAt.comp y (hB.hasFDerivAt.comp y (fibre_hasFDerivAt σ e₁ e₂ s y))).fderiv
  rw [partialFG_one_zero,partialFG_zero_one]
  change fderiv ℝ ((innerSL ℝ v) ∘ B ∘ tube σ e₁ e₂ s) y _ = _ ∧ fderiv ℝ ((innerSL ℝ v) ∘ B ∘ tube σ e₁ e₂ s) y _ = _
  rw [d]
  simp

theorem laplace (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I) (hI : IsOpen I)
    {s : ℝ} (hs : s ∈ I) (y : ℝ × ℝ) (hx : tube σ e₁ e₂ s y ∈ N) :
    let a := stretch σ e₁ e₂ s y
    let K := complexCurvature σ e₁ e₂ s
    let b₁ := normalFlux σ e₁ e₂ B s (e₁ s)
    let b₂ := normalFlux σ e₁ e₂ B s (e₂ s)
    deriv (fun r => flux σ e₁ e₂ B r y) s + a * (partialFG b₁ 1 0 y + partialFG b₂ 0 1 y) =
      K.re * b₁ y + K.im * b₂ y := by
  have hB := (hv.contDiffAt_B hx).differentiableAt (by simp)
  have ds := (hB.hasFDerivAt.comp_hasDerivAt s (curve_hasDerivAt hv hf hs y)).inner ℝ (hf.differentiableAt_T s hs).hasDerivAt
  have ht := trace_zero hf hs (hv.div_eq _ hx)
  dsimp only
  rw [(partial_normalFlux s y _ hB).1,(partial_normalFlux s y _ hB).2]
  change deriv (fun r => inner ℝ ((B ∘ fun t => tube σ e₁ e₂ t y) r) (deriv σ r)) s + _ = _
  rw [ds.deriv,tangent_deriv_normal hf hI hs]
  simp only [map_smul,real_inner_smul_left,real_inner_smul_right,inner_add_right,normalFlux]
  linear_combination (norm := (simp only [Function.comp_apply,real_inner_comm]; ring)) stretch σ e₁ e₂ s y * ht

end
end QS.BishopTube
