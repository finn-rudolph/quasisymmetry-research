module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- X87 helix and the moving P5 test in statements/QuarticRigidity.md.
Full P6 permits nonzero torsion. Before its last four rows both quartics can be active. -/
def QuarticRigidity_witness : Prop :=
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.ParticularThrough Set.univ 4 ∧
    Pressure.P6 d Set.univ ∧ d.profiles.n = 1 ∧ d.profiles.I₂ = 2 ∧
    d.profiles.pp = 1 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l, d.k l = 1 ∧ d.τ l = 1 ∧ d.σ l = 0) ∧
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.ParticularThrough Set.univ 3 ∧
    Pressure.P5 d Set.univ ∧ d.MovesOn Set.univ ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l, d.modes.a 4 2 l ^ 2 + d.modes.b 4 2 l ^ 2 = 1 ∧
      d.modes.a 4 4 l ^ 2 + d.modes.b 4 4 l ^ 2 = 1)

end QS
