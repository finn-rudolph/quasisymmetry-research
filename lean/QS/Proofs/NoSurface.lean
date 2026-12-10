module

public import QS.Statements.NoSurface
import QS.Proofs.NoSurfaceOfLeaves
import QS.Proofs.TConstCurv
import QS.Proofs.NoSurfaceAlgCentre
import QS.Proofs.PlaceShiftTX
import QS.Proofs.RegularSlope
import QS.Proofs.RegularBoundedCentre
import QS.Proofs.RegularSubwall
import QS.Proofs.RegularWallMoving
import QS.Proofs.NoTransversalTX
import QS.Proofs.NoLogPoleTX

namespace QS

public theorem NoSurface.proof : NoSurface :=
  NoSurfaceOfLeaves.proof TConstCurv.proof NoSurfaceAlgCentre.proof PlaceShiftTX.proof
    RegularSlope.proof RegularBoundedCentre.proof RegularSubwall.proof RegularWallMoving.proof
    NoTransversalTX.proof NoLogPoleTX.proof

end QS
