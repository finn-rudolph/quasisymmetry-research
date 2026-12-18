module

public import QS.Lib.ClockBoundedCode

/-! Direct kernel calculation on the six original disk rows.
The two degree-five rows are shared across all four comparisons. -/

public section

namespace QS.ClockCurve.Curve.Bounded

-- Check the slot bounds of Q₄ and both degree-five rows term by term.
set_option maxHeartbeats 10000000 in
set_option maxRecDepth 1000000 in
theorem width : Width := by
  unfold Width
  decide +kernel

-- One joint projection and triangular reduction through index two on
-- the raw rows, including the 84364 and 33493 terms in C₅₂ and C₅₄.
set_option maxHeartbeats 4000000000 in
set_option maxRecDepth 2000000 in
theorem tests : Tests := by
  unfold Tests
  decide +kernel

end QS.ClockCurve.Curve.Bounded
