module

public import QS.Statements.ParticularConics_witness
import QS.Proofs.QuarticExampleMoving
import QS.Proofs.HalfSpeedExample

namespace QS

/-- Both examples are defined on the whole line and include the turn at zero. -/
public theorem ParticularConics_witness.proof : ParticularConics_witness := by
  constructor
  · obtain ⟨d, A, w, hr, hm, hp, h5, hc, hn, hpp, hpp2, _⟩ := QuarticExample.fullSpeed
    exact ⟨d, A, w, hr, hm, fun j m hj => hp j m (by omega), h5, hc, hn, hpp, hpp2.ne⟩
  · obtain ⟨d, A, w, hr, _, hm, hp, h5, hc, hn, hg⟩ := HalfSpeedExample.halfSpeed
    exact ⟨d, A, w, hr, hm, hp, h5, hc, hn, hg⟩

end QS
