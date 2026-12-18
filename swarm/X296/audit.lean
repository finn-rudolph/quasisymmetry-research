module

import QS.Proofs.ClockCurveExclusion_witness
import QS.Proofs.PressureP6Rigidity_witness
import QS.Proofs.ClockQuadraticExample
import QS.Proofs.ClockQuadraticExampleChecks
import QS.Proofs.ClockQuadraticExampleInputs
import QS.Proofs.ClockQuadraticExampleClocks
import QS.Statements.IndependentClockExclusion_witness

#print axioms QS.ClockQuadraticExample.inverse
#print axioms QS.ClockQuadraticExample.rows
#print axioms QS.ClockQuadraticExample.root
#print axioms QS.ClockQuadraticExample.Parameters.turn
#print axioms QS.ClockQuadraticExample.Parameters.clocks
#print axioms QS.ClockQuadraticExample.Parameters.p5
#print axioms QS.ClockQuadraticExample.moving
#print axioms QS.ClockQuadraticExample.independent
#print axioms QS.ClockCurveExclusion_witness.proof
#print axioms QS.PressureP6Rigidity_witness.proof

-- Test the projection against the frozen second conjunct of 28.
example (h : QS.IndependentClockExclusion_witness) : QS.IndependentClockExclusion_witness :=
  ⟨h.1, QS.ClockQuadraticExample.independent⟩
