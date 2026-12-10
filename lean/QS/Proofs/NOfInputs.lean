module

public import QS.Statements.NOfInputs
import QS.Proofs.NOfInputsOfTopInputs
import QS.Proofs.TopInputs

public theorem QS.NOfInputs.proof : QS.NOfInputs :=
  QS.NOfInputsOfTopInputs.proof QS.TopInputs.proof
