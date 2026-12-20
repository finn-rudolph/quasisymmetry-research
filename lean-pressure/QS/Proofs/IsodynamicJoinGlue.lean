module

public import QS.Defs.IsodynamicTests
public import QS.Defs.IsodynamicSlabs
public import QS.Defs.IsodynamicModes
public import QS.Proofs.ZeroJoinHighUniform
public import QS.Proofs.ZeroJoinHighLink
public import QS.Proofs.ZeroJoinMeridianInputs
public import QS.Proofs.ZeroJoinSlab
import QS.Proofs.NonzeroJoinCauchy
import QS.Proofs.ZeroJoinTorus
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.LeftRightNhds

/-! Lane M317. Glue between X318's isodynamic objects (`QS.Defs.Isodynamic*`) and companion
34's meridian objects, for B4.4b and B4.4c. The first block is X318's `fit.lean`
(swarm/X318/fit.lean), made public. Then: the speed at the join (M287 §1.3 A2, from the
adapted reference), the centre value, and the conversion of the high-mode tests and of
Proposition B into the Cartesian mode bounds of 34's summation `eq_zero_on_slab_of_modes`. -/

public section

namespace QS.IsoJoin

open Set Metric Filter Topology
open Meridian.High

/-- 34's reference of an isodynamic join, with profile α. -/
noncomputable abbrev ref (d : IsoJoin) (α : ℝ → ℝ) :=
  Meridian.reference d.o d.e d.Ψ α

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c r σ : ℝ}

theorem slow_eq (T : (E3 → ℝ) → E3 → ℝ) (J H : E3 → ℝ) (q : Block (E3 → ℝ)) :
    IsoJoin.observation T J H q.d q.a q.b q.i q.t q.m = Row.obstruction T q J H := rfl

theorem tests_eq (d : IsoJoin) (α : ℝ → ℝ) :
    let g := terms (ref d α)
    let T := Meridian.along (ref d α).T
    let q := g.block T
    d.tests α = ⟨g.J, g.Δ, g.quad T,
      IsoJoin.observation T g.J g.H q.d q.a q.b q.i q.t q.m⟩ := rfl

theorem obs_eq (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).obs = (terms (ref d α)).obs (Meridian.along (ref d α).T) := by
  rw [tests_eq]
  exact slow_eq _ _ _ _

theorem quad_eq (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).quad = (terms (ref d α)).quad (Meridian.along (ref d α).T) := rfl

/-- The four tests of X318 are exactly 34's `Tests` of the reference. -/
theorem tests_iff (x : E3) : d.Tests α x ↔ Meridian.High.Tests (ref d α) x := by
  unfold IsoJoin.Tests
  dsimp only
  rw [obs_eq, quad_eq]
  constructor
  · rintro ⟨j, delta, quad, obs⟩
    exact ⟨j, delta, quad, obs⟩
  · intro h
    exact ⟨h.J, h.Δ, h.quad, h.obs⟩

theorem adapted_ref (core : d.Core) (ha : d.Adapted α U) :
    (ref d α).Adapted U d.V d.Ψ d.s d.A :=
  ⟨⟨ha.isOpen, core.unit, ha.stable, orbitMean_rotatePoint core.unit d.o d.Ψ,
     ha.smooth, ha.profile, ha.axis, ha.submersion⟩,
    ha.subset, ha.actual, ha.actualSmooth, ha.nonzero⟩

private theorem ctrl {D : ℝ → Set E3} {F : ℝ → ℝ} {k : ℝ} {g : E3 → ℝ}
    (h : IsoJoin.Controlled U D F k g) : Meridian.Controlled U D F k g :=
  ⟨h.1, h.2⟩

/-- X318's inputs are 34's `Meridian.Inputs` of the reference. -/
theorem inputs_ref (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ) :
    Meridian.Inputs (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ) := by
  have s := h.slabs
  obtain ⟨t, u, v, x, y, l, a, b, j, k, f, g, i, w⟩ := h.scalars
  exact ⟨(adapted_ref core ha).regular,
    ⟨ha.isOpen, s.compact, s.inside, s.subset, s.reach, s.cone⟩, h.smooth_v, h.smooth_h,
    ⟨⟨h.nonneg, h.rapid⟩, h.departure, h.primitive, h.field, h.defect,
      h.solenoidal, h.strain, h.transport⟩,
    ⟨ctrl t, ctrl u, ctrl v, ctrl x, ctrl y, ctrl l⟩,
    ⟨ctrl a, ctrl b, ctrl j, ctrl k, ctrl f, ctrl g, ctrl i, ctrl w⟩,
    fun z hz n => ⟨(h.jets z hz n).1, (h.jets z hz n).2, h.flat_h z hz n⟩⟩

/-- The joining leaf is invariant under the rotation. -/
theorem rotates (core : d.Core) : ∀ x ∈ d.S, ∀ φ, rotatePoint d.o d.e φ x ∈ d.S :=
  rotatePoint_mem_leaf core.action.action core.unit core.action.label_invariant
    (eqOn_of_matchesRotationToAllOrders core.flat)

/-- 34's `Uniform` from the core, an adapted reference, the inputs and the tests. -/
theorem uniform (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    (vis : ∀ x ∈ d.S, d.Tests α x) :
    Meridian.High.Uniform (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ) := by
  have div := NonzeroJoin.divergence_sub_rotation core.band.label.isOpen
    core.action.action core.action.solenoidal d.o d.e
  exact ⟨inputs_ref core ha h, fun _ _ hx => rotatePoint_mem_joinSlab core.unit (rotates core) hx,
    fun z hz => div z (ha.subset hz), core.band.label.compact _ core.mem, ha.inside,
    fun x hx => (tests_iff x).mp (vis x hx)⟩

/-! ## Centre, speed -/

/-- The action primitive is constant on the joining leaf. -/
theorem center (core : d.Core) : ∃ c, d.Center c := by
  obtain ⟨ψr, -, -, hψr⟩ := core.action.radial
  exact ⟨ψr d.t₀, fun x hx => by rw [hψr x hx.1, hx.2]⟩

/-- The joining leaf is nonempty (it has a joint chart). -/
theorem S_nonempty (ok : d.Valid) : d.S.Nonempty := by
  obtain ⟨Y, hY⟩ := ok.leaves.chart
  have h : Y 0 ∈ Set.range Y := Set.mem_range_self 0
  rw [hY.range_eq] at h
  exact ⟨Y 0, h⟩

/-- **M287 §1.3 A2 (regular join).** An adapted reference has nonzero actual flux gradient
on the joining leaf, so the phase speed `a` does not vanish there (`action.speed`). This
route is X318's note 2; it replaces M287's Lagrange-multiplier argument. -/
theorem speed_ne_zero (ok : d.Valid) (ha : d.Adapted α U) : d.a d.t₀ ≠ 0 := by
  intro h0
  obtain ⟨x, hx⟩ := S_nonempty ok
  have h := ok.action.speed x hx.1
  rw [hx.2, h0, zero_smul] at h
  exact ha.nonzero x (ha.inside hx) h

/-! ## Cartesian mode bounds -/

/-- **High modes.** The four tests on the joining leaf and the inputs on one side give
34's high-mode estimate (`Uniform.cartesian`). -/
theorem high_modes (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    (vis : ∀ x ∈ d.S, d.Tests α x) :
    ∃ k : ℕ, ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i, |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (k : ℤ) ≤ |n| →
        ‖azimuthalMode d.o d.e (d.K - rotationField d.o d.e) x i n‖ ≤ η * M / (n : ℝ) ^ 2 :=
  (uniform core ha h vis).cartesian

/-- An elementary power estimate: `C F^(5/4) ≤ w F` once `0 ≤ F ≤ (w/C)^4`. -/
theorem rpow_five_quarters_le {C w F : ℝ} (hC : 0 < C) (hw : 0 ≤ w) (hF : 0 ≤ F)
    (hs : F ≤ (w / C) ^ 4) : C * F ^ ((3 : ℝ) / 2 - 1 / 4) ≤ w * F := by
  rcases hF.eq_or_lt with rfl | hF
  · rw [Real.zero_rpow (by norm_num)]; simp
  have he : (3 : ℝ) / 2 - 1 / 4 = 1 + ((4 : ℕ) : ℝ)⁻¹ := by norm_num
  rw [he, Real.rpow_add hF, Real.rpow_one]
  have hq : F ^ ((4 : ℕ) : ℝ)⁻¹ ≤ w / C := by
    have h1 := Real.rpow_le_rpow hF.le hs (by positivity : (0 : ℝ) ≤ ((4 : ℕ) : ℝ)⁻¹)
    rwa [Real.pow_rpow_inv_natCast (div_nonneg hw hC.le) (by norm_num)] at h1
  have h2 : C * F ^ ((4 : ℕ) : ℝ)⁻¹ ≤ w := by
    rw [le_div_iff₀ hC] at hq
    linarith
  nlinarith

/-- **Fixed modes.** Proposition B on one side (at the loss 1/4) and the inputs give
each fixed nonzero mode as `o(F)` in Cartesian components, as 34's `zeroJoin_fixed_mode`.
Uses 34's `Inputs.transfer` on the three scalar modes `y`, `normal`, `u` of `modeSize`. -/
theorem fixed_modes (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ) {n : ℤ}
    (hB : ∀ τ > (0 : ℝ), ∃ C > (0 : ℝ), ∃ ε₀ > 0, ∀ ε ∈ Set.Ioc 0 ε₀,
      ∀ x ∈ d.slab c r σ ε,
        let F := d.amplitude c r σ ε
        d.modeSize α x n ≤ if F = 0 then 0 else C * F ^ ((3 : ℝ) / 2 - τ)) :
    ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i, |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        ‖azimuthalMode d.o d.e (d.K - rotationField d.o d.e) x i n‖ ≤ η * M := by
  intro η hη
  obtain ⟨L, hL, hT⟩ := (inputs_ref core ha h).transfer
  obtain ⟨C, hC, ε₁, hε₁, hb⟩ := hB (1 / 4) (by norm_num)
  set w := η / L with hw
  have hw0 : 0 < w := div_pos hη hL
  have hδ : 0 < (w / C) ^ 4 := by positivity
  -- the amplitude is eventually below `(w/C)^4`
  have hsmall : ∀ᶠ ε in 𝓝[>] (0 : ℝ), d.amplitude c r σ ε ≤ (w / C) ^ 4 := by
    have h1 := h.rapid 1
    have h2 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), ε < (w / C) ^ 4 :=
      nhdsWithin_le_nhds (gt_mem_nhds hδ)
    filter_upwards [h1, h2] with ε e1 e2
    rw [pow_one] at e1
    exact e1.trans e2.le
  obtain ⟨ε₂, hε₂, hε₂'⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp hsmall
  refine ⟨min ε₁ ε₂, lt_min hε₁ hε₂, fun ε hε M hM x hx i => ?_⟩
  have hε1 : ε ∈ Ioc 0 ε₁ := ⟨hε.1, hε.2.trans (min_le_left _ _)⟩
  have hε2 : ε ∈ Ioc 0 ε₂ := ⟨hε.1, hε.2.trans (min_le_right _ _)⟩
  have hF0 : 0 ≤ d.amplitude c r σ ε := h.nonneg ε
  have hFs : d.amplitude c r σ ε ≤ (w / C) ^ 4 := hε₂' hε2
  have hsize : d.modeSize α x n ≤ w * d.amplitude c r σ ε := by
    have hbx := hb ε hε1 x hx
    dsimp only at hbx
    split_ifs at hbx with hF
    · rw [hF, mul_zero]; exact hbx
    · exact hbx.trans (rpow_five_quarters_le hC hw0.le hF0 hFs)
  set v := d.K - rotationField d.o d.e with hvdef
  set f := ref d α with hf
  have hsum : d.modeSize α x n = ‖f.mode (f.y v) x n‖ + ‖f.mode (f.d v) x n‖ +
      ‖f.mode (f.u v) x n‖ + ‖f.mode (Meridian.along f.P (f.d v)) x n‖ +
      ‖f.mode d.h x n‖ := rfl
  rw [hsum] at hsize
  have n1 := norm_nonneg (f.mode (f.y v) x n)
  have n2 := norm_nonneg (f.mode (f.d v) x n)
  have n3 := norm_nonneg (f.mode (f.u v) x n)
  have n4 := norm_nonneg (f.mode (Meridian.along f.P (f.d v)) x n)
  have n5 := norm_nonneg (f.mode d.h x n)
  have hy : ‖f.mode (f.y v) x n‖ ≤ w * d.amplitude c r σ ε := by linarith
  have hd : ‖f.mode (f.d v) x n‖ ≤ w * d.amplitude c r σ ε := by linarith
  have hu : ‖f.mode (f.u v) x n‖ ≤ w * d.amplitude c r σ ε := by linarith
  have hT' := hT ε M hM x hx n w hw0.le hy hd hu i
  rwa [hw, mul_div_cancel₀ _ hL.ne'] at hT'

end QS.IsoJoin
