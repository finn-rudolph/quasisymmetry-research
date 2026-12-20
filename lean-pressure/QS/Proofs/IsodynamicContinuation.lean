module

public import QS.Statements.IsodynamicContinuation
import QS.Proofs.IsodynamicContinuation_of
import QS.Proofs.JointBoozerAtlas
import QS.Proofs.FamilyTranslation
import QS.Proofs.RotationIsTranslation
import QS.Proofs.SymmetryOfMatch
import QS.Proofs.VaryingFrontier
import QS.Proofs.FiniteOrderFrontier
import QS.Proofs.FlatFrontier

/-! B4 (`statements/IsodynamicContinuation.md`), lane M304: B4.2 applied to the proofs of
its seven premises 01, B4.1a, B4.1b, B4.1c, B4.3, B4.4 and B4.5. -/

public theorem QS.IsodynamicContinuation.proof : QS.IsodynamicContinuation :=
  QS.IsodynamicContinuation_of.proof
    ⟨QS.JointBoozerAtlas.proof, QS.FamilyTranslation.proof, QS.RotationIsTranslation.proof,
      QS.SymmetryOfMatch.proof, QS.VaryingFrontier.proof, QS.FiniteOrderFrontier.proof,
      QS.FlatFrontier.proof⟩
