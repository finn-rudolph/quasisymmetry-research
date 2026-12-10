module

public import QS.Statements.TCore
import QS.Proofs.TCoreOfParts
import QS.Proofs.TConstCurv
import QS.Proofs.ThreefoldDimension
import QS.Proofs.ThreefoldDominance
import QS.Proofs.NineRowsGenericFibre
import QS.Proofs.NoSurface

namespace QS

public theorem TCore.proof : TCore :=
  TCoreOfParts.proof TConstCurv.proof ThreefoldDimension.proof ThreefoldDominance.proof
    NineRowsGenericFibre.proof NoSurface.proof

end QS
