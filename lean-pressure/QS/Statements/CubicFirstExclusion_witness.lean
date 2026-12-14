module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

/-- X87 helix and X158 S. The P6 hypotheses hold for particular data.
P5 permits a first cubic and P4 permits all four later pairs together. -/
def CubicFirstExclusion_witness : Prop :=
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.ParticularThrough Set.univ 4 ∧ Pressure.P6 d Set.univ ∧
    d.profiles.n = 1 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l : ℝ, d.k l = 1 ∧ d.τ l = 1 ∧ d.σ l = 0) ∧
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.AnalyticOn Set.univ ∧ d.MovesOn Set.univ ∧
    d.ParticularThrough Set.univ 2 ∧ Pressure.P5 d Set.univ ∧
    0 < d.profiles.n ∧ d.profiles.g * d.profiles.n = 1 ∧ 0 < d.profiles.pp ∧
    (∀ s : ℝ, d.modes.ActiveAt s 3 1) ∧ d.modes.AbsentOn Set.univ 3 3 ∧
    let N := Pressure.C (d.without 3) 4 3
    (∀ l : ℝ, N l = d.modes.a 3 1 l / 5) ∧ ∃ s t : ℝ, N s ≠ N t) ∧
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 2 ∧ Pressure.P4 d Set.univ ∧
    d.profiles.g * d.profiles.n = 1 ∧
    ∀ j m : ℕ, 3 ≤ j → j ≤ 4 → TransportPairs.slot j m →
      ∀ l : ℝ, d.modes.a j m l ^ 2 + d.modes.b j m l ^ 2 = 1)

end QS
