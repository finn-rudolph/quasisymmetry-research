module

public import QS.Statements.IsodynamicContinuation_of
public import QS.Statements.IsodynamicContinuation_witness

@[expose] public section

namespace QS

def IsodynamicContinuation_of_witness : Prop :=
  (JointBoozerAtlas ∧ FamilyTranslation ∧ RotationIsTranslation ∧ SymmetryOfMatch ∧
    VaryingFrontier ∧ FiniteOrderFrontier ∧ FlatFrontier) ∧
  IsodynamicContinuation_witness

end QS
