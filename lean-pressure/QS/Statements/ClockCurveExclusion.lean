module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

/-- [aaa773f7], X152 R and REVIEW H–R. At any one real P6 Taylor center,
an active pair through degree four precludes curvature algebraic over the clock. -/
def ClockCurveExclusion : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, Pressure.TaylorRowsThrough d s 4 → d.ActiveThroughAt s 4 →
      Transcendental (d.clockField s) (Pressure.taylorAt d.k s)

end QS
