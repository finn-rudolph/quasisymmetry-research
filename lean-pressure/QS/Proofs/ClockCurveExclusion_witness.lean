module

public import QS.Statements.ClockCurveExclusion_witness
import QS.Proofs.ClockQuadraticExample

public theorem QS.ClockCurveExclusion_witness.proof : QS.ClockCurveExclusion_witness := by
  obtain ⟨d, hr, hc, ha, hm, h5, hn, hw, hp, hp2, _, h⟩ := QS.ClockQuadraticExample.moving
  exact ⟨d, hr, hc, ha, hm, h5, hn, hw, hp, hp2.ne, fun s => ⟨(h s).2.1, (h s).2.2.2⟩⟩
