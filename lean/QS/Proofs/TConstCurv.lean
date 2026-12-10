module

public import QS.Statements.TConstCurv
import QS.Proofs.TConstCurvOfLeaves
import QS.Proofs.ConstCurvAlgebraic
import QS.Proofs.ConstCurvNoPole

public theorem QS.TConstCurv.proof : QS.TConstCurv :=
  QS.TConstCurvOfLeaves.proof QS.ConstCurvAlgebraic.proof QS.ConstCurvNoPole.proof
