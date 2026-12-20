module

public import QS.Proofs.JoinInputsSetting
public import QS.Proofs.ZeroJoinMeridianInputs
import QS.Proofs.ZeroJoinFacts
import QS.Proofs.ZeroJoinReference
import QS.Proofs.ZeroJoinShrink
import QS.Proofs.ZeroJoinStrain
import QS.Proofs.ZeroJoinAverage
import QS.Proofs.ZeroJoinCompare
import QS.Proofs.AngularDefectBand
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.Analysis.Calculus.ContDiff.RCLike
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.Module

/-! Lane M316, A4 (`statements/IsodynamicJoinInputs.md`). Companion 34's construction of
`Meridian.Inputs` (`meridian_inputs`), from the `ZeroJoinSetting` parts of
`ZeroJoinMeridianCollar`, `ZeroJoinMeridianReference`, `ZeroJoinMeridianSegments`,
`ZeroJoinMeridianErrors`, `ZeroJoinMeridianJets` and `ZeroJoinMeridianInputs` (revision 6931591),
restated for `JoinSetting`. Changes against 34:
* the profile has `α c = A t₀` (34: `α c = 0`). Only the radial primitive is inverted, which
  needs `a t₀ ≠ 0`, as 34's collar already notes;
* `smooth_defect` is `contDiffOn_currentDefect`, without angular leaves;
* `transport_bound` asks `∇Ψ ≠ 0` at the point, which every point of an adapted `U` has. -/

@[expose] public section

namespace QS

open Set Metric Filter Topology
open scoped ContDiff

namespace JoinSetting

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

private theorem scalar_iso {r : ℝ → ℝ} {u v : ℝ} (hr : HasDerivAt r v u) (hv : v ≠ 0) :
    ∃ L : ℝ ≃L[ℝ] ℝ, HasFDerivAt r (L : ℝ →L[ℝ] ℝ) u := by
  refine ⟨ContinuousLinearEquiv.unitsEquivAut ℝ (Units.mk0 v hv), ?_⟩
  convert hr.hasFDerivAt using 1
  refine ContinuousLinearMap.ext fun y => ?_
  simp [ContinuousLinearEquiv.unitsEquivAut_apply]

variable (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
include h

/-- The pairing expressed as a smooth function of the primitive near its joining value. -/
theorem pairing_profile {c : ℝ} (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ α : ℝ → ℝ, α c = A t₀ ∧ (∀ᶠ u in 𝓝 c, ContDiffAt ℝ ∞ α u) ∧
      ∀ x ∈ leaf V s t₀, ∀ᶠ y in 𝓝 x, α (Ψ y) = A (s y) := by
  obtain ⟨r, hr, hd, hΨ⟩ := h.action.radial
  have ho := h.band.label.interval_open
  have ht := ho.mem_nhds h.mem
  have h0 : r t₀ = c := by
    obtain ⟨x, hx, hs⟩ := h.band.label.image_eq.symm ▸ h.mem
    rw [← hc x ⟨hx, hs⟩, hΨ x hx, hs]
  obtain ⟨L, hL⟩ := scalar_iso (hd t₀ h.mem) h.speed_ne_zero
  have hrt := hr.contDiffAt ht
  let H := hrt.toOpenPartialHomeomorph r hL (by simp)
  have hs : t₀ ∈ H.source := hrt.mem_toOpenPartialHomeomorph_source _ _
  have hu : r t₀ ∈ H.target := H.map_source hs
  have hleft : H.symm (r t₀) = t₀ := H.left_inv hs
  rw [← h0]
  refine ⟨A ∘ H.symm, by rw [Function.comp_apply, hleft], ?_, ?_⟩
  · have hnear : ∀ᶠ t in 𝓝 t₀, t ∈ I ∧ a t ≠ 0 :=
      (eventually_mem_set.mpr ht).and
        ((h.action.speed_smooth.continuousOn.continuousAt ht).eventually_ne h.speed_ne_zero)
    have hi : Tendsto H.symm (𝓝 (r t₀)) (𝓝 t₀) := by
      simpa only [ContinuousAt, hleft] using H.continuousAt_symm hu
    filter_upwards [H.open_target.mem_nhds hu, hi.eventually hnear] with u hut hu'
    obtain ⟨M, hM⟩ := scalar_iso (hd _ hu'.1) hu'.2
    exact (h.action.pairing_smooth.contDiffAt (ho.mem_nhds hu'.1)).comp u
      (H.contDiffAt_symm hut hM (hr.contDiffAt (ho.mem_nhds hu'.1)))
  · intro x hx
    have hv := h.band.label.isOpen.mem_nhds hx.1
    have hsx := h.band.label.smooth.continuousOn.continuousAt hv
    have hs' : H.source ∈ 𝓝 (s x) := by rw [hx.2]; exact H.open_source.mem_nhds hs
    filter_upwards [hv, hsx.preimage_mem_nhds hs'] with y hy hy'
    rw [Function.comp_apply, hΨ y hy, show H.symm (r (s y)) = s y from H.left_inv hy']

theorem leaf_rotates (x : E3) (hx : x ∈ leaf V s t₀) (φ : ℝ) :
    rotatePoint o e φ x ∈ leaf V s t₀ :=
  rotatePoint_mem_leaf h.action.action h.unit h.action.label_invariant
    (eqOn_of_matchesRotationToAllOrders h.flat) x hx φ

theorem grad_eq_on_leaf {x : E3} (hx : x ∈ leaf V s t₀) :
    gradient (orbitMean o e Ψ) x = gradient Ψ x := by
  obtain ⟨r, hr, hrV⟩ := (h.band.label.compact _ h.mem).exists_cthickening_subset_open
    h.band.label.isOpen (show leaf V s t₀ ⊆ V from fun _ hy => hy.1)
  rw [gradient, h.fderiv_orbitMean_eq_on_leaf hr hrV x hx]
  rfl

theorem grad_ne_on_leaf {x : E3} (hx : x ∈ leaf V s t₀) : gradient Ψ x ≠ 0 := by
  rw [h.action.speed x hx.1, hx.2]
  exact smul_ne_zero h.speed_ne_zero (h.band.label.regular _ hx.1)

/-- The collar works for both signs and the entire joining torus. The central level
of the averaged primitive in it is exactly the original joining leaf. -/
theorem meridian_collar {c : ℝ} (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ (α : ℝ → ℝ) (r : ℝ), 0 < r ∧ α c = A t₀ ∧
      (Meridian.reference o e Ψ α).Adapted (thickening r (leaf V s t₀)) V Ψ s A ∧
      ∀ x ∈ thickening r (leaf V s t₀), orbitMean o e Ψ x = c ↔ x ∈ leaf V s t₀ := by
  set S := leaf V s t₀
  obtain ⟨α, hα, hαs, hαA⟩ := h.pairing_profile hc
  obtain ⟨r, hr, hrV, hlevel⟩ := h.orbitMean_level hc
  have hψ := h.contDiffOn_orbitMean_collar hrV
  let U := {x | x ∈ thickening r S ∧ α (Ψ x) = A (s x) ∧
    ContDiffAt ℝ ∞ α (Ψ x) ∧ ContDiffAt ℝ ∞ α (orbitMean o e Ψ x) ∧
    rotationField o e x ≠ 0 ∧ gradient Ψ x ≠ 0 ∧ gradient (orbitMean o e Ψ) x ≠ 0}
  have hsub : S ⊆ interior U := by
    intro x hx
    apply mem_interior_iff_mem_nhds.mpr
    have hv := h.band.label.isOpen.mem_nhds hx.1
    have hw := isOpen_thickening.mem_nhds (self_subset_thickening hr S hx)
    have h₁ : Tendsto Ψ (𝓝 x) (𝓝 c) := by
      simpa only [ContinuousAt, hc x hx] using h.action.primitive.smooth.continuousOn.continuousAt hv
    have he : orbitMean o e Ψ x = c := orbitMean_eq_of_const h.leaf_rotates hc hx
    have h₂ : Tendsto (orbitMean o e Ψ) (𝓝 x) (𝓝 c) := by
      simpa only [ContinuousAt, he] using hψ.continuousOn.continuousAt hw
    have hR := (contDiff_rotationField o e).continuous.continuousAt.eventually_ne
      (h.rotationField_ne_zero x hx)
    have hG := ((contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).continuousOn.continuousAt hv).eventually_ne (h.grad_ne_on_leaf hx)
    have hg := ((contDiffOn_gradient hψ isOpen_thickening).continuousOn.continuousAt hw).eventually_ne
      (show gradient (orbitMean o e Ψ) x ≠ 0 by rw [h.grad_eq_on_leaf hx]; exact h.grad_ne_on_leaf hx)
    filter_upwards [hw, hαA x hx, h₁.eventually hαs, h₂.eventually hαs, hR, hG, hg]
      with y hy hy' hs₁ hs₂ hRy hGy hgy
    exact ⟨hy, hy', hs₁, hs₂, hRy, hGy, hgy⟩
  obtain ⟨δ, hδ, hδU⟩ := (h.band.label.compact t₀ h.mem).exists_cthickening_subset_open
    isOpen_interior hsub
  have hs : thickening δ S ⊆ U :=
    (thickening_subset_cthickening δ S).trans (hδU.trans interior_subset)
  have hs' : thickening δ S ⊆ thickening r S := fun _ hx => (hs hx).1
  have hsc := hs'.trans (thickening_subset_cthickening r S)
  refine ⟨α, δ, hδ, hα, ⟨?_, hsc.trans hrV, fun _ hx => (hs hx).2.1,
    fun _ hx => (hs hx).2.2.1, fun _ hx => (hs hx).2.2.2.2.2.1⟩,
    fun x hx => ⟨hlevel x (hsc hx), orbitMean_eq_of_const h.leaf_rotates hc⟩⟩
  exact ⟨isOpen_thickening, h.unit, fun _ hx => rotatePoint_mem_thickening h.unit h.leaf_rotates hx,
    orbitMean_rotatePoint h.unit o Ψ, hψ.mono hs', fun _ hx => (hs hx).2.2.2.1,
    fun _ hx => (hs hx).2.2.2.2.1, fun _ hx => (hs hx).2.2.2.2.2.2⟩

end JoinSetting

end QS

namespace QS

open Set
open scoped ContDiff

namespace JoinSetting

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}
  {U W : Set E3} {α : ℝ → ℝ}
  (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)

include h

theorem smooth_defect : ContDiffOn ℝ ∞ (currentDefect B Φ) V :=
  contDiffOn_currentDefect h.band.equilibrium h.action.action

theorem field_eq_rebuild {x : E3} (hx : x ∈ V) (ha : α (Ψ x) = A (s x)) :
    B x = Meridian.rebuild α (K x, gradient Ψ x, Ψ x) := by
  simp only [Meridian.rebuild, ha, ← h.field_reconstruction x hx]
  rw [inv_smul_smul₀ (pow_ne_zero _ (norm_ne_zero_iff.mpr (h.action.action.nonzero x hx)))]

/-- A uniform bound on any compact subcollar, in a form adapted to the product norm. -/
theorem reference_bound (ha : (Meridian.reference o e Ψ α).Adapted U V Ψ s A)
    (hw : IsCompact W) (hwU : W ⊆ U) :
    ∃ C ≥ 0, ∀ x ∈ W, ‖B x - (Meridian.reference o e Ψ α).star x‖ ≤
      C * max ‖(K - rotationField o e) x‖
        (max ‖gradient Ψ x - gradient (orbitMean o e Ψ) x‖ ‖Ψ x - orbitMean o e Ψ x‖) := by
  let f := Meridian.reference o e Ψ α
  let g := fun x => (K x, gradient Ψ x, Ψ x)
  let j := fun x => (f.R x, gradient f.ψ x, f.ψ x)
  have hg : ContinuousOn g W :=
    (h.action.action.generator_smooth.continuousOn.prodMk
      ((contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).continuousOn.prodMk
        h.action.primitive.smooth.continuousOn)).mono (hwU.trans ha.subset)
  have hj : ContinuousOn j W :=
    (f.smooth_R.continuous.continuousOn.prodMk
      (ha.regular.smooth_grad.continuousOn.prodMk ha.regular.smooth.continuousOn)).mono hwU
  have hc := (hw.image_of_continuousOn hg).union (hw.image_of_continuousOn hj)
  obtain ⟨L, hL⟩ : ∃ L, LipschitzOnWith L (Meridian.rebuild α) (g '' W ∪ j '' W) := by
    refine LocallyLipschitzOn.exists_lipschitzOnWith_of_compact hc fun z hz => ?_
    have hd : ContDiffAt ℝ 1 (Meridian.rebuild α) z := by
      rcases hz with ⟨x, hx, rfl⟩ | ⟨x, hx, rfl⟩
      · exact Meridian.smooth_rebuild (h.action.action.nonzero _ (ha.subset (hwU hx)))
          (ha.actualSmooth _ (hwU hx))
      · exact Meridian.smooth_rebuild (ha.regular.axis _ (hwU hx)) (ha.regular.profile _ (hwU hx))
    obtain ⟨L', t, ht, hlip⟩ := hd.exists_lipschitzOnWith
    exact ⟨L', t, mem_nhdsWithin_of_mem_nhds ht, hlip⟩
  refine ⟨L, L.2, fun x hx => ?_⟩
  have he := hL.dist_le_mul (x := g x) (y := j x)
    (Or.inl ⟨x, hx, rfl⟩) (Or.inr ⟨x, hx, rfl⟩)
  rw [dist_eq_norm, Prod.dist_eq, Prod.dist_eq, dist_eq_norm, dist_eq_norm, dist_eq_norm] at he
  rw [h.field_eq_rebuild (ha.subset (hwU hx)) (ha.actual _ (hwU hx)),
    ha.regular.star_eq_rebuild (hwU hx)]
  exact he

theorem defect_bound (ha : (Meridian.reference o e Ψ α).Adapted U V Ψ s A)
    (hw : IsCompact W) (hwU : W ⊆ U) :
    ∃ C ≥ 0, ∀ x ∈ W, |currentDefect B Φ x| ≤ C * ‖fderiv ℝ (K - rotationField o e) x‖ := by
  have hwV := hwU.trans ha.subset
  have hc : ContinuousOn (fun x => 2 * ‖B x‖ / ‖gradient Ψ x‖) W :=
    (continuousOn_const.mul (h.band.equilibrium.field_smooth.continuousOn.mono hwV).norm).div
      ((contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).continuousOn.mono hwV).norm
      fun _ hx => norm_ne_zero_iff.mpr (ha.nonzero _ (hwU hx))
  obtain ⟨C, hC⟩ := hw.exists_bound_of_continuousOn hc
  refine ⟨max C 0, le_max_right _ _, fun x hx => ?_⟩
  have hg := norm_pos_iff.mpr (ha.nonzero _ (hwU hx))
  have hb := h.abs_defect_mul_le x (hwV hx)
  have hC' := hC x hx
  rw [Real.norm_eq_abs] at hC'
  refine le_trans ?_ (mul_le_mul_of_nonneg_right
    ((le_abs_self _).trans (hC'.trans (le_max_left _ _))) (norm_nonneg _))
  rw [div_mul_eq_mul_div, le_div_iff₀ hg]
  rw [sq, ← mul_assoc] at hb
  exact le_of_mul_le_mul_right hb hg

variable {f : Meridian}

theorem strain_bound {x : E3} (hx : x ∈ V) :
    ‖f.strain (K - rotationField o e) (currentDefect B Φ) x‖ ≤
      2 * ‖fderiv ℝ (K - rotationField o e) x‖ * ‖B x - f.star x‖ +
        |currentDefect B Φ x| * ‖gradient Ψ x - gradient f.ψ x‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro w
  rw [Real.norm_eq_abs, Meridian.strain_apply]
  exact h.strain_reference_error x hx w

theorem transport_bound {x : E3} (hx : x ∈ V) (hg : gradient Ψ x ≠ 0) :
    ‖f.transport (currentDefect B Φ) x‖ ≤
      ‖fderiv ℝ (currentDefect B Φ) x‖ * ‖B x - f.star x‖ := by
  have he := (fderiv ℝ (currentDefect B Φ) x).le_opNorm (B x - f.star x)
  rw [map_sub, h.defect_transport hx hg, zero_sub, norm_neg] at he
  exact he

end JoinSetting

end QS

namespace QS.JoinSetting

open Set Metric Filter Topology

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- The geometry used for (1), with the radius and sign quantifiers of the two mode lemmas. -/
theorem meridian_slabs (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    {c : ℝ} (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ (α : ℝ → ℝ) (U : Set E3), α c = A t₀ ∧ (Meridian.reference o e Ψ α).Adapted U V Ψ s A ∧
      ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) →
        Meridian.Slabs (leaf V s t₀) (cthickening r (leaf V s t₀)) U
          (joinSlab (leaf V s t₀) o e Ψ c r τ) := by
  set S := leaf V s t₀
  obtain ⟨α, d, hd, hα, ha, hl⟩ := h.meridian_collar hc
  obtain ⟨r₁, hr₁, -, hs⟩ := h.joinSlab_subset hc
  refine ⟨α, thickening d S, hα, ha, min (d/2) r₁, by positivity, fun r hr τ hτ => ?_⟩
  have hin := cthickening_subset_thickening' hd
    (show r < d by linarith [hr.2.trans (min_le_left _ _)]) S
  apply ha.regular.slabs (h.band.label.compact t₀ h.mem) hr.1 hin
    (c := c) (fun x hx => (hl x hx).mp)
  · intro ε
    rcases hτ with rfl | rfl
    · refine ⟨c, c+ε, by ring, Or.inl rfl, ?_⟩
      ext x
      simp only [S, joinSlab, Meridian.reference, mem_ofPred_eq, mem_Icc, one_mul,
        sub_nonneg, sub_le_iff_le_add, add_comm ε c]
    · refine ⟨c-ε, c, by ring, Or.inr rfl, ?_⟩
      ext x
      simp only [S, joinSlab, Meridian.reference, mem_ofPred_eq, mem_Icc, neg_one_mul, neg_sub,
        sub_nonneg]
      exact and_congr_right fun _ => by constructor <;> rintro ⟨h₁,h₂⟩ <;> constructor <;> linarith
  · intro δ hδ
    obtain ⟨ε₁, he, hsub⟩ := hs r ⟨hr.1, hr.2.trans (min_le_right _ _)⟩ τ hτ
      _ isOpen_thickening (self_subset_thickening hδ S)
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (gt_mem_nhds he)]
      with ε hε (he' : ε < ε₁)
    exact hsub ε ⟨hε, he'.le⟩

end QS.JoinSetting

namespace QS.JoinSetting

open Set Metric Filter Topology Meridian
open scoped ContDiff

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ c r τ : ℝ}
  {U : Set E3} {α : ℝ → ℝ} {D : ℝ → Set E3} {C : Set E3}
  (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
  (ha : (Meridian.reference o e Ψ α).Adapted U V Ψ s A)
  (hs : Slabs (leaf V s t₀) C U D)

include h ha hs

theorem primitive_bound (hrot : ∀ ε, ∀ x ∈ D ε, ∀ φ, rotatePoint o e φ x ∈ D ε) :
    Bound D (amplitude D (K - rotationField o e)) 1 (Ψ - orbitMean o e Ψ) := by
  have hv := h.contDiffOn_departure.continuousOn.mono ha.subset
  have hcu := hs.inside.trans ha.subset
  obtain ⟨G, hG⟩ := hs.compact.exists_bound_of_continuousOn
    ((contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).continuousOn.mono hcu)
  refine ⟨2 * Real.pi * max G 0, by positivity, Eventually.of_forall fun ε x hx => ?_⟩
  rw [Pi.sub_apply, Real.norm_eq_abs, Real.rpow_one, mul_assoc]
  have hw := fun φ => hs.subset _ (hrot _ _ hx φ)
  exact h.abs_sub_orbitMean_le (fun φ => hcu (hw φ))
    (fun φ => (hG _ (hw φ)).trans (le_max_left _ _))
    (fun φ => (hs.amplitude_bounds hv ε).2 _ (hrot _ _ hx φ))

variable {F : ℝ → ℝ}

theorem grad_order (hf : Rapid F) (hp : Order D F 1 (Ψ - orbitMean o e Ψ)) :
    Order D F 1 (gradient Ψ - gradient (orbitMean o e Ψ)) := by
  have hΨ := h.action.primitive.smooth.mono ha.subset
  have hψ : ContDiffOn ℝ ∞ (orbitMean o e Ψ) U := ha.regular.smooth
  have hd := hs.fderiv_order hf (hΨ.sub hψ) hp
  intro b hb hb'
  refine (hd b hb hb').compare zero_le_one fun ε x hx => ?_
  have hu := hs.inside (hs.subset _ hx)
  rw [one_mul, fderiv_fun_sub (ha.regular.diff hΨ hu) (ha.regular.diff hψ hu),
    Pi.sub_apply, gradient, gradient, ← map_sub, LinearIsometryEquiv.norm_map]

theorem field_order (hf : Rapid F) (hv : Order D F 1 (K - rotationField o e))
    (hp : Order D F 1 (Ψ - orbitMean o e Ψ))
    (hg : Order D F 1 (gradient Ψ - gradient (orbitMean o e Ψ))) :
    Order D F 1 (B - (Meridian.reference o e Ψ α).star) := by
  obtain ⟨L, hL, hB⟩ := h.reference_bound ha hs.compact hs.inside
  intro b hb hb'
  obtain ⟨J, hJ, hj⟩ := hv _ hb hb'
  obtain ⟨P, hP, hp'⟩ := hp _ hb hb'
  obtain ⟨G, hG, hg'⟩ := hg _ hb hb'
  refine ⟨L * max J (max G P), by positivity, ?_⟩
  filter_upwards [hj, hp', hg'] with ε h₁ h₂ h₃
  intro x hx
  have hF := hf.nonneg ε
  rw [Pi.sub_apply, mul_assoc, max_mul_of_nonneg _ _ (by positivity),
    max_mul_of_nonneg _ _ (by positivity)]
  exact (hB x (hs.subset _ hx)).trans (mul_le_mul_of_nonneg_left
    (max_le_max (h₁ x hx) (max_le_max (h₃ x hx) (h₂ x hx))) hL)

theorem defect_order (hd : Order D F 1 (fderiv ℝ (K - rotationField o e))) :
    Order D F 1 (currentDefect B Φ) := by
  obtain ⟨L, hL, hH⟩ := h.defect_bound ha hs.compact hs.inside
  intro b hb hb'
  refine (hd _ hb hb').compare hL fun ε x hx => ?_
  rw [Real.norm_eq_abs]
  exact hH x (hs.subset _ hx)

theorem strain_order (hf : Rapid F) (hd : Order D F 1 (fderiv ℝ (K - rotationField o e)))
    (hB : Order D F 1 (B - (Meridian.reference o e Ψ α).star))
    (hg : Order D F 1 (gradient Ψ - gradient (orbitMean o e Ψ)))
    (hH : Order D F 1 (currentDefect B Φ)) :
    Order D F 2 ((Meridian.reference o e Ψ α).strain (K - rotationField o e) (currentDefect B Φ)) := by
  have h₁ := hd.mul_norm hB hf
  have h₂ := hH.mul_norm hg hf
  intro b hb hb'
  have hl : Bound D F b (fun x => 2 * (‖fderiv ℝ (K - rotationField o e) x‖ *
      ‖(B - (Meridian.reference o e Ψ α).star) x‖)) :=
    (h₁ b hb hb').compare (show (0:ℝ) ≤ 2 by norm_num) fun _ _ _ => by rw [norm_mul]; norm_num
  refine hl.sum_bound (h₂ b hb hb') fun ε x hx => ?_
  simp only [Pi.sub_apply, Real.norm_eq_abs, abs_of_nonneg (show (0:ℝ) ≤ 2 by norm_num),
    abs_mul, abs_norm, abs_abs, ← mul_assoc]
  exact h.strain_bound (ha.subset (hs.inside (hs.subset ε hx)))

/-- Full reference estimates for an invariant slab family with the segment geometry. -/
theorem estimates_of_slabs (hrot : ∀ ε, ∀ x ∈ D ε, ∀ φ, rotatePoint o e φ x ∈ D ε) :
    Estimates (Meridian.reference o e Ψ α) D (amplitude D (K - rotationField o e))
      (K - rotationField o e) B Ψ (currentDefect B Φ) := by
  have hv := h.contDiffOn_departure.mono ha.subset
  have hf := hs.rapid_amplitude hv h.flat
  have hv' := hs.amplitude_order hv.continuousOn hf
  have hd := hs.fderiv_order hf hv hv'
  have hp := (h.primitive_bound ha hs hrot).order hf
  have hg := h.grad_order ha hs hf hp
  have hB := h.field_order ha hs hf hv' hp hg
  have hH := h.defect_order ha hs hd
  have hHs := h.smooth_defect.mono ha.subset
  have hstrain := h.strain_order ha hs hf hd hB hg hH
  have htr : Order D (amplitude D (K - rotationField o e)) 2
      ((Meridian.reference o e Ψ α).transport (currentDefect B Φ)) :=
    (hs.fderiv_order hf hHs hH).quadratic hB hf fun ε _ hx =>
      h.transport_bound (ha.subset (hs.inside (hs.subset ε hx)))
        (ha.nonzero _ (hs.inside (hs.subset ε hx)))
  exact ⟨hf, fun j => hs.jets hf j hv hv',
    fun j => hs.jets hf j ((h.action.primitive.smooth.mono ha.subset).sub ha.regular.smooth) hp,
    fun j => hs.jets hf j ((h.band.equilibrium.field_smooth.mono ha.subset).sub
      ha.regular.smooth_star) hB,
    fun j => hs.jets hf j hHs hH,
    fun ε x hx => h.divergence_departure x (ha.subset (hs.inside (hs.subset ε hx))),
    fun j => hs.jets hf j (ha.regular.smooth_strain hv hHs) hstrain,
    fun j => hs.jets hf j (ha.regular.smooth_transport hHs) htr⟩

omit ha hs in
/-- X155 (1)–(3) with one profile, one open collar and both sides. -/
theorem meridian_estimates (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ (α : ℝ → ℝ) (U : Set E3), α c = A t₀ ∧ (Meridian.reference o e Ψ α).Adapted U V Ψ s A ∧
      ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) →
        let D := joinSlab (leaf V s t₀) o e Ψ c r τ
        Slabs (leaf V s t₀) (cthickening r (leaf V s t₀)) U D ∧
          Estimates (Meridian.reference o e Ψ α) D (amplitude D (K - rotationField o e))
            (K - rotationField o e) B Ψ (currentDefect B Φ) := by
  obtain ⟨α', U', hα, had, r₀, hr₀, hsl⟩ := h.meridian_slabs hc
  refine ⟨α', U', hα, had, r₀, hr₀, fun r hr τ hτ => ?_⟩
  have hS := hsl r hr τ hτ
  exact ⟨hS, h.estimates_of_slabs had hS fun _ _ hx =>
    rotatePoint_mem_joinSlab h.unit h.leaf_rotates hx⟩

end QS.JoinSetting

namespace QS.JoinSetting

open Set Filter Metric Topology Meridian

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ c r τ : ℝ}
  {U : Set E3} {α : ℝ → ℝ}

theorem meridian_jets (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c)
    (ha : (Meridian.reference o e Ψ α).Adapted U V Ψ s A)
    (hs : Slabs (leaf V s t₀) (cthickening r (leaf V s t₀)) U
      (joinSlab (leaf V s t₀) o e Ψ c r τ))
    {x : E3} (hx : x ∈ leaf V s t₀) (j : ℕ) :
    iteratedFDeriv ℝ j Ψ x = iteratedFDeriv ℝ j (orbitMean o e Ψ) x ∧
    iteratedFDeriv ℝ j B x = iteratedFDeriv ℝ j (Meridian.reference o e Ψ α).star x ∧
    iteratedFDeriv ℝ j (currentDefect B Φ) x = 0 := by
  have he := h.estimates_of_slabs ha hs fun _ _ hy => rotatePoint_mem_joinSlab h.unit h.leaf_rotates hy
  have hC := self_subset_cthickening (δ := r) (leaf V s t₀) hx
  refine he.joining_jets ha.regular (h.band.equilibrium.field_smooth.mono ha.subset)
    (h.action.primitive.smooth.mono ha.subset) (hs.inside hC) ?_ j
  filter_upwards [self_mem_nhdsWithin] with ε (hε : 0 < ε)
  refine ⟨hC, ?_⟩
  rw [orbitMean_eq_of_const h.leaf_rotates hc hx, sub_self, mul_zero]
  exact ⟨le_rfl, hε.le⟩

end QS.JoinSetting

namespace QS.JoinSetting

open Set Metric Meridian

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ c : ℝ}

/-- Shared reference and estimates in the setting and with the sign quantifiers
of both mode lemmas. The same profile works for every allowed radius. -/
theorem meridian_inputs (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ (α : ℝ → ℝ) (U : Set E3), α c = A t₀ ∧ (Meridian.reference o e Ψ α).Adapted U V Ψ s A ∧
      ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) →
        Inputs (Meridian.reference o e Ψ α) (leaf V s t₀) (cthickening r (leaf V s t₀)) U
          (joinSlab (leaf V s t₀) o e Ψ c r τ)
          (K - rotationField o e) B Ψ (currentDefect B Φ) := by
  obtain ⟨α, U, hα, ha, r₀, hr₀, hs⟩ := h.meridian_estimates hc
  refine ⟨α, U, hα, ha, r₀, hr₀, fun r hr τ hτ => ?_⟩
  obtain ⟨hD, he⟩ := hs r hr τ hτ
  have hv := h.contDiffOn_departure.mono ha.subset
  have hH := h.smooth_defect.mono ha.subset
  exact ⟨ha.regular, hD, hv, hH, he, he.forcing ha.regular hD hv hH,
    he.variables ha.regular hD hv hH, fun _ hx => h.meridian_jets hc ha hD hx⟩

end QS.JoinSetting
