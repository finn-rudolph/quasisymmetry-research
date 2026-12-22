module

public import QS.Statements.Rigidity
import QS.Proofs.RigidityAssembly
import QS.Proofs.AngularRigidity
import QS.Proofs.FillingBand
import QS.Proofs.InnerVariation
import QS.Proofs.InnerFilling
import QS.Proofs.IsodynamicContinuation
import QS.Proofs.QuasisymmetricMarking

/-! Proof of `QS.Rigidity` (`statements/Rigidity.md`). The assembly
`QS.Rigidity_of` takes 41 and the bridges B1–B5 as hypotheses.
This module supplies all six proofs. -/

public theorem QS.Rigidity.proof : QS.Rigidity :=
  QS.Rigidity_of QS.AngularRigidity.proof QS.FillingBand.proof QS.InnerVariation.proof
    QS.InnerFilling.proof QS.IsodynamicContinuation.proof QS.QuasisymmetricMarking.proof
