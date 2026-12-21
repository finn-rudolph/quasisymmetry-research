module

public import QS.Statements.Rigidity
import QS.Proofs.RigidityAssembly
import QS.Proofs.AngularRigidity
import QS.Proofs.FillingBand
import QS.Proofs.InnerVariation
import QS.Proofs.InnerFilling
import QS.Proofs.IsodynamicContinuation
import QS.Proofs.QuasisymmetricMarking

/-! Companion 45, `statements/Rigidity.md`, lane M282. `Rigidity_of`
(`QS.Proofs.RigidityAssembly`) derives 45 from 41 and the bridges B1–B5 with these six as
explicit antecedents. This module applies it to their proof terms. It is the only module of
45 that imports the proof of 41: build it from the verified cache on the cluster. -/

public theorem QS.Rigidity.proof : QS.Rigidity :=
  QS.Rigidity_of QS.AngularRigidity.proof QS.FillingBand.proof QS.InnerVariation.proof
    QS.InnerFilling.proof QS.IsodynamicContinuation.proof QS.QuasisymmetricMarking.proof
