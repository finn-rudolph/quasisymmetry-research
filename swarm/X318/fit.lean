module

import QS.Statements.FiniteOrderFrontier_of
import QS.Statements.IsodynamicJoinTests
import QS.Statements.IsodynamicJoinInputs
import QS.Statements.IsodynamicJoinFixedModes
import QS.Proofs.ZeroJoinHighUniform
import QS.Proofs.ZeroJoinHighLink
import QS.Proofs.ZeroJoinMeridianInputs
import QS.Proofs.ZeroJoinSlab
import QS.Proofs.NonzeroJoinCauchy

/-! Local type checks for the writers. Only definitions and signatures of the
new companions are used. No new proof stub enters this file. -/

namespace QS.X318

open Metric

example (assemble : FiniteOrderFrontier_of) (ha : FiniteOrderCommonLine)
    (hb : IsodynamicZeroPairingJoin) (hc : IsodynamicNonzeroPairingJoin) :
    FiniteOrderFrontier := assemble ⟨ha, hb, hc⟩

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c r σ : ℝ}

-- Both continuations give the identical collar. In the application D can be I.
example (hb : IsodynamicZeroPairingJoin) (hc : IsodynamicNonzeroPairingJoin)
    (ok : d.Valid) {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
    (tr : IsFamilyTranslation d.V d.B d.s d.I X M N d.Φ d.K)
    (ord : ∃ n, ¬ HasFluxStrengthJet d.B X d.t₀ n) (D : Set ℝ)
    (hD : IsBandInterval d.I D) (mem : d.t₀ ∈ D) :
    ∃ E, IsBandInterval D E ∧ d.t₀ ∈ E ∧ MatchesRotationOn d.V d.s E d.K d.o d.e := by
  rcases eq_or_ne (d.A d.t₀) 0 with hz | hn
  · exact hb d ok hz D hD mem
  · exact hc d ok hn X M N tr ord D hD mem

-- M287 A1 at the central leaf. No primitive representation of this leaf.
example (ok : d.Valid) {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
    (tr : IsFamilyTranslation d.V d.B d.s d.I X M N d.Φ d.K) : d.Orbit :=
  ⟨X d.t₀, M, N, tr.family.chart _ ok.mem, tr.orbit _ ok.mem⟩

noncomputable abbrev ref (d : IsoJoin) (α : ℝ → ℝ) :=
  Meridian.reference d.o d.e d.Ψ α

open Meridian.High

-- Check the row recursion before instantiating the large coefficients.
theorem slow (T : (E3 → ℝ) → E3 → ℝ) (J H : E3 → ℝ) (q : Block (E3 → ℝ)) :
    IsoJoin.observation T J H q.d q.a q.b q.i q.t q.m = Row.obstruction T q J H := rfl

theorem coefficients (d : IsoJoin) (α : ℝ → ℝ) :
    let g := terms (ref d α)
    let T := Meridian.along (ref d α).T
    let q := g.block T
    d.tests α = ⟨g.J, g.Δ, g.quad T,
      IsoJoin.observation T g.J g.H q.d q.a q.b q.i q.t q.m⟩ := rfl

theorem observation (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).obs = (terms (ref d α)).obs (Meridian.along (ref d α).T) := by
  rw [coefficients]
  exact slow _ _ _ _

theorem quadratic (d : IsoJoin) (α : ℝ → ℝ) :
    (d.tests α).quad = (terms (ref d α)).quad (Meridian.along (ref d α).T) := rfl

-- All coefficients, including the orientation and the third slow row,
-- reduce to the actual functions in 34. No polynomial identity is assumed.
theorem tests (x : E3) : d.Tests α x ↔ Meridian.High.Tests (ref d α) x := by
  unfold IsoJoin.Tests
  dsimp only
  rw [observation, quadratic]
  constructor
  · rintro ⟨j, delta, quad, obs⟩
    exact ⟨j, delta, quad, obs⟩
  · intro h
    exact ⟨h.J, h.Δ, h.quad, h.obs⟩

theorem adapted (core : d.Core) (ha : d.Adapted α U) :
    (ref d α).Adapted U d.V d.Ψ d.s d.A :=
  ⟨⟨ha.isOpen, core.unit, ha.stable, orbitMean_rotatePoint core.unit d.o d.Ψ,
     ha.smooth, ha.profile, ha.axis, ha.submersion⟩,
    ha.subset, ha.actual, ha.actualSmooth, ha.nonzero⟩

theorem of_adapted (inside : d.S ⊆ U) (ha : (ref d α).Adapted U d.V d.Ψ d.s d.A) :
    d.Adapted α U :=
  ⟨inside, ha.subset, ha.regular.isOpen, ha.regular.stable, ha.regular.axis,
    ha.regular.smooth, ha.regular.submersion, ha.nonzero, ha.regular.profile,
    ha.actualSmooth, ha.actual⟩

private theorem ctrl {D : ℝ → Set E3} {F : ℝ → ℝ} {k : ℝ} {g : E3 → ℝ}
    (h : IsoJoin.Controlled U D F k g) : Meridian.Controlled U D F k g :=
  ⟨h.1, h.2⟩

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

private theorem of_ctrl {D : ℝ → Set E3} {F : ℝ → ℝ} {k : ℝ} {g : E3 → ℝ}
    (h : Meridian.Controlled U D F k g) : IsoJoin.Controlled U D F k g :=
  ⟨h.smooth, h.bound⟩

-- A writer constructing 34's Inputs directly can recover every A4 field.
theorem of_inputs (h : Meridian.Inputs (ref d α) d.S (cthickening r d.S) U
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

-- The remaining data for Uniform follow from the regular action and flatness.
theorem uniform (core : d.Core) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    (vis : ∀ x ∈ d.S, d.Tests α x) :
    Meridian.High.Uniform (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ)
      (d.K - rotationField d.o d.e) d.B d.Ψ (currentDefect d.B d.Φ) := by
  have rot := rotatePoint_mem_leaf core.action.action core.unit core.action.label_invariant
    (eqOn_of_matchesRotationToAllOrders core.flat)
  have div := NonzeroJoin.divergence_sub_rotation core.band.label.isOpen
    core.action.action core.action.solenoidal d.o d.e
  exact ⟨inputs core ha h, fun _ _ hx => rotatePoint_mem_joinSlab core.unit rot hx,
    fun z hz => div z (ha.subset hz), core.band.label.compact _ core.mem, ha.inside,
    fun x hx => (tests x).mp (vis x hx)⟩

-- At nonzero pairing A4 supplies the profile, joining jets and slab.
-- The two geometric steps still needed by the writer are speed and order transfer.
example (propA : IsodynamicJoinTests) (ok : d.Valid) (orb : d.Orbit)
    (speed : d.a d.t₀ ≠ 0) (pair : d.A d.t₀ ≠ 0) (hc : d.Center c)
    (hα : α c = d.A d.t₀) (ha : d.Adapted α U) (h : d.Inputs α U c r σ)
    {j : ℕ} (hj : d.ExactOrder α j) :
    Meridian.High.Uniform (ref d α) d.S (cthickening r d.S) U
      (joinSlab d.S d.o d.e d.Ψ c r σ) d.v d.B d.Ψ d.h :=
  uniform ok.toCore ha h
    (propA d ok.toCore orb speed c hc α U (by rwa [hα]) ha h.jets j hj)

-- The exact sum in Proposition B uses 34's scalar Fourier modes.
example (x : E3) (n : ℤ) :
    let f := ref d α
    d.modeSize α x n = ‖f.mode (f.y d.v) x n‖ + ‖f.mode (f.d d.v) x n‖ +
      ‖f.mode (f.u d.v) x n‖ + ‖f.mode (Meridian.along f.P (f.d d.v)) x n‖ +
      ‖f.mode d.h x n‖ := rfl

-- The same reference and radius can be used in both estimates.
example (a4 : IsodynamicJoinInputs) (propB : IsodynamicJoinFixedModes)
    (ok : d.Valid) (pair : d.A d.t₀ ≠ 0) (hc : d.Center c) :
    ∃ (α : ℝ → ℝ) (U : Set E3), α c ≠ 0 ∧ d.Adapted α U ∧
      ∃ r > 0, ∀ σ : ℝ, (σ = 1 ∨ σ = -1) →
        d.Inputs α U c r σ ∧
          ∀ n : ℤ, n ≠ 0 → ∀ τ > (0 : ℝ),
            ∃ C > (0 : ℝ), ∃ ε₀ > 0, ∀ ε ∈ Set.Ioc 0 ε₀,
              ∀ x ∈ d.slab c r σ ε,
                let F := d.amplitude c r σ ε
                d.modeSize α x n ≤ if F = 0 then 0 else C * F ^ ((3 : ℝ) / 2 - τ) := by
  obtain ⟨α, U, hα, ha, r₁, hr₁, h₁⟩ := a4 d ok c hc
  obtain ⟨r₂, hr₂, h₂⟩ := propB d ok pair c hc α U ha
  have hr := lt_min hr₁ hr₂
  exact ⟨α, U, by rwa [hα], ha, min r₁ r₂, hr, fun t ht =>
    ⟨h₁ _ ⟨hr, min_le_left _ _⟩ t ht, (h₂ _ ⟨hr, min_le_right _ _⟩).2 t ht⟩⟩

example (propB : IsodynamicJoinFixedModes) (ok : d.Valid) (pair : d.A d.t₀ ≠ 0)
    (hc : d.Center c) (ha : d.Adapted α U) :
    ∃ r₀ > 0, ∀ r ∈ Set.Ioc 0 r₀, cthickening r d.S ⊆ U ∧
      ∀ σ : ℝ, (σ = 1 ∨ σ = -1) → ∀ n : ℤ, n ≠ 0 → ∀ τ > (0 : ℝ),
        ∃ C > (0 : ℝ), ∃ ε₀ > 0, ∀ ε ∈ Set.Ioc 0 ε₀,
          ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε,
            let F := Meridian.amplitude (joinSlab d.S d.o d.e d.Ψ c r σ) d.v ε
            d.modeSize α x n ≤ if F = 0 then 0 else C * F ^ ((3 : ℝ) / 2 - τ) :=
  propB d ok pair c hc α U ha

#print axioms slow
#print axioms coefficients
#print axioms quadratic
#print axioms observation
#print axioms tests
#print axioms adapted
#print axioms of_adapted
#print axioms inputs
#print axioms of_inputs
#print axioms uniform
#print axioms Meridian.High.Uniform.cartesian

end QS.X318
