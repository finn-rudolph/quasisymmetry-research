module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- X87 helix and X164 controls in statements/PressureP6Rigidity.md.
P6 admits torsion and shear. P5 still allows moving curvature with
an active quadratic pair and both quartics on a half-integer plateau. -/
def PressureP6Rigidity_witness : Prop :=
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    Pressure.P6 d Set.univ ∧ d.profiles.g = 1 ∧ d.profiles.n = 1 ∧
    d.profiles.I₂ = 2 ∧ d.profiles.pp = 1 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l, d.k l = 1 ∧ d.τ l = 1 ∧ d.σ l = 0) ∧
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    Pressure.P5 d Set.univ ∧ d.MovesOn Set.univ ∧
    0 < d.profiles.n ∧ d.profiles.g * d.profiles.n = 1 / 2 ∧
    d.profiles.pp = 0 ∧ d.profiles.pp2 ≠ 0 ∧
    ∀ l, 0 < d.modes.a 2 2 l ^ 2 + d.modes.b 2 2 l ^ 2 ∧
      d.modes.a 4 2 l ^ 2 + d.modes.b 4 2 l ^ 2 = 1 ∧
      d.modes.a 4 4 l ^ 2 + d.modes.b 4 4 l ^ 2 = 1)

end QS
