module

public import QS.Statements.ForceFreeProfile
import QS.Proofs.AngularRigidity
import QS.Proofs.ProfileForceFreeAssembly

/-! Companion 43, lane M239. The proof is the implication
`ProfileForceFree.ForceFreeProfile_of_angularRigidity : AngularRigidity → ForceFreeProfile`
(`QS/Proofs/ProfileForceFreeAssembly.lean`) applied to `QS.AngularRigidity.proof`. Its only
dependency on 41 is the rotation symmetry about a unit axis; no resonance result is used.
The import of 41's proof is one-directional: neither 41's proof file nor the helpers
`ProfileForceFree*` import this file. -/

public theorem QS.ForceFreeProfile.proof : QS.ForceFreeProfile :=
  QS.ProfileForceFree.ForceFreeProfile_of_angularRigidity QS.AngularRigidity.proof
