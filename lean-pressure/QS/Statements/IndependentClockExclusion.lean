module

public import QS.Defs.IndependentClock

@[expose] public section

namespace QS

open Pressure

/-- [f7336e11, dd58d814], X161 theorem, X165 projection, endpoint, second
and REVIEW_1 §§2–3. On real Taylor data, P4 and C₄₃ force curvature
algebraic over both clocks if either early pair is active. -/
def IndependentClockExclusion : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 2 → taylorAt (C d 4 3) s = 0 →
      d.ActiveThroughAt s 2 →
        IsAlgebraic (d.pairClockField s) (taylorAt d.k s) ∧
        IsAlgebraic (d.clockField s) (taylorAt d.k s)

end QS
