module

import QS.Lib.ClockEndBalanceBounded
import QS.Lib.ClockBoundedApply
import QS.Lib.ClockBoundedCheck
import QS.Proofs.ClockDiskInputFive

#print axioms QS.PressurePlace.Quintic.five_identity
open QS.ClockCurve.Curve
#print axioms Bounded.width
#print axioms Bounded.tests
#print axioms Bounded.Frame.rows
#print axioms Bounded.Frame.valid
#print axioms Bounded.half_four
#print axioms Bounded.half_two
#print axioms Bounded.three_quarters
#print axioms Bounded.full_four
#print axioms Rates.Stationary.half_four_raw
#print axioms Rates.Stationary.half_two_raw
#print axioms Rates.Stationary.three_quarters_raw
#print axioms Rates.Stationary.full_four_raw
#print axioms Rates.Stationary.half_quartics
#print axioms Rates.Stationary.full_quartic

-- Trace the separate leading tests used by the two higher callers.
#print axioms Rates.third_projection_raw
#print axioms Rates.Stationary.negative_half_raw
#print axioms Rates.Stationary.speeds
#print axioms Rates.Stationary.classify
#print axioms EndPlace.stationary_parameters
