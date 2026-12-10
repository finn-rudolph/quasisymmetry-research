module

public import QS.Defs.Levels
public import QS.Defs.Pairs
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Comp

/-! Basic regularity and axis values of the scalars in the hierarchy. -/

public section

namespace QS

open scoped ContDiff Topology

variable {N : Set E3} {B u : E3 → E3} {γ σ : ℝ → E3} {I : Set ℝ}

theorem IsPair.isVacuumArc (hp : IsPair ∞ γ N B u) (ha : IsAxisArc γ B σ I) :
    IsVacuumArc N B σ I where
  isOpen := hp.isOpen
  contDiffOn := hp.contDiffOn_B
  curl_eq := hp.curl_B
  div_eq := hp.div_B
  image_subset := by
    rintro _ ⟨s, hs, rfl⟩
    exact hp.curve_subset (ha.mem_range s hs)
  arc := ⟨fun s _ => ⟨s, rfl⟩, ha.hasDerivAt, ha.norm_B⟩

theorem IsVacuumArc.contDiffAt_B (hv : IsVacuumArc N B σ I) {x : E3} (hx : x ∈ N) :
    ContDiffAt ℝ ∞ B x := hv.contDiffOn.contDiffAt (hv.isOpen.mem_nhds hx)

theorem IsVacuumArc.contDiffOn_F (hv : IsVacuumArc N B σ I) :
    ContDiffOn ℝ ∞ (fieldF B) N := hv.contDiffOn.norm_sq ℝ

theorem IsVacuumArc.contDiffOn_fieldDeriv (hv : IsVacuumArc N B σ I) {f : E3 → ℝ}
    (hf : ContDiffOn ℝ ∞ f N) : ContDiffOn ℝ ∞ (fieldDeriv B f) N :=
  (hf.fderiv_of_isOpen hv.isOpen (by simp)).clm_apply hv.contDiffOn

theorem IsVacuumArc.contDiffOn_G (hv : IsVacuumArc N B σ I) :
    ContDiffOn ℝ ∞ (fieldG B) N := hv.contDiffOn_fieldDeriv hv.contDiffOn_F

theorem IsVacuumArc.contDiffOn_H (hv : IsVacuumArc N B σ I) :
    ContDiffOn ℝ ∞ (fieldH B) N := hv.contDiffOn_fieldDeriv hv.contDiffOn_G

theorem IsVacuumArc.fieldF_axis (hv : IsVacuumArc N B σ I) {s : ℝ} (hs : s ∈ I) :
    fieldF B (σ s) = 1 := by simp [fieldF, hv.arc.norm_B s hs]

/-- Differentiating a scalar that is constant along the arc gives zero along the field. -/
theorem IsVacuumArc.fieldDeriv_axis_eq_zero (hv : IsVacuumArc N B σ I) (hI : IsOpen I)
    {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f N) {c : ℝ} (hc : ∀ t ∈ I, f (σ t) = c)
    {s : ℝ} (hs : s ∈ I) : fieldDeriv B f (σ s) = 0 := by
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s, hs, rfl⟩)
  have hd := ((hf.contDiffAt hn).differentiableAt (by simp)).hasFDerivAt.comp_hasDerivAt s
    (hv.arc.hasDerivAt s hs)
  have he : (fun _ => c) =ᶠ[𝓝 s] f ∘ σ :=
    (Filter.eventuallyEq_of_mem (hI.mem_nhds hs) hc).symm
  exact (hd.congr_of_eventuallyEq he).unique (hasDerivAt_const s c)

theorem IsVacuumArc.fieldG_axis (hv : IsVacuumArc N B σ I) (hI : IsOpen I) {s : ℝ} (hs : s ∈ I) :
    fieldG B (σ s) = 0 :=
  hv.fieldDeriv_axis_eq_zero hI hv.contDiffOn_F (fun _ ht => hv.fieldF_axis ht) hs

theorem IsVacuumArc.fieldH_axis (hv : IsVacuumArc N B σ I) (hI : IsOpen I) {s : ℝ} (hs : s ∈ I) :
    fieldH B (σ s) = 0 :=
  hv.fieldDeriv_axis_eq_zero hI hv.contDiffOn_G (fun _ ht => hv.fieldG_axis hI ht) hs

end QS
