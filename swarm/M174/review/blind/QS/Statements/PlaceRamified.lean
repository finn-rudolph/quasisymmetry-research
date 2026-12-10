module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceRamified : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ δ₀ : Derivation ℂ (FunctionField I) (FunctionField I), IsInduced k I δ₀ →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
      ∀ ν' : AddValuation F' (WithTop ℤ), IsPlace ν' →
      ∀ e : ℕ, LiesOver ν' ν e →
        (∀ s : ℤ, (HasShift ν δ₀ s → HasShift ν' δ ((e : ℤ) * s)) ∧
          (IsExactShift ν δ₀ s → IsExactShift ν' δ ((e : ℤ) * s)) ∧
          (IsTransversal ν δ₀ s → IsTransversal ν' δ ((e : ℤ) * s))) ∧
        (IsDRegular ν δ₀ → IsDRegular ν' δ)

end QS
