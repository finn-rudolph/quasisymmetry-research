module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

/-- X164 controls, quadratic solutions at zero slope. P5 admits moving
curvature algebraic over the clock with quadratic and both quartic pairs. -/
def ClockCurveExclusion_witness : Prop :=
  ∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.AnalyticOn Set.univ ∧ d.MovesOn Set.univ ∧ Pressure.P5 d Set.univ ∧
    0 < d.profiles.n ∧ d.profiles.g * d.profiles.n = 1 / 2 ∧
    d.profiles.pp = 0 ∧ d.profiles.pp2 ≠ 0 ∧
    ∀ s : ℝ, IsAlgebraic (d.clockField s) (Pressure.taylorAt d.k s) ∧
      d.modes.ActiveAt s 2 2 ∧
      d.modes.a 4 2 s ^ 2 + d.modes.b 4 2 s ^ 2 = 1 ∧
      d.modes.a 4 4 s ^ 2 + d.modes.b 4 4 s ^ 2 = 1

end QS
