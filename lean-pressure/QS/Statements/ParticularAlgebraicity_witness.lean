module

public import QS.Defs.PressureGerms

@[expose] public section

namespace QS

/-- The two tests in statements/ParticularAlgebraicity.md, X164 controls and X158 S.
The particular residual can vanish or be nonconstant with active cubic transport. -/
def ParticularAlgebraicity_witness : Prop :=
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.AnalyticOn Set.univ ∧
    d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 3 ∧ Pressure.P4 d Set.univ ∧
    d.profiles.pp = 0 ∧ ∀ l, d.Gc l = 0 ∧ Pressure.C (d.without 3) 4 3 l = 0) ∧
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.AnalyticOn Set.univ ∧
    d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 2 ∧ Pressure.P5 d Set.univ ∧
    0 < d.profiles.n ∧ 0 < d.profiles.pp ∧ (∀ l, 0 < d.Gc l) ∧
    (¬ d.modes.AbsentOn Set.univ 3 1) ∧ d.modes.AbsentOn Set.univ 3 3 ∧
    let N := Pressure.C (d.without 3) 4 3
    Pressure.IsTrigOn N Set.univ ∧ (∀ l, N l = d.modes.a 3 1 l / 5) ∧
      ∃ s t : ℝ, N s ≠ N t)

end QS
