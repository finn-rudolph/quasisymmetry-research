module

public import QS.Statements.Bridge
import QS.Proofs.BridgeOfHierarchy
import QS.Proofs.ProfileRelation
import QS.Proofs.LevelTwo
import QS.Proofs.Hierarchy
import QS.Proofs.ChartIdentities

public theorem QS.Bridge.proof : QS.Bridge :=
  QS.BridgeOfHierarchy.proof QS.ProfileRelation.proof QS.LevelTwo.proof
    QS.Hierarchy.proof QS.ChartIdentities.proof
