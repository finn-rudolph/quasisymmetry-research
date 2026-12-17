module
import QS.Lib.ClockLeadingMatchComparison

/-! Small inputs for replay.py. Keep the original order of the rules
in b5cfcce alongside the corrected order. The original comparison
did not rewrite the right side. No proof depends on this diagnostic. -/

open QS QS.ActiveClock QS.ClockCurve.Curve QS.ClockCurve.Curve.LeadingMatch
open QS.ClockCurve.Curve.Slice.Lift QS.ClockCurve.Curve.Rates

noncomputable def original (fast : Bool) :=
  List.replicate 2 (prof (if fast then u₁ else u₀)) ++
  (if fast then List.replicate 3 zeroA ++ List.replicate 3 spin
   else List.replicate 5 negA ++ List.replicate 5 Stationary.halfA) ++
  List.replicate 8 Rates.sign ++ elementary ++ elementary

def bits (r : Packed.Rule) := (r.c, r.ids, r.rhs.terms, r.rhs.ok)

#reduce (ops.map fun t => (t.1.code, t.1.ok))
#reduce (extendedRates, RowLift.consts)
#reduce simplify.map bits
#reduce (original false).map bits
#reduce (original true).map bits
#reduce (rules false).map bits
#reduce (rules true).map bits
#reduce (List.range 48).map (fun i => ((src false i).code, (src false i).ok))
#reduce (List.range 48).map (fun i => ((src true i).code, (src true i).ok))
#reduce (Form.times (.num 1152) target).code
