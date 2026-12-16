module
import QS.Lib.ClockProfileReduction
open QS.ClockProfile

-- The two pivots include the full packed cubic and mix through order three.
set_option maxHeartbeats 8000000 in
example : Kind.fast.pivotTest ∧ Kind.fast.rcTest := by
  unfold Kind.pivotTest Kind.rcTest
  decide +kernel
