module

public import QS.Lib.ActiveClockFieldPilot
public import QS.Lib.ActiveClockFieldRates
public import QS.Lib.ActiveClockFieldRecovery

/-! Projection steps in companion 24. -/

@[expose] public section

namespace QS.ActiveClock

open Pressure LaurentSeries IntermediateField PressureRowModel

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {r : ℕ}

/-- Both phases of the two lowest transported pairs. -/
def EarlyIn (d : PressureData) (s : ℝ) (A : IntermediateField ℂ ℂ⸨X⸩) : Prop :=
  ∀ j m : ℕ, j ≤ 2 → TransportPairs.slot j m →
    taylorAt (d.modes.a j m) s ∈ A ∧ taylorAt (d.modes.b j m) s ∈ A

theorem early_clock (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    {S : Set ℂ⸨X⸩} (hu : d.clockAt s ∈ S) : EarlyIn d s (adjoin ℂ S) := by
  have hle : d.clockField s ≤ adjoin ℂ S :=
    adjoin_le_iff.mpr (Set.singleton_subset_iff.mpr (subset_adjoin ℂ _ hu))
  intro j m hj hm
  obtain ⟨h₁, h₂⟩ := modes_mem hr hc hs (hj.trans (by decide)) hm
  exact ⟨hle h₁, hle h₂⟩

theorem early_zero (hr : d.RegularOn J) (hs : s ∈ J) (ha : ¬d.ActiveThroughAt s 2)
    (A : IntermediateField ℂ ℂ⸨X⸩) : EarlyIn d s A := by
  intro j m hj hm
  obtain ⟨h₁, h₂⟩ := inactive_zero hr hs (hj.trans (by decide)) hm
    (fun h => ha ⟨j, m, hj, hm, h⟩)
  rw [h₁, h₂]
  exact ⟨A.zero_mem, A.zero_mem⟩

/-- X152 rates. Only the nonzero norm locus needs the rate projection. -/
theorem rate_projection (hr : d.RegularOn J) (hs : s ∈ J) (hp : PilotRegime d)
    (h : TaylorRowsThrough d s r) (he : PilotEquations d s)
    {A : IntermediateField ℂ ℂ⸨X⸩} (ha : coordinates d s ⊆ A) (hm : EarlyIn d s A) :
    RatesOver d s A := sorry

/-- X152 D §§1–3, including the resonant constant curvature case. -/
theorem torsion_projection (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (hi : HasIncrementsOn d J) (hp : PilotRegime d) (hr2 : 2 ≤ r) (hr4 : r ≤ 4)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r) (he : PilotEquations d s) :
    IsAlgebraic (d.curvatureClockField s) (taylorAt d.Yc s) := sorry

/-- Given algebraic Y, the quadratic coefficient of the first pilot and
terminal recovery suffice on the transcendental clock branch. -/
theorem tilt_projection (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (hi : HasIncrementsOn d J) (hr2 : 2 ≤ r) (hr4 : r ≤ 4)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r) (he : PilotEquations d s)
    (hy : IsAlgebraic (d.curvatureClockField s) (taylorAt d.Yc s)) :
    IsAlgebraic (d.curvatureClockField s) (taylorAt d.σ s) := sorry

/-- X152 D §4, place over clock infinity. -/
theorem clock_projection (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (hi : HasIncrementsOn d J) (hr2 : 2 ≤ r) (hr4 : r ≤ 4)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r) (he : PilotEquations d s)
    (ht : IsAlgebraic (d.curvatureClockField s) (taylorAt d.σ s)) :
    IsAlgebraic (d.curvatureField s) (d.clockAt s) := sorry

end QS.ActiveClock
