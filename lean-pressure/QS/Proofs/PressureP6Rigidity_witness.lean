module

public import QS.Statements.PressureP6Rigidity_witness
import QS.Proofs.ClockCurveExclusion_witness
import QS.Proofs.QuarticExampleHelix

public theorem QS.PressureP6Rigidity_witness.proof : QS.PressureP6Rigidity_witness := by
  obtain ⟨e, he, hc, _, h6, data⟩ := QS.QuarticExample.helical
  obtain ⟨d, hr, hd, _, hm, h5, hn, hw, hp, hp2, modes⟩ := QS.ClockCurveExclusion_witness.proof
  exact ⟨⟨e, he, hc, h6, data⟩,
    ⟨d, hr, hd, h5, hm, hn, hw, hp, hp2, fun l => (modes l).2⟩⟩
