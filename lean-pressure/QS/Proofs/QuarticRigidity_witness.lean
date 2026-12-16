module

public import QS.Statements.QuarticRigidity_witness
import QS.Proofs.QuarticExampleHelix
import QS.Proofs.QuarticExampleMoving
import QS.Proofs.QuarticExampleModes

namespace QS

open QuarticExample

/-- At P6 the helix keeps torsion and shear. At P5 a moving conic can
carry both quartics because their first contributions are at P6. -/
public theorem QuarticRigidity_witness.proof : QuarticRigidity_witness := by
  constructor
  · obtain ⟨d, h, _, hp, h6, _, hn, hi, hpp, hj, he⟩ := helical
    exact ⟨d, h, hp, h6, hn, hi, hpp, hj, he⟩
  · obtain ⟨d, _, _, h, hm, hp, h5, _, _, _, _, hj⟩ := fullSpeed
    exact ⟨activate d, activate_regular h, activate_particular (fun j m hj => hp j m (by omega)),
      activate_P5 h5, hm, hj, activate_unit d⟩

end QS
