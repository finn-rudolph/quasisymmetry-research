module

public import QS.Statements.QZero
import QS.Proofs.QZeroOfHierarchy
import QS.Proofs.ProfileRelation
import QS.Proofs.LevelTwo
import QS.Proofs.Hierarchy
import QS.Proofs.QZeroJets

public theorem QS.QZero.proof : QS.QZero :=
  QS.QZeroOfHierarchy.proof QS.ProfileRelation.proof QS.LevelTwo.proof
    QS.Hierarchy.proof QS.QZeroJets.proof
