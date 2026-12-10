module

public import QS.Statements.LevelTwo
import QS.Proofs.BishopTransport
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Tactic.Ring

/-! Read the first transverse derivatives of F, G and H and the value of W on the arc. -/

public section

namespace QS

open scoped ComplexConjugate ContDiff

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ} {h w : ℝ × ℝ → ℝ}

private theorem hasFDerivAt_residualH (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hp : IsFormalProfile h w) {s : ℝ} (hs : s ∈ I) :
    HasFDerivAt (residualH B h) (fderiv ℝ (fieldH B) (σ s) -
      (fderiv ℝ h (1, 0)).comp ((fderiv ℝ (fieldF B) (σ s)).prod (fderiv ℝ (fieldG B) (σ s)))) (σ s) := by
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s, hs, rfl⟩)
  have dF := (hv.contDiffOn_F.contDiffAt hn).differentiableAt (by simp)
  have dG := (hv.contDiffOn_G.contDiffAt hn).differentiableAt (by simp)
  have dH := (hv.contDiffOn_H.contDiffAt hn).differentiableAt (by simp)
  have dh := (hp.contDiffAt_h.differentiableAt (by simp)).hasFDerivAt
  have hp₀ : (fieldF B (σ s), fieldG B (σ s)) = (1, 0) :=
    Prod.ext (hv.fieldF_axis hs) (hv.fieldG_axis hI hs)
  rw [← hp₀] at dh ⊢
  exact dH.hasFDerivAt.sub (dh.comp (σ s) (dF.hasFDerivAt.prodMk dG.hasFDerivAt))

/-- Only the constant term of the formal profile relation enters level two. -/
theorem IsFormalProfile.partialG_zero_of_value_zero (hp : IsFormalProfile h w) (hz : h (1, 0) = 0) :
    partialFG h 0 1 (1, 0) = 0 := by
  simpa [partialFG_zero_zero, profileDefect, hz] using hp.relation 0 0

private theorem normalCoeff_residualH (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hp : IsFormalProfile h w) {s : ℝ} (hs : s ∈ I) (hz : h (1, 0) = 0) :
    normalCoeff (gradient (residualH B h) (σ s)) (e₁ s) (e₂ s) =
      normalCoeff (gradient (fieldH B) (σ s)) (e₁ s) (e₂ s) -
        (profileConstants h w).hF * complexCurvature σ e₁ e₂ s := by
  rw [← hv.normalCoeff_fieldF hI hs]
  have dR (v : E3) : fderiv ℝ (residualH B h) (σ s) v = fderiv ℝ (fieldH B) (σ s) v -
      fderiv ℝ (fieldF B) (σ s) v * partialFG h 1 0 (1, 0) := by
    rw [(hasFDerivAt_residualH hv hI hp hs).fderiv]
    change _ - fderiv ℝ h (1, 0) (_, _) = _
    rw [fderiv_apply_partialFG, hp.partialG_zero_of_value_zero hz]
    simp
  apply Complex.ext <;>
    simp [normalCoeff, profileConstants, dR, Complex.mul_im, Complex.mul_re] <;> ring

theorem LevelTwo.proof : LevelTwo := by
  intro N B σ a b hv e₁ e₂ hf h w hp
  rw [isLevel_two_iff_normalCoeff (fun _ hs => (hasFDerivAt_residualH hv isOpen_Ioo hp hs).differentiableAt)]
  constructor
  · intro hl s hs
    obtain ⟨hr, hn, hw⟩ := hl s hs
    have hz : h (1, 0) = 0 := by
      simpa [residualH, hv.fieldF_axis hs, hv.fieldG_axis isOpen_Ioo hs, hv.fieldH_axis isOpen_Ioo hs] using hr
    rw [normalCoeff_residualH hv isOpen_Ioo hp hs hz, sub_eq_zero] at hn
    have hK := hv.hasDerivAt_complexCurvature isOpen_Ioo hf hs
    have hg := hv.hasDerivAt_axisG isOpen_Ioo hf hs
    rw [hv.normalCoeff_fieldG isOpen_Ioo hf hs] at hK
    rw [hn] at hg
    refine ⟨hK, hg, ?_, hz⟩
    simpa [residualW, hv.fieldW_axis isOpen_Ioo hf hs, hv.fieldF_axis hs,
      hv.fieldG_axis isOpen_Ioo hs, sub_eq_zero] using hw
  · intro hl s hs
    obtain ⟨_, hg, hw, hz⟩ := hl s hs
    have he := (hv.hasDerivAt_axisG isOpen_Ioo hf hs).unique hg
    have hn := sub_left_inj.mp he
    exact ⟨by simp [residualH, hv.fieldH_axis isOpen_Ioo hs, hv.fieldF_axis hs, hv.fieldG_axis isOpen_Ioo hs, hz],
      by rw [normalCoeff_residualH hv isOpen_Ioo hp hs hz, hn, sub_self],
      by rw [residualW, hv.fieldW_axis isOpen_Ioo hf hs, hv.fieldF_axis hs, hv.fieldG_axis isOpen_Ioo hs, hw, sub_self]⟩

end QS
