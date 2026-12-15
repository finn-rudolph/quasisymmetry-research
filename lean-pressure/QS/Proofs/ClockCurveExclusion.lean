module

public import QS.Statements.ClockCurveExclusion
import QS.Proofs.ActiveClockField
import QS.Proofs.PressureRows
import QS.Proofs.ClockCurveExclusionFilters

/-- Apply 24 at this center. Its nonflatness and finite-state conclusions
supply a moving formal curve. Only the increment clause of 19 is used. -/
public theorem QS.ClockCurveExclusion.proof : QS.ClockCurveExclusion := by
  intro d J hr hc s hs rows ha hk
  obtain ⟨u⟩ := QS.ClockCurve.reduce QS.ActiveClockField.proof hr hc hs rows ha hk
  exact u.exclude (QS.PressureRows.proof.2 u.d u.J u.hr)
