module

import QS.Statements.AngularDefect
import QS.Statements.PrimitiveRanks
import QS.Statements.SingularDefectBounds
import QS.Statements.ClosedFrenetCircle
import QS.Statements.RankOneDisk
import QS.Statements.TransverseKernelRigidity
import QS.Statements.BinormalMixedRigidity
import QS.Statements.BinormalSliceRigidity
import QS.Statements.RankOneCircle
import QS.Statements.RankOneDisk_witness
import QS.Statements.BinormalMixedRigidity_witness
import QS.Statements.BinormalSliceRigidity_witness
import Mathlib.Tactic.NormNum

/-! Type checks for companions 12–16, with all paper statements as inputs. -/

namespace QS

-- The actual hypotheses supply 03 and the full bound of 07 at any core point.
example (defect : AngularDefect) (estimate : SingularDefectBounds)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ)
    (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (sig : HasPrimitiveSignature Γ K Ψ 1 ε) (x : E3) (hx : x ∈ Γ) :
    HasAngularIdentities U B p Φ K Ψ ∧ HasRelativeDefectBounds U B Φ Ψ x ∧
      HasNilpotentProjection U B Φ K Ψ x := by
  refine ⟨(defect.2 U Γ B p s I fill Φ K Ψ A a core.extended).1, ?_⟩
  exact (estimate U Γ B p s I fill Φ K Ψ A a core.extended).2 x
    (fill.axis.1 hx) (core.critical x hx) (le_of_eq (sig.rank x hx))

-- Check the full split in normalized units, including the physical input of 15.
example (produce : RankOneDisk) (V : TransverseKernelRigidity) (mixed : BinormalMixedRigidity)
    (slice : BinormalSliceRigidity) (close : ClosedFrenetCircle)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ)
    (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (sig : HasPrimitiveSignature Γ K Ψ 1 ε) :
    ∃ (c : DiskScale) (d : RankOne.Disk) (o e : E3) (r : ℝ),
      RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d ∧
      IsAxisCircle (RankOne.spatial c ε '' Γ) o e r := by
  obtain ⟨c, d, disk, h⟩ := produce.1 U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig
  have row := h.rows
  have low : d.data.LowerRowsOn Set.univ :=
    fun l _ => ⟨row 2 (by decide) (by decide) 0 (by decide) l,
      row 2 (by decide) (by decide) 1 (by decide) l,
      row 3 (by decide) (by decide) 0 (by decide) l,
      row 3 (by decide) (by decide) 1 (by decide) l,
      row 3 (by decide) (by decide) 2 (by decide) l⟩
  have top := row 4 (by decide) (by decide)
  have fixed : d.data.ConstantOn Set.univ := by
    rcases h.branch with hv | hl
    · apply V d.data d.period hv h.regular h.periodic h.riccati
      intro l hmem
      obtain ⟨r20, _, r30, _, r32⟩ := low l hmem
      exact ⟨r20, r32, r30, top 3 (by decide) l, top 2 (by decide) l, top 0 (by decide) l⟩
    by_cases hzero : d.data.c.e = 0
    · exact slice.2 U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig c d disk h hl hzero
    · exact mixed d.data Set.univ Set.univ_nonempty isPreconnected_univ hl hzero h.regular
        h.riccati ⟨low, fun l _ => ⟨top 2 (by decide) l, top 3 (by decide) l⟩⟩
  obtain ⟨κ, τ, hk, axial⟩ := fixed
  have curve := disk.disk.closed_axis
  obtain ⟨_, ⟨o, e, circle, _⟩, _⟩ := close.1 d.axis d.period κ τ
    ⟨curve.period_pos, curve.periodic, disk.disk.smooth_axis.of_le (by simp),
      disk.disk.unit_speed, hk, fun l => (axial l trivial).1, fun l => (axial l trivial).2⟩
  exact ⟨c, d, o, e, κ⁻¹, disk, disk.core ▸ circle⟩

-- No extremum or j=0 premise is needed in the free scalar check of 12.
example (disk : RankOneDisk) (test : RankOneDisk_witness) :
    ∃ d : RankOne.Data, d.c.j = 1 ∧ ∀ l : ℝ,
      2 = 4 * deriv d.energy l +
        d.K l * (d.c.d₃ - 2 * d.s l * d.c.e + d.s l ^ 2 * d.c.j) + d.c.j / d.K l := by
  obtain ⟨d, reg, ric, hb, _, _, _, _, hj, _, data⟩ := test.2
  refine ⟨d, hj, fun l => ?_⟩
  exact (data l).2.2.2.symm.trans ((disk.2 d _ reg ric).recentered hb l trivial)

-- The drift part of 15 takes the lower rows of the radial control.
example (test : BinormalSliceRigidity_witness) (slice : BinormalSliceRigidity) :
    ∃ d : RankOne.Disk, ∃ E, d.data.HasDriftingMoments E := by
  obtain ⟨d, ⟨unit, hl, he, _⟩, low, _⟩ := test.1 0
  obtain ⟨_, _, _, _, _, _, _, _, _, _, h, _⟩ := unit
  exact ⟨d, (slice.1 d.data d.period hl he h.regular h.periodic h.riccati low).1⟩

-- At equality the mixed branch requires no strictly positive quartic remainder.
example (test : BinormalMixedRigidity_witness) (mixed : BinormalMixedRigidity) :
    ∃ d : RankOne.Disk, d.data.c.higher 0 4 = 1 / 2 ∧ d.data.ConstantOn Set.univ := by
  obtain ⟨d, unit, hl, he, hv, rows⟩ := test 0
  obtain ⟨_, _, _, _, _, _, _, _, _, _, h, _⟩ := unit
  have hn : d.data.c.e ≠ 0 := by rw [he]; norm_num
  exact ⟨d, hv, mixed _ Set.univ Set.univ_nonempty isPreconnected_univ hl hn h.regular
    h.riccati rows⟩

-- The output in original units can be used directly on the rank-one branch of 06.
example (ranks : PrimitiveRanks) (circle : RankOneCircle)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ)
    (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) :
    ∃ (r : ℕ) (ε : ℝ), HasPrimitiveSignature Γ K Ψ r ε ∧
      (r = 1 → HasSignedLabel U Γ B p s I K Ψ a Ψ₀ ε ∧
        ∃ o e R, IsAxisCircle Γ o e R) := by
  obtain ⟨_, _, r, ε, sig, _, label⟩ := ranks U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ core
  refine ⟨r, ε, sig, ?_⟩
  rintro rfl
  obtain ⟨o, e, κ, _, _, circ, _⟩ := circle U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ ε core sig
  exact ⟨label (by decide), o, e, κ⁻¹, circ⟩

end QS
