module

public import QS.Defs.Rotation
public import QS.Defs.RegularBand
public import QS.Statements.AngularRigidity
public import QS.Statements.ForceFreeProfile
import QS.Proofs.ProfileForceFreeRotation
import QS.Proofs.ProfileForceFreeCurl
import QS.Proofs.ProfileForceFreeLeaf
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Companion 43 (`statements/ForceFreeProfile.md`) from the rotation of 41, lane M239.

`of_rotation`: in an angular filling with a rotation symmetry about a unit axis (the conclusion
`IsRotationSymmetry` of 41; the circle `IsAxisCircle` is used only for `‖e‖ = 1`), every
multiplier of `curl B = μ B` is a smooth profile of `s` on `U \ Γ`. The route follows
X162/force_free and X164/audit §4: `μ = ⟨curl B, B⟩/|B|²` on `U`; `B μ = 0` by `div curl = 0`;
`K μ = 0` because rotations preserve the curl; `∇μ ∥ ∇s` where `B × K ≠ 0`, `μ = 0` on open sets
where `B ∥ K` (zero-speed bands), hence everywhere by continuity (their boundaries); the joint
chart of each level gives constancy on the level; the inverse function theorem gives smoothness.
Force balance, the pressure and the primitive phase are not used.

`of_charts` is the same argument with only the fields it reads: an equilibrium on `U`, a regular
label on `U \ Γ`, one joint chart per level and the rotation. It is B6 of `QS.Rigidity` (lane
M282), whose fillings are not angular; `of_rotation` is its case of an angular filling.

`ForceFreeProfile_of_angularRigidity : AngularRigidity → ForceFreeProfile` is the full
implication; `QS.ForceFreeProfile.proof` applies it to `QS.AngularRigidity.proof`. -/

public section

namespace QS
namespace ProfileForceFree

open Set
open scoped ContDiff

/-- The argument of 43 on any equilibrium with a regular label, one joint chart on each level
and a rotation symmetry about a unit axis. This is B6 of the plan for `QS.Rigidity`
(rounds/R25/rigidity_formalization/plan.md §1), lane M282: only these fields are read. -/
theorem of_charts {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    (hE : IsEquilibrium U B p) (hL : IsRegularLabel (U \ Γ) B p s I)
    (hC : HasJointCharts (U \ Γ) B s I) (he : ‖e‖ = 1) (hR : IsRotationSymmetry U Γ B s I o e) :
    ForceFreeProfileOn U Γ B s I := by
  intro μ hμ
  have hU : IsOpen U := hE.isOpen
  have hV : IsOpen (U \ Γ) := hL.isOpen
  have hVU : U \ Γ ⊆ U := sdiff_subset
  have hB := hE.field_smooth
  have hne := hE.nonzero
  have hBd : ∀ y ∈ U, DifferentiableAt ℝ B y := fun y hy =>
    (hB.contDiffAt (hU.mem_nhds hy)).differentiableAt (by simp)
  have hμm : ∀ x ∈ U, mult B x = μ x := fun x hx => mult_eq (hμ x hx) (hne x hx)
  have hcurl : ∀ x ∈ U, curl B x = mult B x • B x := fun x hx => by
    rw [hμm x hx]; exact hμ x hx
  have hm : ContDiffOn ℝ ∞ (mult B) U := contDiffOn_mult hU hB hne
  have hmd : ∀ x ∈ U, DifferentiableAt ℝ (mult B) x := fun x hx =>
    (hm.contDiffAt (hU.mem_nhds hx)).differentiableAt (by simp)
  have hs : ContDiffOn ℝ ∞ s (U \ Γ) := hL.smooth
  have hsd : ∀ x ∈ U \ Γ, DifferentiableAt ℝ s x := fun x hx =>
    (hs.contDiffAt (hV.mem_nhds hx)).differentiableAt (by simp)
  have hmaps : ∀ v : ℝ, ∀ y ∈ U, rotatePoint o e v y ∈ U := fun v y hy => by
    rw [← (hR v).1]; exact mem_image_of_mem _ hy
  have hmrot : ∀ x ∈ U, ∀ v : ℝ, mult B (rotatePoint o e v x) = mult B x := fun x hx v =>
    mult_rotate he hU (hmaps v) hBd (hR v).2.1 hx
  have hsI : ∀ x ∈ U \ Γ, s x ∈ I := fun x hx => by
    rw [← hL.image_eq]; exact mem_image_of_mem s hx
  have hsrot : ∀ x ∈ U \ Γ, ∀ v : ℝ, s (rotatePoint o e v x) = s x := by
    intro x hx v
    have hmem : rotatePoint o e v x ∈ leaf (U \ Γ) s (s x) := by
      rw [← (hR v).2.2 (s x) (hsI x hx)]
      exact mem_image_of_mem _ ⟨hx, rfl⟩
    exact hmem.2
  have hmK : ∀ x ∈ U \ Γ, inner ℝ (gradient (mult B) x) (cross e (x - o)) = 0 := fun x hx => by
    rw [← fderiv_eq_inner_gradient]
    exact fderiv_generator_eq_zero (hmd x (hVU hx)) (hmrot x (hVU hx))
  have hsK : ∀ x ∈ U \ Γ, inner ℝ (gradient s x) (cross e (x - o)) = 0 := fun x hx => by
    rw [← fderiv_eq_inner_gradient]
    exact fderiv_generator_eq_zero (hsd x hx) (hsrot x hx)
  have hmB : ∀ x ∈ U \ Γ, inner ℝ (gradient (mult B) x) (B x) = 0 := fun x hx => by
    rw [← fderiv_eq_inner_gradient]
    exact fderiv_mult_field hU hB hne hE.solenoidal hcurl (hVU hx)
  have hsB : ∀ x ∈ U \ Γ, inner ℝ (gradient s x) (B x) = 0 := fun x hx => by
    rw [real_inner_comm]; exact hL.tangent x hx
  have hzero : ∀ W : Set E3, IsOpen W → W ⊆ U \ Γ →
      (∀ y ∈ W, cross (B y) (cross e (y - o)) = 0 ∧ cross e (y - o) ≠ 0) →
        ∀ y ∈ W, mult B y = 0 := by
    intro W hW hWV haz y hy
    rw [mult_def, inner_curl_self_eq_zero hW (fun z hz => hBd z (hVU (hWV hz))) haz hy, zero_div]
  have he0 : e ≠ 0 := by
    intro h; rw [h, norm_zero] at he; exact zero_ne_one he
  have hpar := cross_gradient_eq_zero hV he0 (hm.mono hVU) hs hmB hmK hsB hsK hzero
  have hfib : ∀ y ∈ U \ Γ, ∀ z ∈ U \ Γ, s y = s z → mult B y = mult B z := by
    intro y hy z hz hyz
    obtain ⟨X, hrep⟩ := hC (s y) (hsI y hy)
    have hrange := hrep.range_eq
    have hXu : ∀ u, X u ∈ leaf (U \ Γ) s (s y) := fun u => by
      rw [← hrange]; exact mem_range_self u
    obtain ⟨u, hu⟩ : y ∈ range X := by rw [hrange]; exact ⟨hy, rfl⟩
    obtain ⟨u', hu'⟩ : z ∈ range X := by rw [hrange]; exact ⟨hz, hyz.symm⟩
    rw [← hu, ← hu']
    exact eq_on_chart hV hrep.contDiff (fun u => (hXu u).1) (fun u => (hXu u).2) hs
      (hm.mono hVU) hL.regular hpar u u'
  refine ⟨fun t => mult B (Function.invFunOn s (U \ Γ) t), ?_, ?_⟩
  · have := contDiffOn_profile hV hs hL.regular (hm.mono hVU) hfib
    rwa [hL.image_eq] at this
  · intro x hx
    have hex : ∃ y ∈ U \ Γ, s y = s x := ⟨x, hx, rfl⟩
    rw [← hμm x (hVU hx)]
    exact hfib _ hx _ (Function.invFunOn_mem hex) (Function.invFunOn_eq hex).symm

/-- Companion 43 under the rotation symmetry supplied by 41. -/
theorem of_rotation {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    (hF : IsAngularFilling U Γ B p s I) (he : ‖e‖ = 1) (hR : IsRotationSymmetry U Γ B s I o e) :
    ForceFreeProfileOn U Γ B s I :=
  of_charts hF.equilibrium hF.label (fun t ht => by
    obtain ⟨X, -, -, -, hX, -⟩ := hF.angular t ht
    exact ⟨X, hX⟩) he hR

/-- The full implication 41 → 43. -/
theorem ForceFreeProfile_of_angularRigidity (h41 : AngularRigidity) : ForceFreeProfile := by
  intro U Γ B p s I hF
  obtain ⟨o, e, r, hc, hR⟩ := h41 U Γ B p s I hF
  exact of_rotation hF hc.1 hR

end ProfileForceFree
end QS
