module

public import QS.Lib.ClockProfileApplication

/-! Direct closed checks on the packed inputs and the generated
column replacements from gen/clock_profile.py. A single check per
profile shares the recurrence across all rows and all minors. -/

public section

namespace QS.ClockProfile.Kind

/-- The arithmetic predicate is decidable before choosing the profile. -/
def checking (s : Kind) : Decidable s.Checked := by
  unfold Checked pivotTest rcTest degreeTest cellTest P.test
  infer_instance

def verify (s : Kind) : Bool := @decide s.Checked (checking s)

theorem verified {s : Kind} (h : s.verify = true) : s.Checked :=
  @of_decide_eq_true _ (checking s) h

-- Reduction nests the folds over all decoded terms inside the six
-- successive order computations and the column replacements.
set_option maxRecDepth 1000000 in
-- Reconstruct the fast profile through order six and check all degree
-- and coefficient conditions, including all 22 row expansions.
set_option maxHeartbeats 100000000 in
theorem fast_checked : fast.Checked := verified (by decide +kernel)

-- The linear profile has the same nested folds as the fast profile.
set_option maxRecDepth 1000000 in
-- The linear profile has larger integer coefficients at the same orders.
set_option maxHeartbeats 100000000 in
theorem linear_checked : linear.Checked := verified (by decide +kernel)

end QS.ClockProfile.Kind
