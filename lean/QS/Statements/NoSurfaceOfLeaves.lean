module

public import QS.Statements.TConstCurv
public import QS.Statements.NoSurfaceAlgCentre
public import QS.Statements.PlaceShiftTX
public import QS.Statements.RegularSlope
public import QS.Statements.RegularBoundedCentre
public import QS.Statements.RegularSubwall
public import QS.Statements.RegularWallMoving
public import QS.Statements.NoTransversalTX
public import QS.Statements.NoLogPoleTX
public import QS.Statements.NoSurface

@[expose] public section

namespace QS

/-- `swarm/M176/K4_sheet.md` §2.10, the (P3) case split; cf. `QS.TCurveOfLeaves`.
Constant curvature, the algebraic-centre exclusion and the three branches of the generic
(t,x)-place exclusion imply (P3). -/
def NoSurfaceOfLeaves : Prop :=
  TConstCurv → NoSurfaceAlgCentre → PlaceShiftTX → RegularSlope → RegularBoundedCentre →
    RegularSubwall → RegularWallMoving → NoTransversalTX → NoLogPoleTX → NoSurface

end QS
