module

public import QS.Statements.CircleRotation
import QS.Proofs.CircleTubeMain
import QS.Proofs.PrimitiveRanks
import QS.Proofs.ClosedFrenetCircle
import QS.Proofs.ResonantAzimuthal
import QS.Proofs.NonzeroPairingJoin
import QS.Proofs.FormalRotation
import QS.Proofs.BinormalTraceRotation
import QS.Proofs.BinormalKernelRotation
import QS.Proofs.ZeroHessianRotation

/-! 40 (lane M241): `circleRotation_of_inputs` in `CircleTubeMain` applied to the proof terms
of 06, 08, 32, 33, 36, 37, 38 and 39. -/

public theorem QS.CircleRotation.proof : QS.CircleRotation :=
  QS.circleRotation_of_inputs QS.PrimitiveRanks.proof QS.ClosedFrenetCircle.proof
    QS.ResonantAzimuthal.proof QS.NonzeroPairingJoin.proof QS.FormalRotation.proof
    QS.BinormalTraceRotation.proof QS.BinormalKernelRotation.proof QS.ZeroHessianRotation.proof
