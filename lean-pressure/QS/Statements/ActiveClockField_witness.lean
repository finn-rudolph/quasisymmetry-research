module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

/-- X164 controls, A = 2 and I₂/n = 1/6, with negative frequency.
At a P4 turn the quadratic pair can be active with zero cosine coefficient,
zero pressure jets, zero shifted norm and curvature algebraic over the clock. -/
def ActiveClockField_witness : Prop :=
  ∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.AnalyticOn Set.univ ∧ Pressure.P4 d Set.univ ∧
    d.profiles.pp = 0 ∧ d.profiles.pp2 = 0 ∧ d.profiles.pp4 = 0 ∧
    d.profiles.n < 0 ∧ d.profiles.n ^ 2 = 8 ∧ d.profiles.g * d.profiles.n = -1 / 2 ∧
    deriv d.k 0 = 0 ∧ iteratedDeriv 2 d.k 0 ≠ 0 ∧
    IsAlgebraic (d.clockField 0) (Pressure.taylorAt d.k 0) ∧
    d.modes.a 2 2 0 = 0 ∧
    ∀ l : ℝ, d.Gc l = 0 ∧ d.modes.a 2 2 l ^ 2 + d.modes.b 2 2 l ^ 2 = 1 / 54

end QS
