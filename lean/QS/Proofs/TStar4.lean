module

public import QS.Statements.TStar4
import QS.Proofs.TStar4OfParts
import QS.Proofs.TCore
import QS.Proofs.TCurve
import QS.Proofs.TConstCurv

public theorem QS.TStar4.proof : QS.TStar4 :=
  QS.TStar4OfParts.proof QS.TCore.proof QS.TCurve.proof QS.TConstCurv.proof
