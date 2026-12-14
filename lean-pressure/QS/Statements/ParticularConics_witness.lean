module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- The P5 tests in statements/ParticularConics.md, X164 controls and X31 C.
Both frequencies occur through a turn, including zero pressure slope at full speed. -/
def ParticularConics_witness : Prop :=
  (∃ (d : PressureData) (A ω : ℝ), d.RegularOn Set.univ ∧ d.MovesOn Set.univ ∧
    d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
    d.HasConicOn Set.univ 1 A ω 0 ∧ d.profiles.n < 0 ∧
    d.profiles.pp = 0 ∧ d.profiles.pp2 ≠ 0) ∧
  (∃ (d : PressureData) (A ω : ℝ), d.RegularOn Set.univ ∧ d.MovesOn Set.univ ∧
    d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
    d.HasConicOn Set.univ 2 A ω 0 ∧ 0 < d.profiles.n ∧ ∀ l, 0 < d.Gc l)

end QS
