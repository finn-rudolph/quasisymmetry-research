module

public import QS.Statements.AngularRigidity
import QS.Proofs.AngularAssembly
import QS.Proofs.RegularAngularAction
import QS.Proofs.CoreActionExtension
import QS.Proofs.PrimitiveRanks
import QS.Proofs.ZeroHessianCircle
import QS.Proofs.RankOneCircle
import QS.Proofs.DefiniteCircle
import QS.Proofs.CircleRotation
import QS.Proofs.PropagateRotation

/-! 41 from the proofs of 02, 05, 06, 11, 16, 30, 40 and 35, through
`angularRigidity_of_parts` (`QS/Proofs/AngularAssembly.lean`). -/

public theorem QS.AngularRigidity.proof : QS.AngularRigidity :=
  QS.angularRigidity_of_parts QS.RegularAngularAction.proof QS.CoreActionExtension.proof
    QS.PrimitiveRanks.proof QS.ZeroHessianCircle.proof QS.RankOneCircle.proof
    QS.DefiniteCircle.proof QS.CircleRotation.proof QS.PropagateRotation.proof
