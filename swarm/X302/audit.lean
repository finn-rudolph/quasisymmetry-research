module

import QS.Proofs.ActiveClockField_witness
import QS.Proofs.ClockTurnExampleRows

open QS QS.ClockTurnExample QS.ActiveClock.Packed

#print axioms QS.ClockTurnExample.regular
#print axioms QS.ClockTurnExample.compatible
#print axioms QS.ClockTurnExample.analytic
#print axioms QS.ClockTurnExample.amplitude
#print axioms QS.ClockTurnExample.acceleration
#print axioms QS.ClockTurnExample.square_mem
#print axioms QS.ClockTurnExample.rows
#print axioms QS.ClockTurnExample.p4
#print axioms QS.ActiveClockField_witness.proof

/-- Exercise the two changes tested by X179, holding the profiles fixed.
Supply factors of 35 as well as 36. A rejection below means a nonempty
remainder with all computational guards satisfied. -/
private noncomputable def phaseTest (den : ℤ) := (times (const (scale * 35^8)) (raw QS.RowLift.jet_C32_0)).rewriteAll
  (rules.map fun r => if r.ids == [21] || r.ids == [22] then { r with c := den } else r)

example : check (phaseTest 36) (raw []) = true := by decide +kernel
example : (phaseTest (-36)).ok = true ∧ QS.Cert.isNil (phaseTest (-36)).terms = false := by
  decide +kernel
example : (phaseTest 35).ok = true ∧ QS.Cert.isNil (phaseTest 35).terms = false := by
  decide +kernel
