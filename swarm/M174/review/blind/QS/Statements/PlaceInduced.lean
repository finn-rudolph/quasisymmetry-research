module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceInduced : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F'],
      ∃! δ : Derivation ℂ F' F', IsInduced k I δ

end QS
