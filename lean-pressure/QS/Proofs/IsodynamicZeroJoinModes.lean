module

public import QS.Defs.IsodynamicSlabs
public import QS.Defs.IsodynamicTests
public import QS.Proofs.ZeroJoinHighUniform
public import QS.Proofs.ZeroJoinHighLink
public import QS.Proofs.ZeroJoinFixed
public import QS.Proofs.ZeroJoinMeridianInputs
public import QS.Proofs.ZeroJoinSlab
import QS.Proofs.NonzeroJoinCauchy
import QS.Proofs.ZeroJoinTorus
import Mathlib.Topology.Order.LeftRightNhds
import Mathlib.Topology.MetricSpace.Thickening

/-! Lane M318, B4.4b. The three mode estimates of companion 34 on an isodynamic join,
from A4 (`IsoJoin.Inputs`) and 34's generic machinery, without `ZeroJoinSetting`.

* `IsoZeroJoin.inputs` converts A4's inputs into 34's `Meridian.Inputs` (as X318 fit.lean).
* `eventually_subset` and `mem_of_level`: the slabs shrink to the joining leaf, from `reach`.
  These replace `ZeroJoinSetting.joinSlab_subset` and `orbitMean_level`.
* `fixed_mode`: 34's `Meridian.Fixed.Family.cartesian` at zero pairing.
* `high_modes`: 34's `Meridian.High.Uniform.cartesian`, given the four tests on the join.

The zero mode is in `IsodynamicZeroJoinMean`. -/

public section

namespace QS.IsoZeroJoin

open Set Metric Filter Topology
open scoped ContDiff

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c r σ : ℝ}

/-- 34's reference built from the action primitive and the profile. -/
noncomputable abbrev ref (d : IsoJoin) (α : ℝ → ℝ) : Meridian :=
  Meridian.reference d.o d.e d.Ψ α

theorem adapted (core : d.Core) (ha : d.Adapted α U) :
    (ref d α).Adapted U d.V d.Ψ d.s d.A :=
  ⟨⟨ha.isOpen, core.unit, ha.stable, orbitMean_rotatePoint core.unit d.o d.Ψ,
     ha.smooth, ha.profile, ha.axis, ha.submersion⟩,
    ha.subset, ha.actual, ha.actualSmooth, ha.nonzero⟩

private theorem ctrl {D : ℝ → Set E3} {F : ℝ → ℝ} {k : ℝ} {g : E3 → ℝ}
    (h : IsoJoin.Controlled U D F k g) : Meridian.Controlled U D F k g :=
  ⟨h.1, h.2⟩

/-- A4's inputs are 34's inputs for the reference of the same profile. -/
theorem inputs (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ) :
    Meridian.Inputs (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ) := by
  have s := h.slabs
  obtain ⟨t, u, v, x, y, l, a, b, j, k, f, g, i, w⟩ := h.scalars
  exact ⟨(adapted core ha).regular,
    ⟨ha.isOpen, s.compact, s.inside, s.subset, s.reach, s.cone⟩, h.smooth_v, h.smooth_h,
    ⟨⟨h.nonneg, h.rapid⟩, h.departure, h.primitive, h.field, h.defect,
      h.solenoidal, h.strain, h.transport⟩,
    ⟨ctrl t, ctrl u, ctrl v, ctrl x, ctrl y, ctrl l⟩,
    ⟨ctrl a, ctrl b, ctrl j, ctrl k, ctrl f, ctrl g, ctrl i, ctrl w⟩,
    fun z hz n => ⟨(h.jets z hz n).1, (h.jets z hz n).2, h.flat_h z hz n⟩⟩

/-- The rotation preserves the joining leaf. -/
theorem leaf_rotates (core : d.Core) : ∀ x ∈ d.S, ∀ φ, rotatePoint d.o d.e φ x ∈ d.S :=
  rotatePoint_mem_leaf core.action.action core.unit core.action.label_invariant
    (eqOn_of_matchesRotationToAllOrders core.flat)

theorem compact (core : d.Core) : IsCompact d.S := core.band.label.compact _ core.mem

/-- **Slabs shrink to the leaf.** From the reach of the slabs: eventually every slab lies in a
given open neighbourhood of the compact leaf. -/
theorem eventually_subset {S C : Set E3} {D : ℝ → Set E3}
    (reach : ∃ M > 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ x ∈ D ε,
      ∃ z ∈ S, ‖x - z‖ ≤ M * ε ∧ segment ℝ z x ⊆ C)
    (hS : IsCompact S) {W : Set E3} (hW : IsOpen W) (hSW : S ⊆ W) :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ), D ε ⊆ W := by
  obtain ⟨δ, hδ, hδW⟩ := hS.exists_cthickening_subset_open hW hSW
  obtain ⟨M, hM, hreach⟩ := reach
  filter_upwards [hreach, Ioo_mem_nhdsGT (show 0 < δ / M by positivity)] with ε hε hεδ x hx
  obtain ⟨z, hz, hxz, -⟩ := hε x hx
  refine hδW (mem_cthickening_of_dist_le x z δ S hz ?_)
  have h2 : M * ε < δ := by
    have := hεδ.2
    rw [lt_div_iff₀ hM] at this
    linarith
  rw [dist_eq_norm]
  linarith

/-- **Level points of the collar lie on the leaf.** A point of the closed collar on the mean
level `c` lies in every slab, hence on the closed leaf by the reach. -/
theorem mem_of_level {S C : Set E3} {o e : E3} {Ψ : E3 → ℝ}
    (reach : ∃ M > 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ x ∈ joinSlab S o e Ψ c r σ ε,
      ∃ z ∈ S, ‖x - z‖ ≤ M * ε ∧ segment ℝ z x ⊆ C)
    (hS : IsClosed S) {z : E3} (hz : z ∈ cthickening r S) (hl : orbitMean o e Ψ z = c) :
    z ∈ S := by
  obtain ⟨M, hM, hreach⟩ := reach
  rw [← hS.closure_eq, Metric.mem_closure_iff]
  intro δ hδ
  obtain ⟨ε, hε, hεδ⟩ :=
    (hreach.and (Ioo_mem_nhdsGT (show 0 < δ / M by positivity))).exists
  obtain ⟨y, hy, hzy, -⟩ := hε z ⟨hz, by simp [hl], by simpa [hl] using hεδ.1.le⟩
  refine ⟨y, hy, ?_⟩
  have h2 : M * ε < δ := by
    have := hεδ.2
    rw [lt_div_iff₀ hM] at this
    linarith
  rw [dist_eq_norm]
  linarith

/-- **Fixed nonzero modes at zero pairing** (34's `zeroJoin_fixed_mode`), on one side and one
radius, from A4's inputs. No strength variation on the join is read. -/
theorem fixed_mode (core : d.Core) (hα : α c = 0) (ha : d.Adapted α U)
    (h : d.Inputs α U c r σ) (hr : 0 < r) (hσ : σ = 1 ∨ σ = -1) {n : ℤ} (hn : n ≠ 0) :
    ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        ‖azimuthalMode d.o d.e (d.K - rotationField d.o d.e) x i n‖ ≤ η * M := by
  intro η hη
  have H := inputs core ha h
  have hS := compact core
  have hint : d.S ⊆ interior (cthickening r d.S) :=
    (self_subset_thickening hr d.S).trans (thickening_subset_interior_cthickening _ _)
  let b : Meridian.Fixed.Family := {
    f := ref d α
    v := d.K - rotationField d.o d.e
    H := currentDefect d.B d.Φ
    B := d.B
    Ψ := d.Ψ
    S := d.S
    C := cthickening r d.S
    U := U
    D := joinSlab d.S d.o d.e d.Ψ c r σ
    c := c
    τ := σ
    n := n
    hn := hn
    side := hσ
    zero := hα
    data := H
    slab := fun _ => rfl
    inv := fun _ _ hx => rotatePoint_mem_joinSlab core.unit (leaf_rotates core) hx
    shrink := eventually_subset H.slabs.reach hS isOpen_interior hint
    base := fun z hz he => sub_eq_zero.mpr (eqOn_of_matchesRotationToAllOrders core.flat
      (mem_of_level H.slabs.reach hS.isClosed hz he)) }
  exact b.cartesian η hη

/-! The four tests in 34's form, as in X318 fit.lean. -/

private theorem slow (T : (E3 → ℝ) → E3 → ℝ) (J H : E3 → ℝ) (q : Meridian.High.Block (E3 → ℝ)) :
    IsoJoin.observation T J H q.d q.a q.b q.i q.t q.m = Meridian.High.Row.obstruction T q J H :=
  rfl

private theorem coefficients (d : IsoJoin) (α : ℝ → ℝ) :
    let g := Meridian.High.terms (ref d α)
    let T := Meridian.along (ref d α).T
    let q := g.block T
    d.tests α = ⟨g.J, g.Δ, g.quad T,
      IsoJoin.observation T g.J g.H q.d q.a q.b q.i q.t q.m⟩ := rfl

private theorem observation (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).obs = (Meridian.High.terms (ref d α)).obs (Meridian.along (ref d α).T) := by
  rw [coefficients]
  exact slow _ _ _ _

private theorem quadratic (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).quad = (Meridian.High.terms (ref d α)).quad (Meridian.along (ref d α).T) := rfl

/-- The frozen tests are 34's tests of the reference. -/
theorem tests_iff (x : E3) : d.Tests α x ↔ Meridian.High.Tests (ref d α) x := by
  unfold IsoJoin.Tests
  dsimp only
  rw [observation, quadratic]
  constructor
  · rintro ⟨j, delta, quad, obs⟩
    exact ⟨j, delta, quad, obs⟩
  · intro h
    exact ⟨h.J, h.Δ, h.quad, h.obs⟩

/-- 34's `Uniform` from the core, A4's inputs and the tests. -/
theorem uniform (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    (vis : ∀ x ∈ d.S, d.Tests α x) :
    Meridian.High.Uniform (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ) := by
  have div := NonzeroJoin.divergence_sub_rotation core.band.label.isOpen
    core.action.action core.action.solenoidal d.o d.e
  exact ⟨inputs core ha h, fun _ _ hx => rotatePoint_mem_joinSlab core.unit (leaf_rotates core) hx,
    fun z hz => div z (ha.subset hz), compact core, ha.inside,
    fun x hx => (tests_iff x).mp (vis x hx)⟩

/-- **High modes** (34's `zeroJoin_high_modes`), on one side and one radius, from A4's inputs
and the four tests on the join. -/
theorem high_modes (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    (vis : ∀ x ∈ d.S, d.Tests α x) :
    ∃ n₀ : ℕ, ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (n₀ : ℤ) ≤ |n| →
        ‖azimuthalMode d.o d.e (d.K - rotationField d.o d.e) x i n‖ ≤ η * M / (n : ℝ) ^ 2 :=
  (uniform core ha h vis).cartesian

end QS.IsoZeroJoin
