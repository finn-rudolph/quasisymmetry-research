module

public import QS.Statements.Level2
import QS.Proofs.Level2OfLevels
import QS.Proofs.ProfileRelation
import QS.Proofs.LevelTwo

public theorem QS.Level2.proof : QS.Level2 :=
  QS.Level2OfLevels.proof QS.ProfileRelation.proof QS.LevelTwo.proof
