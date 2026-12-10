module

public import QS.Proofs.BishopFrameAlgebra
public import QS.Proofs.FirstFibreCoefficients
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Transport of first fibre coefficients along a unit vacuum field line. -/

public section

namespace QS

open scoped ComplexConjugate ContDiff Topology

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ}

theorem IsVacuumArc.hasDerivAt_tangent (hv : IsVacuumArc N B σ I) (hI : IsOpen I) {s : ℝ} (hs : s ∈ I) :
    HasDerivAt (deriv σ) (fderiv ℝ B (σ s) (B (σ s))) s := by
  have hd := (hv.contDiffAt_B (hv.image_subset ⟨s, hs, rfl⟩)).differentiableAt (by simp)
  exact (hd.hasFDerivAt.comp_hasDerivAt s (hv.arc.hasDerivAt s hs)).congr_of_eventuallyEq
    (Filter.eventuallyEq_of_mem (hI.mem_nhds hs) fun t ht => (hv.arc.hasDerivAt t ht).deriv)

theorem IsVacuumArc.normalCoeff_fieldF (hv : IsVacuumArc N B σ I) (hI : IsOpen I) {s : ℝ} (hs : s ∈ I)
    (e₁ e₂ : ℝ → E3) :
    normalCoeff (gradient (fieldF B) (σ s)) (e₁ s) (e₂ s) = complexCurvature σ e₁ e₂ s := by
  have hx := hv.image_subset ⟨s, hs, rfl⟩
  rw [gradient_fieldF_eq ((hv.contDiffAt_B hx).differentiableAt (by simp)) (hv.curl_eq _ hx)]
  simp [normalCoeff, complexCurvature, (hv.hasDerivAt_tangent hI hs).deriv, real_inner_smul_left]

private theorem normalCoeff_fderiv_transverse (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) (v : E3) (hn : inner ℝ v (deriv σ s) = 0) :
    normalCoeff (fderiv ℝ B (σ s) v) (e₁ s) (e₂ s) =
      2 * conj (normalCoeff v (e₁ s) (e₂ s)) * quadrupole B σ e₁ e₂ s := by
  let M := fderiv ℝ B (σ s)
  have he := hf.frame_expansion hs v
  rw [hn, zero_smul, zero_add] at he
  have hm := congrArg (fun u => M u) he
  change M v = M (_ + _) at hm
  rw [map_add, map_smul, map_smul] at hm
  have htr := hv.transverse_trace hI hf hs
  have hc := hv.curl_eq _ (hv.image_subset ⟨s, hs, rfl⟩)
  have hoff : inner ℝ (M (e₂ s)) (e₁ s) = inner ℝ (M (e₁ s)) (e₂ s) :=
    (inner_fderiv_eq_of_curl_eq_zero hc _ _).trans (real_inner_comm _ _)
  have hdiag : inner ℝ (M (e₂ s)) (e₂ s) = -inner ℝ (M (e₁ s)) (e₁ s) := by
    dsimp [M]
    linarith
  change normalCoeff (M v) _ _ = _
  rw [hm]
  dsimp only [M] at hoff hdiag ⊢
  apply Complex.ext <;> simp [normalCoeff, quadrupole,
    inner_add_left, real_inner_smul_left, Complex.mul_re, Complex.mul_im, hoff, hdiag] <;> ring

private theorem hasDerivAt_complexMk {f g : ℝ → ℝ} {s u v : ℝ}
    (hf : HasDerivAt f u s) (hg : HasDerivAt g v s) :
    HasDerivAt (fun t => (⟨f t, g t⟩ : ℂ)) ⟨u, v⟩ s :=
  Complex.equivRealProdCLM.symm.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt s (hf.prodMk hg)

/-- For a scalar constant along the axis, covector transport gives the first jet of its
field derivative from the derivative of its first jet and the quadrupole. -/
theorem IsVacuumArc.hasDerivAt_normalCoeff (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) {f : E3 → ℝ}
    (hd : ContDiffAt ℝ ∞ f (σ s)) (hzero : fieldDeriv B f (σ s) = 0) :
    HasDerivAt (fun t => normalCoeff (gradient f (σ t)) (e₁ t) (e₂ t))
      (normalCoeff (gradient (fieldDeriv B f) (σ s)) (e₁ s) (e₂ s) -
        2 * conj (normalCoeff (gradient f (σ s)) (e₁ s) (e₂ s)) * quadrupole B σ e₁ e₂ s) s := by
  have hx := hv.image_subset ⟨s, hs, rfl⟩
  have ht := hv.arc.hasDerivAt s hs
  have hz : inner ℝ (gradient f (σ s)) (deriv σ s) = 0 := by
    rw [ht.deriv, inner_gradient_left]
    exact hzero
  rw [← normalCoeff_fderiv_transverse hv hI hf hs _ hz]
  have hgrad := (differentiableAt_gradient hd).hasFDerivAt.comp_hasDerivAt s ht
  rw [fderiv_gradient_along ((hv.contDiffAt_B hx).differentiableAt (by simp)) (hv.curl_eq _ hx) hd] at hgrad
  have component (e : ℝ → E3) (he : HasDerivAt e (-(inner ℝ (deriv (deriv σ) s) (e s)) • deriv σ s) s) :
      HasDerivAt (fun t => inner ℝ (gradient f (σ t)) (e t) / 2)
        (inner ℝ (gradient (fieldDeriv B f) (σ s)) (e s) / 2 -
          inner ℝ (fderiv ℝ B (σ s) (gradient f (σ s))) (e s) / 2) s := by
    have hcomp := (hgrad.inner ℝ he).div_const 2
    simpa only [Function.comp_apply, real_inner_smul_right, hz, mul_zero, zero_add, inner_sub_left, sub_div]
      using hcomp
  exact hasDerivAt_complexMk (component e₁ (hf.hasDerivAt_e₁ s hs)) (component e₂ (hf.hasDerivAt_e₂ s hs))

theorem IsVacuumArc.hasDerivAt_complexCurvature (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    HasDerivAt (complexCurvature σ e₁ e₂)
      (normalCoeff (gradient (fieldG B) (σ s)) (e₁ s) (e₂ s) -
        2 * conj (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s := by
  have he := hv.hasDerivAt_normalCoeff hI hf hs
    (hv.contDiffOn_F.contDiffAt (hv.isOpen.mem_nhds (hv.image_subset ⟨s, hs, rfl⟩))) (hv.fieldG_axis hI hs)
  rw [hv.normalCoeff_fieldF hI hs] at he
  exact he.congr_of_eventuallyEq (Filter.eventuallyEq_of_mem (hI.mem_nhds hs) fun t ht =>
    (hv.normalCoeff_fieldF hI ht e₁ e₂).symm)

theorem IsVacuumArc.normalCoeff_fieldG (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    normalCoeff (gradient (fieldG B) (σ s)) (e₁ s) (e₂ s) = axisG B σ e₁ e₂ s := by
  simp [axisG, (hv.hasDerivAt_complexCurvature hI hf hs).deriv]

theorem IsVacuumArc.hasDerivAt_axisG (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    HasDerivAt (axisG B σ e₁ e₂)
      (normalCoeff (gradient (fieldH B) (σ s)) (e₁ s) (e₂ s) -
        2 * conj (axisG B σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s := by
  have he := hv.hasDerivAt_normalCoeff hI hf hs
    (hv.contDiffOn_G.contDiffAt (hv.isOpen.mem_nhds (hv.image_subset ⟨s, hs, rfl⟩))) (hv.fieldH_axis hI hs)
  rw [hv.normalCoeff_fieldG hI hf hs] at he
  exact he.congr_of_eventuallyEq (Filter.eventuallyEq_of_mem (hI.mem_nhds hs) fun t ht =>
    (hv.normalCoeff_fieldG hI hf ht).symm)

theorem IsVacuumArc.fieldW_axis (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) {s : ℝ} (hs : s ∈ I) :
    fieldW B (σ s) = 4 * (conj (complexCurvature σ e₁ e₂ s) * axisG B σ e₁ e₂ s).im := by
  rw [fieldW, ← (hv.arc.hasDerivAt s hs).deriv, hf.triple_tangent hs,
    ← hv.normalCoeff_fieldF hI hs, ← hv.normalCoeff_fieldG hI hf hs]
  simp [normalCoeff, Complex.mul_im]
  ring

end QS
