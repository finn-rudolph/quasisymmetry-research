module

public import QS.Defs.AxialData
import QS.Proofs.AxialStrengthLeaves
import QS.Proofs.AxialStrengthAxis
import QS.Lib.Vector3
import QS.Lib.FrenetCross
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Mul

/-! The core argument of companion 04 (lane M203).

Notation: `F = |B|²`, `G = B·∇F = dF(B)`, `Z_F = B × ∇F`.

* `pairing_mul_add_speed_mul`: the undivided identity `A G + a Z_F s = 0` on the punctured solid
  (X162 §2), with no division.
* `hasAxialStrength_of_field_strength_eq_zero`: once `G = 0` on `Γ`, all axial strength data hold
  (positive constant strength, constant critical pressure, `∇F = 2F₀ DT·T`, a curved point). This
  is sorry-free and reusable.
* `field_strength_eq_zero_of_speed_zeros`: if the speed `a` vanishes on arbitrarily small leaves,
  `G = 0` there (`A ≠ 0`), hence on `Γ` by continuity.
* `field_strength_eq_zero_on_axis`: `G = 0` on `Γ`, from the previous case or from X72 v5
  (`field_strength_eq_zero_of_two_term`, open) with `C = -A/a`.
* `pairing_eventually_ne_zero`: the pairing is nonzero on all sufficiently small leaves, from
  the open tangency lemma `cross_field_eq_zero_of_tangent_leaves` applied to `Z_F`.

Open (named, whole proof `sorry`):
* `field_strength_eq_zero_of_two_term` (X72 v5, ACCEPTED in X72/REVIEW verdict 5);
* `cross_field_eq_zero_of_tangent_leaves` (a smooth field tangent to arbitrarily small leaves is
  tangent to the core: its flow preserves each such leaf, and the leaves shrink to `Γ`). -/

public section

namespace QS

namespace Axial

open Set Filter Topology

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}

/-- The undivided identity `A G + a Z_F s = 0`: apply `dF` to the decomposition
`F K = A B + a ∇s × B` and use `K F = 0`. No differentiability is needed: every term is
a value of the same continuous linear maps `fderiv`. -/
theorem pairing_mul_add_speed_mul {V : Set E3} {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ}
    {A a : ℝ → ℝ} (hK : IsRegularAngularAction V B s I Φ K Ψ A a) {x : E3} (hx : x ∈ V) :
    A (s x) * fderiv ℝ (strengthSq B) x (B x) +
      a (s x) * fderiv ℝ s x (cross (B x) (gradient (strengthSq B) x)) = 0 := by
  have hdec := congrArg (fderiv ℝ (strengthSq B) x) (hK.decomposition x hx)
  rw [map_smul, hK.strength_deriv x hx, smul_zero, map_add, map_smul, map_smul] at hdec
  have e : fderiv ℝ (strengthSq B) x (cross (gradient s x) (B x)) =
      fderiv ℝ s x (cross (B x) (gradient (strengthSq B) x)) := by
    rw [fderiv_eq_inner_gradient, real_inner_comm, inner_cross_eq, ← fderiv_eq_inner_gradient]
  rw [e, smul_eq_mul, smul_eq_mul] at hdec
  exact hdec.symm

/-! ### Regularity on the solid -/

theorem differentiableAt_field (h : IsAngularFilling U Γ B p s I) {x : E3} (hx : x ∈ U) :
    DifferentiableAt ℝ B x :=
  (h.equilibrium.field_smooth.contDiffAt (h.equilibrium.isOpen.mem_nhds hx)).differentiableAt
    (by simp)

theorem differentiableAt_pressure (h : IsAngularFilling U Γ B p s I) {x : E3} (hx : x ∈ U) :
    DifferentiableAt ℝ p x :=
  (h.equilibrium.pressure_smooth.contDiffAt (h.equilibrium.isOpen.mem_nhds hx)).differentiableAt
    (by simp)

theorem contDiffOn_strengthSq (h : IsAngularFilling U Γ B p s I) :
    ContDiffOn ℝ ∞ (strengthSq B) U :=
  h.equilibrium.field_smooth.norm_sq ℝ

theorem differentiableAt_strengthSq (h : IsAngularFilling U Γ B p s I) {x : E3} (hx : x ∈ U) :
    DifferentiableAt ℝ (strengthSq B) x :=
  ((contDiffOn_strengthSq h).contDiffAt (h.equilibrium.isOpen.mem_nhds hx)).differentiableAt
    (by simp)

/-- `G = dF(B)` is continuous on the solid. -/
theorem continuousOn_field_strength (h : IsAngularFilling U Γ B p s I) :
    ContinuousOn (fun y => fderiv ℝ (strengthSq B) y (B y)) U :=
  ((contDiffOn_strengthSq h).continuousOn_fderiv_of_isOpen h.equilibrium.isOpen (by simp)).clm_apply
    h.equilibrium.field_smooth.continuousOn

/-- `Z_F = B × ∇F` is smooth on the solid. -/
theorem contDiffOn_strength_drift (h : IsAngularFilling U Γ B p s I) :
    ContDiffOn ℝ ∞ (fun y => cross (B y) (gradient (strengthSq B) y)) U :=
  contDiffOn_cross h.equilibrium.field_smooth
    (contDiffOn_gradient (contDiffOn_strengthSq h) h.equilibrium.isOpen)

/-! ### The axial data from `G = 0` on the core -/

/-- Once the strength is constant along the axis (`G = 0` there), all axial strength data hold. -/
theorem hasAxialStrength_of_field_strength_eq_zero (h : IsAngularFilling U Γ B p s I)
    (hG : ∀ x ∈ Γ, fderiv ℝ (strengthSq B) x (B x) = 0) :
    ∃ F₀ : ℝ, HasAxialStrength Γ B p F₀ := by
  have hΓU : Γ ⊆ U := h.axis.1
  obtain ⟨-, γ, L, -, hrange, -⟩ := h.axis
  have hx₀ : γ 0 ∈ Γ := hrange ▸ mem_range_self 0
  have hBd : ∀ x ∈ Γ, DifferentiableAt ℝ B x := fun x hx => differentiableAt_field h (hΓU hx)
  have hne : ∀ x ∈ Γ, B x ≠ 0 := fun x hx => h.equilibrium.nonzero x (hΓU hx)
  have hF := eq_on_axis_of_fderiv_field_eq_zero h.axis
    (fun x hx => differentiableAt_strengthSq h (hΓU hx)) hG
  have hp := eq_on_axis_of_fderiv_field_eq_zero h.axis
    (fun x hx => differentiableAt_pressure h (hΓU hx))
    (fun x hx => fderiv_pressure_field_eq_zero (h.equilibrium.balance x (hΓU hx)))
  obtain ⟨t₁, ht₁⟩ := h.label.interval_nonempty
  have hcrit : ∀ x ∈ Γ, fderiv ℝ p x = 0 := fun x hx =>
    fderiv_eq_zero_of_leafwise h ht₁ (c := p (γ 0)) (fun y hy => hp y hy _ hx₀)
      (fun t ht _ y hy z hz => h.label.pressure t ht y hy z hz) hx
      (differentiableAt_pressure h (hΓU hx))
  set F₀ := strengthSq B (γ 0)
  have hF₀ : 0 < F₀ := by
    simp only [F₀, strengthSq]
    exact pow_pos (norm_pos_iff.2 (hne _ hx₀)) 2
  refine ⟨F₀, ⟨hF₀, fun x hx => hF x hx _ hx₀, ⟨p (γ 0), fun x hx => hp x hx _ hx₀⟩, hcrit,
    fun x hx => ?_, exists_curved_on_axis h.axis hBd hne⟩⟩
  rw [gradient_strengthSq_eq (hBd x hx) (h.equilibrium.balance x (hΓU hx)) (hcrit x hx),
    fieldCurvature_eq (hBd x hx) (hne x hx) (hG x hx), hF x hx _ hx₀, smul_smul,
    mul_assoc, mul_inv_cancel₀ hF₀.ne', mul_one]

/-! ### Strength along the core -/

/-- If the speed vanishes on arbitrarily small leaves, `G = 0` on the core. -/
theorem field_strength_eq_zero_of_speed_zeros (h : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (hK : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a)
    (hz : ∀ t₀ ∈ I, ∃ t ∈ I, t < t₀ ∧ a t = 0) :
    ∀ x ∈ Γ, fderiv ℝ (strengthSq B) x (B x) = 0 := by
  intro x hx
  by_contra hGx
  have hcont : ContinuousAt (fun y => fderiv ℝ (strengthSq B) y (B y)) x :=
    (continuousOn_field_strength h).continuousAt (h.equilibrium.isOpen.mem_nhds (h.axis.1 hx))
  obtain ⟨ε, hε, hεG⟩ := Metric.eventually_nhds_iff.1 (hcont.eventually_ne hGx)
  obtain ⟨t, ht, hnear⟩ := exists_leaf_near h hx hε
  obtain ⟨t', ht', htt', ha⟩ := hz t ht
  obtain ⟨z, hz, hzx⟩ := hnear t' ht' htt'.le
  have hid := pairing_mul_add_speed_mul hK hz.1
  rw [hz.2, ha, zero_mul, add_zero] at hid
  have hA : A t' ≠ 0 := (hK.no_common_zero t' ht').resolve_right (not_not.2 ha)
  exact hεG hzx ((mul_eq_zero.1 hid).resolve_left hA)

/-- **X72 v5** (X72/REVIEW, verdict 5, ACCEPTED; S6 Appendix C; Q5 REVIEW 2a, first bullet).
On a filling, a two-term condition `Z_F s = C(s) G` on all leaves below `t₁`, with any function
`C`, forces `G = 0` on the core.

OPEN. The source proof: if `G ≢ 0` on `Γ`, the time average of `G²` over one core period is
uniformly positive near `Γ`; with the `B`-invariant leaf measure `ν_s` this gives
`∫_{S_s} G² ν_s ≥ c₀ v'(s)` for the enclosed volume `v`. Multiplying the condition by `G`, the
divergence theorem for `G Z_F` on `inside s` and the coarea formula give
`|C(s)| c₀ v'(s) ≤ C' v(s)`, hence `|Z_F v| ≤ C'' v`. The zero extension of `v` makes `Γ`
invariant under the flow of `Z_F`, so `Z_F = 0` on `Γ`; force balance and `dp = 0` then make the
whole closed axis straight, impossible (`exists_curved_on_axis`). Needs: coarea and divergence
theorem on the enclosed solids, the `B`-invariant leaf measure, flows of `Z_F`. Used only in
`field_strength_eq_zero_on_axis`, when the speed has no zeros below `t₁`. -/
theorem field_strength_eq_zero_of_two_term (h : IsAngularFilling U Γ B p s I) {t₁ : ℝ}
    (ht₁ : t₁ ∈ I) (C : ℝ → ℝ)
    (htwo : ∀ x ∈ U \ Γ, s x ≤ t₁ →
      fderiv ℝ s x (cross (B x) (gradient (strengthSq B) x)) =
        C (s x) * fderiv ℝ (strengthSq B) x (B x)) :
    ∀ x ∈ Γ, fderiv ℝ (strengthSq B) x (B x) = 0 := sorry

/-- `G = 0` on the core: either the speed vanishes on arbitrarily small leaves, or X72 v5 applies
with `C = -A/a` on the leaves below a threshold. -/
theorem field_strength_eq_zero_on_axis (h : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (hK : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a) :
    ∀ x ∈ Γ, fderiv ℝ (strengthSq B) x (B x) = 0 := by
  by_cases hz : ∀ t₀ ∈ I, ∃ t ∈ I, t < t₀ ∧ a t = 0
  · exact field_strength_eq_zero_of_speed_zeros h hK hz
  simp only [not_forall, not_exists, not_and] at hz
  obtain ⟨t₀, ht₀, hne⟩ := hz
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 h.label.interval_open t₀ ht₀
  have ht₁ : t₀ - ε / 2 ∈ I := hball (by
    rw [Metric.mem_ball, Real.dist_eq, abs_sub_comm, sub_sub_cancel, abs_of_pos (half_pos hε)]
    exact half_lt_self hε)
  refine field_strength_eq_zero_of_two_term h ht₁ (fun t => -(A t / a t)) fun x hx hsx => ?_
  have hsI : s x ∈ I := h.label.image_eq ▸ mem_image_of_mem s hx
  have ha : a (s x) ≠ 0 := fun ha => hne (s x) hsI (by linarith [half_pos hε]) ha
  have hid := pairing_mul_add_speed_mul hK hx
  field_simp
  linarith

/-! ### The pairing near the core -/

/-- A smooth field on the solid tangent to arbitrarily small leaves is tangent to the core.

OPEN. Proof plan (X162 §2, S6 Appendix C, Q5 REVIEW 2a): the flow of `Z` preserves each compact
regular leaf to which it is tangent; if `Z(x₀)` were transverse to the `C¹` curve `Γ` at
`x₀ ∈ Γ`, the time-`τ` image of `x₀` would lie off `Γ` for small `τ > 0`, while the images of
leaf points tending to `x₀` (`exists_leaf_near`) stay on leaves enclosed in arbitrarily small
neighbourhoods of `Γ` (`eventually_disjoint_inside`), contradicting continuity of the flow.
Needs: a local flow of `Z` continuous in the initial point (the `SmoothFlow` library of M198),
invariance of a compact regular level set under the flow of a tangent field, and the local
structure of the embedded closed curve `Γ` near one of its points. Used only in
`pairing_eventually_ne_zero`, with `Z = Z_F`. -/
theorem cross_field_eq_zero_of_tangent_leaves (h : IsAngularFilling U Γ B p s I) {Z : E3 → E3}
    (hZ : ContDiffOn ℝ ∞ Z U)
    (htan : ∀ t₀ ∈ I, ∃ t ∈ I, t < t₀ ∧ ∀ x ∈ leaf (U \ Γ) s t, fderiv ℝ s x (Z x) = 0) :
    ∀ x ∈ Γ, cross (Z x) (B x) = 0 := sorry

/-- The pairing is nonzero on all sufficiently small leaves: otherwise `Z_F` is tangent to
arbitrarily small leaves, hence to `Γ`; at a curved point `Z_F = 2F₀ B × (DT T)` is nonzero and
orthogonal to `B`. -/
theorem pairing_eventually_ne_zero (h : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (hK : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a) {F₀ : ℝ}
    (hS : HasAxialStrength Γ B p F₀) (hG : ∀ x ∈ Γ, fderiv ℝ (strengthSq B) x (B x) = 0) :
    ∃ t₀ ∈ I, ∀ t ∈ I, t < t₀ → A t ≠ 0 := by
  by_contra hcon
  simp only [not_exists, not_and, not_forall, not_not] at hcon
  have htan : ∀ t₀ ∈ I, ∃ t ∈ I, t < t₀ ∧ ∀ x ∈ leaf (U \ Γ) s t,
      fderiv ℝ s x (cross (B x) (gradient (strengthSq B) x)) = 0 := by
    intro t₀ ht₀
    obtain ⟨t, ht, htt₀, hA⟩ := hcon t₀ ht₀
    refine ⟨t, ht, htt₀, fun x hx => ?_⟩
    have hid := pairing_mul_add_speed_mul hK hx.1
    rw [hx.2, hA, zero_mul, zero_add] at hid
    have ha : a t ≠ 0 := (hK.no_common_zero t ht).resolve_left (not_not.2 hA)
    exact (mul_eq_zero.1 hid).resolve_left ha
  have hcross := cross_field_eq_zero_of_tangent_leaves h (contDiffOn_strength_drift h) htan
  obtain ⟨x, hx, hκ⟩ := hS.curved
  have hne : B x ≠ 0 := h.equilibrium.nonzero x (h.axis.1 hx)
  -- `(B × ∇F) × B = |B|² ∇F - ⟨∇F, B⟩ B = |B|² ∇F`
  have e := cross_cross_eq_left (B x) (gradient (strengthSq B) x) (B x)
  rw [hcross x hx, real_inner_comm, ← fderiv_eq_inner_gradient, hG x hx, zero_smul, sub_zero,
    real_inner_self_eq_norm_sq, hS.gradient_eq x hx, smul_smul] at e
  have hcoef : ‖B x‖ ^ 2 * (2 * F₀) ≠ 0 :=
    mul_ne_zero (pow_ne_zero 2 (norm_ne_zero_iff.2 hne)) (mul_ne_zero two_ne_zero hS.positive.ne')
  have hc : fieldCurvature B x = 0 := (smul_eq_zero.1 e.symm).resolve_left hcoef
  rw [hc, norm_zero] at hκ
  exact lt_irrefl _ hκ

end Axial

end QS
