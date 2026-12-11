module

public import QS.Statements.RegularSlope
import QS.Proofs.SupercriticalFaces

namespace QS

open TStar

public theorem RegularSlope.proof : RegularSlope := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  refine ⟨p.x_bounded,?_,fun hx => RegularChartPoint.half_bound p hd hx⟩
  change 0 ≤ ν (p.point (coord .t * spin k))
  rw [map_mul]
  exact p.tz_bounded hd p.x_bounded

end QS
