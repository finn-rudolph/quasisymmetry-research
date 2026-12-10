module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceShift : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
        (∃ s : ℤ, HasShift ν δ s) ∧
        ((∃ f : F', δ f ≠ 0) → ∃ s : ℤ, IsExactShift ν δ s ∧
          (IsTransversal ν δ s ∨ ∃ g : F', ν g = 0 ∧ ν (δ g) = (s : WithTop ℤ))) ∧
        (IsDRegular ν δ ↔ HasShift ν δ 0)

end QS
