module

public import QS.Statements.IsodynamicJoinInputs
import QS.Proofs.JoinInputsMeridian
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.IsodynamicJoinGeometryLeaf
import QS.Proofs.IsodynamicJoinGeometryLocal
import QS.Lib.Vector3
import Mathlib.Topology.Order.Compact
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.LinearCombination

/-! Lane M316. A4, `statements/IsodynamicJoinInputs.md`, M287 §1.3 A4, M181 §1 and 34's
`meridian_inputs` [f78b2eda].

Route (X318 result, "Passing from c to A" and "A4 without angular variation on S"):
* `JoinSetting` (`JoinInputsSetting`) is 34's `ZeroJoinSetting` without angular leaves and
  without zero pairing, with the speed `a t₀ ≠ 0` as a field. `JoinInputsSetting` and
  `JoinInputsMeridian` restate 34's construction of `Meridian.Inputs` for it, with `α c = A t₀`.
* The speed (M287 A2, `speed_ne_zero`): at zero pairing `no_common_zero`. At nonzero pairing,
  zero speed gives `|B|² K = A B` on `S` by the decomposition, and `K = R` there, so
  `ρ |B| = |A|`; constant strength on `S` makes `ρ` constant on the compact leaf, which the
  height maximum and Lagrange exclude (M305's `x_not_const`, restated below since J1's proof file
  exports only its main theorem).
* X318's fit lemmas `of_adapted` and `of_inputs` translate 34's `Adapted` and `Inputs` into
  A4's. The containment `S ⊆ U` comes from the slabs at the largest radius. -/

namespace QS.JoinInputs

open Set Metric IsodynamicJoin
open scoped ContDiff

section Leaf

variable {V : Set E3} {B : E3 → E3} {s : E3 → ℝ} {o e : E3} {t₀ : ℝ}

/-- M305's `top_point` (J1): at the highest point of the leaf along `e`, `r⊥ ⊥ ∇s`. -/
private theorem top_point (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀) (hcpt : IsCompact (leaf V s t₀))
    (he : ‖e‖ = 1) :
    ∃ y ∈ leaf V s t₀, inner ℝ (rperp o e y) (gradient s y) = 0 := by
  let z := fun y : E3 => inner ℝ e (y - o)
  have hz : ∀ y, HasFDerivAt z (innerSL ℝ e) y := by
    intro y
    have := (innerSL ℝ e).hasFDerivAt.comp y ((hasFDerivAt_id y).sub_const o)
    rw [ContinuousLinearMap.comp_id] at this
    exact this
  have hzc : Continuous z := by fun_prop
  obtain ⟨y, hy, hmax⟩ := hcpt.exists_isMaxOn ⟨X₀ 0, chart_mem hX 0⟩ hzc.continuousOn
  refine ⟨y, hy, ?_⟩
  have hperp : ∀ ξ, inner ℝ (gradient s y) ξ = 0 → inner ℝ e ξ = 0 := by
    intro ξ hξ
    have := lagrange hV hs hreg hX hy (hz y).differentiableAt (Or.inl fun y' hy' => hmax hy') hξ
    rwa [(hz y).fderiv, innerSL_apply_apply] at this
  have he' := eq_smul_of_perp (hreg y hy.1) hperp
  have hrp := inner_rperp_axis (o := o) he y
  have h3 := congrArg (fun v => inner ℝ (rperp o e y) v) he'
  rw [hrp, inner_smul_right] at h3
  have hc : inner ℝ e (gradient s y) / ‖gradient s y‖ ^ 2 ≠ 0 := by
    intro h0
    rw [h0, zero_smul] at he'
    have : ‖e‖ = 0 := by rw [he']; simp
    rw [he] at this; exact one_ne_zero this
  exact (mul_eq_zero.1 h3.symm).resolve_left hc

/-- M305's `x_not_const` (J1): off the axis, `ρ²` is not constant on a compact leaf. -/
private theorem x_not_const (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀) (hcpt : IsCompact (leaf V s t₀))
    (he : ‖e‖ = 1) (hR : ∀ y ∈ leaf V s t₀, rotationField o e y ≠ 0) (c : ℝ) :
    ¬ ∀ y ∈ leaf V s t₀, ‖rotationField o e y‖ ^ 2 = c := by
  intro hc
  obtain ⟨y, hy, htop⟩ := top_point (o := o) hV hs hreg hX hcpt he
  have hperp : ∀ ξ, inner ℝ (gradient s y) ξ = 0 → inner ℝ (rperp o e y) ξ = 0 := by
    intro ξ hξ
    have := lagrange_const hV hs hreg hX hy (differentiableAt_x o e y)
      (fun y' hy' => by
        show ‖rotationField o e y'‖ ^ 2 = ‖rotationField o e y‖ ^ 2
        rw [hc y' hy', hc y hy]) hξ
    rw [fderiv_x_apply he] at this
    linarith
  have h1 := eq_smul_of_perp (hreg y hy.1) hperp
  have h3 : inner ℝ (rperp o e y) (rperp o e y) = 0 := by
    have := congrArg (fun v => inner ℝ v (rperp o e y)) h1
    rw [this, inner_smul_left, real_inner_comm (rperp o e y) (gradient s y), htop]; simp
  rw [inner_rperp_self he] at h3
  exact hR y hy (norm_eq_zero.1 (pow_eq_zero_iff (n := 2) (by norm_num) |>.1 h3))

end Leaf

/-- **M287 A2.** The speed does not vanish at an isodynamic join, at either pairing. -/
public theorem speed_ne_zero {d : IsoJoin} (hd : d.Valid) : d.a d.t₀ ≠ 0 := by
  intro h0
  have hA : d.A d.t₀ ≠ 0 :=
    (hd.action.no_common_zero d.t₀ hd.mem).resolve_right fun h => h h0
  obtain ⟨Y, hY⟩ := hd.leaves.chart
  have hK := eqOn_of_matchesRotationToAllOrders hd.flat
  -- `|B|² R = A B` on the joining leaf
  have key : ∀ y ∈ leaf d.V d.s d.t₀,
      strengthSq d.B y • rotationField d.o d.e y = d.A d.t₀ • d.B y := by
    intro y hy
    have h1 := hd.action.decomposition y hy.1
    rw [hy.2, h0, zero_smul, add_zero, hK hy] at h1
    exact h1
  have hB : ∀ y ∈ leaf d.V d.s d.t₀, 0 < ‖d.B y‖ := fun y hy =>
    norm_pos_iff.2 (hd.band.equilibrium.nonzero y hy.1)
  have hR : ∀ y ∈ leaf d.V d.s d.t₀, rotationField d.o d.e y ≠ 0 := fun y hy => by
    rw [← hK hy]; exact hd.action.action.nonzero y hy.1
  -- `ρ |B| = |A|` on the joining leaf
  have hnorm : ∀ y ∈ leaf d.V d.s d.t₀,
      ‖rotationField d.o d.e y‖ * ‖d.B y‖ = |d.A d.t₀| := by
    intro y hy
    have h1 := congrArg norm (key y hy)
    have hF : strengthSq d.B y = ‖d.B y‖ ^ 2 := rfl
    rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, hF,
      abs_of_nonneg (sq_nonneg _)] at h1
    apply mul_left_cancel₀ (hB y hy).ne'
    linear_combination h1
  have hy₀ : Y 0 ∈ leaf d.V d.s d.t₀ := chart_mem hY 0
  apply x_not_const hd.band.label.isOpen hd.band.label.smooth hd.band.label.regular hY
    (hd.band.label.compact _ hd.mem) hd.unit hR (‖rotationField d.o d.e (Y 0)‖ ^ 2)
  intro y hy
  have hst : ‖d.B y‖ = ‖d.B (Y 0)‖ := hd.leaves.constant y hy (Y 0) hy₀
  have h1 := hnorm y hy
  have h2 := hnorm (Y 0) hy₀
  rw [hst] at h1
  have : ‖rotationField d.o d.e y‖ = ‖rotationField d.o d.e (Y 0)‖ :=
    mul_right_cancel₀ (hB _ hy₀).ne' (h1.trans h2.symm)
  rw [this]

/-- X318 fit, `of_adapted`: 34's adapted reference with `S ⊆ U` is an adapted reference of A4. -/
private theorem of_adapted {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} (inside : d.S ⊆ U)
    (ha : (Meridian.reference d.o d.e d.Ψ α).Adapted U d.V d.Ψ d.s d.A) :
    d.Adapted α U :=
  ⟨inside, ha.subset, ha.regular.isOpen, ha.regular.stable, ha.regular.axis,
    ha.regular.smooth, ha.regular.submersion, ha.nonzero, ha.regular.profile,
    ha.actualSmooth, ha.actual⟩

private theorem of_ctrl {U : Set E3} {D : ℝ → Set E3} {F : ℝ → ℝ} {k : ℝ} {g : E3 → ℝ}
    (h : Meridian.Controlled U D F k g) : IsoJoin.Controlled U D F k g :=
  ⟨h.smooth, h.bound⟩

/-- X318 fit, `of_inputs`: 34's inputs for the same slab, departure, field, primitive and
defect give every field of A4's `Inputs`. -/
private theorem of_inputs {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c r σ : ℝ}
    (h : Meridian.Inputs (Meridian.reference d.o d.e d.Ψ α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ)) :
    d.Inputs α U c r σ := by
  have s := h.slabs
  have e := h.estimates
  have p := h.forcing
  have w := h.unknowns
  exact ⟨⟨s.compact, s.inside, s.subset, s.reach, s.cone⟩, h.smooth_v, h.smooth_H,
    e.rapid.nonneg, e.rapid.small, e.departure, e.primitive, e.field, e.defect,
    e.solenoidal, e.strain, e.transport,
    ⟨of_ctrl p.Ta, of_ctrl p.Tu, of_ctrl p.Xd, of_ctrl p.Xa, of_ctrl p.Py, of_ctrl p.PH,
      of_ctrl w.a, of_ctrl w.d, of_ctrl w.u, of_ctrl w.y, of_ctrl w.defect,
      of_ctrl w.e, of_ctrl w.s₀, of_ctrl w.weighted⟩,
    fun z hz n => ⟨(h.jets z hz n).1, (h.jets z hz n).2.1⟩,
    fun z hz n => (h.jets z hz n).2.2⟩

end QS.JoinInputs

open QS QS.JoinInputs in
public theorem QS.IsodynamicJoinInputs.proof : QS.IsodynamicJoinInputs := by
  intro d hd c hc
  have hset : JoinSetting d.V d.B d.p d.s d.I d.Φ d.K d.Ψ d.A d.a d.o d.e d.t₀ :=
    ⟨hd.band, hd.action, hd.unit, hd.mem, speed_ne_zero hd, hd.flat⟩
  obtain ⟨α, U, hα, ha, r₀, hr₀, hin⟩ := hset.meridian_inputs hc
  have hS : d.S ⊆ U := fun x hx =>
    (hin r₀ ⟨hr₀, le_rfl⟩ 1 (Or.inl rfl)).slabs.inside (Metric.self_subset_cthickening _ hx)
  exact ⟨α, U, hα, of_adapted hS ha, r₀, hr₀, fun r hr σ hσ => of_inputs (hin r hr σ hσ)⟩
