module

public import QS.Statements.CubicFirstExclusion_witness
import QS.Proofs.QuarticExampleHelix
import QS.Proofs.CubicExample
import QS.Proofs.CubicExampleRows

namespace QS

open CubicExample

/-- The particular helix reaches P6. The half-speed conic carries one
cubic through P5 and all four unit pairs simultaneously through P4. -/
public theorem CubicFirstExclusion_witness.proof : CubicFirstExclusion_witness := by
  constructor
  · obtain ⟨d, h, hc, hp, h6, _, hn, _, _, hj, he⟩ := QuarticExample.helical
    exact ⟨d, h, hc, hp, h6, hn, hj, he⟩
  obtain ⟨d,h⟩ := halfSpeed inverse rows
  exact ⟨⟨d, h.regular, h.compatible, h.analytic, h.moves, h.particular, h.p5, h.positive,
      h.speed, h.pressure, h.active, h.absent, h.residual, h.varies⟩,
    ⟨allLate d, late_regular h.regular, h.lateCompatible, h.moves, late_particular h.particular,
      late_P4 h.p5.1, h.speed, late_unit d⟩⟩

end QS
