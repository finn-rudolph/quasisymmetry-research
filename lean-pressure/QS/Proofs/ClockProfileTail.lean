module

public import QS.Data.ClockProfileTail
public import QS.Lib.ClockProfileTail

/-! Compare gen/clock_profile_tail.py with the original parameter
terms of M before resuming the fold in ClockProfileIdentity. -/

public section
namespace QS.ClockProfile.Kind

-- The nested reads of the packed terms exceed the default depth.
set_option maxRecDepth 1000000 in
-- Check the parameter terms of M through order six in the fast profile.
set_option maxHeartbeats 1000000000 in
theorem fast_tail : fast.steps.TailCheck fast.tailM := by
  unfold Steps.TailCheck
  decide +kernel

-- The same packed terms are used in both profiles.
set_option maxRecDepth 1000000 in
-- Check the seven coefficients of the suffix in the other quadratic field.
set_option maxHeartbeats 1000000000 in
theorem linear_tail : linear.steps.TailCheck linear.tailM := by
  unfold Steps.TailCheck
  decide +kernel

end QS.ClockProfile.Kind
