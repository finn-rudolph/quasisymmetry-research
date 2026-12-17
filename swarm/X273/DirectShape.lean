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

example (h : fast.verify = true) : fast.Checked := verified h
example (h : linear.verify = true) : linear.Checked := verified h
end QS.ClockProfile.Kind
#print axioms QS.ClockProfile.Kind.verified
open QS.ClockProfile
#print axioms moveColumn
#print axioms Kind.Root.injective
#print axioms Kind.d_unit
#print axioms Kind.reduce
#print axioms Kind.Root.residuals
#print axioms Kind.solve_R
#print axioms Kind.rows_zero
#print axioms Kind.minor_zero
#print axioms weighted
#print axioms Plan.sound
#print axioms Trials.sound
#print axioms Kind.Checked.bounds
#print axioms Kind.fast_exclusion
#print axioms Kind.linear_exclusion
