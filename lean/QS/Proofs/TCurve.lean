module

public import QS.Statements.TCurve
import QS.Proofs.TCurveOfLeaves
import QS.Proofs.CurvePoleCells
import QS.Proofs.CurveNoPoleI
import QS.Proofs.CurveNoPoleII
import QS.Proofs.CurveNoPoleIII

public theorem QS.TCurve.proof : QS.TCurve :=
  QS.TCurveOfLeaves.proof QS.CurvePoleCells.proof QS.CurveNoPoleI.proof
    QS.CurveNoPoleII.proof QS.CurveNoPoleIII.proof
