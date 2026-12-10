module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceGraded : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → ∀ (s : ℤ) (z : F'), ν z = 1 →
        (HasShift ν δ s →
          ∃ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ) ∧
        (IsTransversal ν δ s ↔ HasShift ν δ s ∧
          ∃ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ ∧ dbar = 0 ∧ φ ≠ 0) ∧
        ∀ D' : F' → F', (∀ f : F', δ f = z ^ s * D' f) → IsDRegular ν D' →
          (∃ g : F', 0 ≤ ν g ∧ ν (D' g) = 0) →
          HasShift ν δ s ∧
          ∀ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ →
            dbar ≠ 0 ∧ ∀ g h : valRing ν, (h : F') = D' g → dbar (resMap ν g) = resMap ν h

end QS
