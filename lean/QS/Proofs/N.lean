module

public import QS.Statements.N
import QS.Proofs.NOfInputs
import QS.Proofs.Level2
import QS.Proofs.Bridge
import QS.Proofs.QZero
import QS.Proofs.TStar4

public theorem QS.N.proof : QS.N :=
  QS.NOfInputs.proof QS.Level2.proof QS.Bridge.proof QS.QZero.proof QS.TStar4.proof
