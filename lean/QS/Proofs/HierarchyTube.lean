module

public import QS.Proofs.HierarchyLocalPotential
public import QS.Proofs.BishopTransport
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

/-! The moving-tube equations (5)–(7) of M145. The formulas clear the scale factor;
their derivatives at the centre of a fibre therefore require no regularity of an inverse map. -/

@[expose] public section

namespace QS.BishopTube

open scoped ContDiff

noncomputable section

variable {σ e₁ e₂ : ℝ → E3} {N : Set E3} {B : E3 → E3} {I : Set ℝ}

def stretch (σ e₁ e₂ : ℝ → E3) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  1 - y.1 * (complexCurvature σ e₁ e₂ s).re - y.2 * (complexCurvature σ e₁ e₂ s).im

def axial (σ e₁ e₂ : ℝ → E3) (f : E3 → ℝ) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  deriv (fun r => f (tube σ e₁ e₂ r y)) s

def normalX (σ e₁ e₂ : ℝ → E3) (f : E3 → ℝ) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  partialFG (fun z => f (tube σ e₁ e₂ s z)) 1 0 y

def normalY (σ e₁ e₂ : ℝ → E3) (f : E3 → ℝ) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  partialFG (fun z => f (tube σ e₁ e₂ s z)) 0 1 y

theorem curve_hasDerivAt (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I)
    {s : ℝ} (hs : s ∈ I) (y : ℝ × ℝ) :
    HasDerivAt (fun r => tube σ e₁ e₂ r y) (stretch σ e₁ e₂ s y • deriv σ s) s := by
  have hσ := (hv.arc.hasDerivAt s hs).differentiableAt.hasDerivAt
  have h := (hσ.add ((hf.hasDerivAt_e₁ s hs).const_smul y.1)).add ((hf.hasDerivAt_e₂ s hs).const_smul y.2)
  convert h using 1
  · rfl
  change (1 - y.1 * _ - y.2 * _) • deriv σ s = _
  simp only [complexCurvature,smul_smul]
  module

theorem fibre_hasFDerivAt (σ e₁ e₂ : ℝ → E3) (s : ℝ) (y : ℝ × ℝ) :
    HasFDerivAt (tube σ e₁ e₂ s)
      (((ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight (e₁ s)) + ((ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight (e₂ s))) y :=
  (((hasFDerivAt_fst (𝕜 := ℝ) (p := y)).smul_const (e₁ s)).const_add
    (σ s)).add ((hasFDerivAt_snd (𝕜 := ℝ) (p := y)).smul_const (e₂ s))

theorem covector (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I)
    {s : ℝ} (hs : s ∈ I) (y : ℝ × ℝ) {f : E3 → ℝ} (hd : DifferentiableAt ℝ f (tube σ e₁ e₂ s y)) :
    let v := gradient f (tube σ e₁ e₂ s y)
    axial σ e₁ e₂ f s y = stretch σ e₁ e₂ s y * inner ℝ v (deriv σ s) ∧
    normalX σ e₁ e₂ f s y = inner ℝ v (e₁ s) ∧ normalY σ e₁ e₂ f s y = inner ℝ v (e₂ s) := by
  have h := hd.hasFDerivAt.comp_hasDerivAt s (curve_hasDerivAt hv hf hs y)
  have hd' := (hd.hasFDerivAt.comp y (fibre_hasFDerivAt σ e₁ e₂ s y)).fderiv
  refine ⟨?_,?_,?_⟩
  · change deriv (f ∘ fun r => tube σ e₁ e₂ r y) s = _
    rw [h.deriv,map_smul,inner_gradient_left,smul_eq_mul]
  · rw [normalX,partialFG_one_zero]
    change fderiv ℝ (f ∘ tube σ e₁ e₂ s) y _ = _
    rw [hd',inner_gradient_left]
    simp
  · rw [normalY,partialFG_zero_one]
    change fderiv ℝ (f ∘ tube σ e₁ e₂ s) y _ = _
    rw [hd',inner_gradient_left]
    simp

theorem frame_inner (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) (v w : E3) :
    inner ℝ v w = inner ℝ v (deriv σ s) * inner ℝ w (deriv σ s) +
      inner ℝ v (e₁ s) * inner ℝ w (e₁ s) + inner ℝ v (e₂ s) * inner ℝ w (e₂ s) := by
  conv_lhs => rw [hf.frame_expansion hs w]
  simp [inner_add_right,real_inner_smul_right,mul_comm]

theorem frame_volume (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) (u v w : E3) :
    let t := deriv σ s
    let a := e₁ s
    let b := e₂ s
    inner ℝ (cross u v) w =
      inner ℝ u t * (inner ℝ v a * inner ℝ w b - inner ℝ v b * inner ℝ w a) +
      inner ℝ v t * (inner ℝ w a * inner ℝ u b - inner ℝ w b * inner ℝ u a) +
      inner ℝ w t * (inner ℝ u a * inner ℝ v b - inner ℝ u b * inner ℝ v a) := by
  have det_id (t a b : E3) : inner ℝ (cross a b) t * inner ℝ (cross u v) w =
      inner ℝ u t * (inner ℝ v a * inner ℝ w b - inner ℝ v b * inner ℝ w a) +
      inner ℝ v t * (inner ℝ w a * inner ℝ u b - inner ℝ w b * inner ℝ u a) +
      inner ℝ w t * (inner ℝ u a * inner ℝ v b - inner ℝ u b * inner ℝ v a) := by
    simp [NWitness.inner_eq,NWitness.cross_eq]
    ring
  simpa [hf.cross_e₁_e₂ hs, real_inner_self_eq_norm_sq,hf.unitSpeed s hs] using det_id (deriv σ s) (e₁ s) (e₂ s)

theorem metric (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I)
    {s : ℝ} (hs : s ∈ I) (y : ℝ × ℝ) {f g : E3 → ℝ}
    (df : DifferentiableAt ℝ f (tube σ e₁ e₂ s y)) (dg : DifferentiableAt ℝ g (tube σ e₁ e₂ s y)) :
    let x := tube σ e₁ e₂ s y
    let a := stretch σ e₁ e₂ s y
    a^2 * inner ℝ (gradient f x) (gradient g x) =
      axial σ e₁ e₂ f s y * axial σ e₁ e₂ g s y + a^2 *
        (normalX σ e₁ e₂ f s y * normalX σ e₁ e₂ g s y + normalY σ e₁ e₂ f s y * normalY σ e₁ e₂ g s y) := by
  obtain ⟨df₀,df₁,df₂⟩ := covector hv hf hs y df
  obtain ⟨dg₀,dg₁,dg₂⟩ := covector hv hf hs y dg
  dsimp only
  rw [frame_inner hf hs,df₀,df₁,df₂,dg₀,dg₁,dg₂]
  ring

def area (σ e₁ e₂ : ℝ → E3) (f g : E3 → ℝ) (s : ℝ) (y : ℝ × ℝ) : ℝ :=
  normalX σ e₁ e₂ f s y * normalY σ e₁ e₂ g s y - normalY σ e₁ e₂ f s y * normalX σ e₁ e₂ g s y

theorem volume (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I)
    {s : ℝ} (hs : s ∈ I) (y : ℝ × ℝ) {f g h : E3 → ℝ}
    (df : DifferentiableAt ℝ f (tube σ e₁ e₂ s y)) (dg : DifferentiableAt ℝ g (tube σ e₁ e₂ s y))
    (dh : DifferentiableAt ℝ h (tube σ e₁ e₂ s y)) :
    let x := tube σ e₁ e₂ s y
    stretch σ e₁ e₂ s y * inner ℝ (cross (gradient f x) (gradient g x)) (gradient h x) =
      axial σ e₁ e₂ f s y * area σ e₁ e₂ g h s y + axial σ e₁ e₂ g s y * area σ e₁ e₂ h f s y +
      axial σ e₁ e₂ h s y * area σ e₁ e₂ f g s y := by
  obtain ⟨df₀,df₁,df₂⟩ := covector hv hf hs y df
  obtain ⟨dg₀,dg₁,dg₂⟩ := covector hv hf hs y dg
  obtain ⟨dh₀,dh₁,dh₂⟩ := covector hv hf hs y dh
  dsimp only [area]
  rw [frame_volume hf hs,df₀,df₁,df₂,dg₀,dg₁,dg₂,dh₀,dh₁,dh₂]
  ring

end
end QS.BishopTube
