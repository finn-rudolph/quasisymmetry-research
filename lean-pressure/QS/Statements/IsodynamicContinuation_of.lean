module

public import QS.Statements.JointBoozerAtlas
public import QS.Statements.FamilyTranslation
public import QS.Statements.RotationIsTranslation
public import QS.Statements.SymmetryOfMatch
public import QS.Statements.VaryingFrontier
public import QS.Statements.FiniteOrderFrontier
public import QS.Statements.FlatFrontier
public import QS.Statements.IsodynamicContinuation

@[expose] public section

namespace QS

/-- B4.2, M280 split §3 and proofs/B4.2, X186 §1 [cb833b77].
The atlas, translation results and three local continuations give B4. -/
def IsodynamicContinuation_of : Prop :=
  JointBoozerAtlas ∧ FamilyTranslation ∧ RotationIsTranslation ∧ SymmetryOfMatch ∧
    VaryingFrontier ∧ FiniteOrderFrontier ∧ FlatFrontier →
      IsodynamicContinuation

end QS
