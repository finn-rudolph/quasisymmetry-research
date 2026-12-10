module

public import QS.Proofs.VacuumArcCalculus
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Pointwise ODEs bootstrap the vacuum arc and its Bishop frame to smoothness on the open
parameter set. Consequently the curvature, quadrupole and axis slope admit all real derivatives. -/

public section

namespace QS

open scoped ContDiff ComplexConjugate

private theorem smooth_of_ode {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {I : Set ℝ} (hI : IsOpen I) {f v : ℝ → E} (h : ∀ s ∈ I, HasDerivAt f (v s) s)
    (step : ∀ n : ℕ, ContDiffOn ℝ n f I → ContDiffOn ℝ n v I) : ContDiffOn ℝ ∞ f I := by
  have hd : DifferentiableOn ℝ f I := fun s hs => (h s hs).differentiableAt.differentiableWithinAt
  apply contDiffOn_infty.mpr
  intro n
  induction n with
  | zero => exact contDiffOn_zero.mpr hd.continuousOn
  | succ n ih =>
    rw [Nat.cast_succ, contDiffOn_succ_iff_deriv_of_isOpen hI]
    exact ⟨hd, by simp, (step n ih).congr fun s hs => (h s hs).deriv⟩

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ}

theorem IsVacuumArc.contDiffOn_curve (hv : IsVacuumArc N B σ I) (hI : IsOpen I) : ContDiffOn ℝ ∞ σ I := by
  apply smooth_of_ode hI hv.arc.hasDerivAt
  intro n hn
  exact (hv.contDiffOn.of_le (by simp)).comp hn (fun s hs => hv.image_subset ⟨s, hs, rfl⟩)

theorem IsBishopFrameOn.contDiffOn_normals (hf : IsBishopFrameOn σ e₁ e₂ I)
    (hI : IsOpen I) (hσ : ContDiffOn ℝ ∞ σ I) : ContDiffOn ℝ ∞ e₁ I ∧ ContDiffOn ℝ ∞ e₂ I := by
  have hT : ContDiffOn ℝ ∞ (deriv σ) I := hσ.deriv_of_isOpen hI (by simp)
  have hT' : ContDiffOn ℝ ∞ (deriv (deriv σ)) I := hT.deriv_of_isOpen hI (by simp)
  have normal {e : ℝ → E3} (he : ∀ s ∈ I, HasDerivAt e (-(inner ℝ (deriv (deriv σ) s) (e s)) • deriv σ s) s) :
      ContDiffOn ℝ ∞ e I := by
    apply smooth_of_ode hI he
    intro n hn
    exact (((hT'.of_le (by simp)).inner ℝ hn).neg).smul (hT.of_le (by simp))
  exact ⟨normal hf.hasDerivAt_e₁, normal hf.hasDerivAt_e₂⟩

private theorem complex_mk_smooth {f g : ℝ → ℝ} (hf : ContDiffOn ℝ ∞ f I) (hg : ContDiffOn ℝ ∞ g I) :
    ContDiffOn ℝ ∞ (fun s => (⟨f s, g s⟩ : ℂ)) I :=
  Complex.equivRealProdCLM.symm.toContinuousLinearMap.contDiff.comp_contDiffOn (hf.prodMk hg)

theorem IsVacuumArc.contDiffOn_axisData (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    (hf : IsBishopFrameOn σ e₁ e₂ I) :
    ContDiffOn ℝ ∞ (complexCurvature σ e₁ e₂) I ∧
    ContDiffOn ℝ ∞ (axisG B σ e₁ e₂) I ∧ ContDiffOn ℝ ∞ (quadrupole B σ e₁ e₂) I := by
  have hσ := hv.contDiffOn_curve hI
  obtain ⟨h1,h2⟩ := hf.contDiffOn_normals hI hσ
  have hT : ContDiffOn ℝ ∞ (deriv σ) I := hσ.deriv_of_isOpen hI (by simp)
  have hT' : ContDiffOn ℝ ∞ (deriv (deriv σ)) I := hT.deriv_of_isOpen hI (by simp)
  have hK : ContDiffOn ℝ ∞ (complexCurvature σ e₁ e₂) I :=
    complex_mk_smooth (hT'.inner ℝ h1) (hT'.inner ℝ h2)
  have hDB : ContDiffOn ℝ ∞ (fun s => fderiv ℝ B (σ s)) I :=
    (hv.contDiffOn.fderiv_of_isOpen hv.isOpen (by simp)).comp hσ (fun s hs => hv.image_subset ⟨s, hs, rfl⟩)
  have hQ : ContDiffOn ℝ ∞ (quadrupole B σ e₁ e₂) I :=
    complex_mk_smooth ((((hDB.clm_apply h1).inner ℝ h1).sub ((hDB.clm_apply h2).inner ℝ h2)).div_const 4)
      ((((hDB.clm_apply h1).inner ℝ h2).add ((hDB.clm_apply h2).inner ℝ h1)).div_const 4)
  have hc : ContDiffOn ℝ ∞ (fun r => conj (complexCurvature σ e₁ e₂ r)) I :=
    Complex.conjCLE.toContinuousLinearMap.contDiff.comp_contDiffOn hK
  exact ⟨hK, (hK.deriv_of_isOpen hI (by simp)).add ((contDiffOn_const.mul hc).mul hQ), hQ⟩

end QS
