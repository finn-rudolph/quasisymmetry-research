module

public import QS.Lib.ClockProfileReuse

/-! One shared computation per profile. Identify all seven witnesses
from gen/clock_profile_shared.py with the original recurrence, checking
the Q₃ and M₃ pivots at the same time. Neither application has to
reconstruct the recurrence again. -/

public section
namespace QS.ClockProfile.Kind

-- The nested reads of the packed terms exceed the default depth.
set_option maxRecDepth 1000000 in
-- Reconstruct the eight residuals through order six and compare every term.
set_option maxHeartbeats 100000000 in
theorem fast_agrees : fast.Agrees :=
  @of_decide_eq_true _ fast.agreesTest (by decide +kernel)

-- The linear case has the same nested reads.
set_option maxRecDepth 1000000 in
-- Reconstruct all eight residuals with the larger linear coefficients.
set_option maxHeartbeats 100000000 in
theorem linear_agrees : linear.Agrees :=
  @of_decide_eq_true _ linear.agreesTest (by decide +kernel)

end QS.ClockProfile.Kind
