module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceLemma_witness_regular : Prop :=
  ∃ k : Constants ℂ,
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      (∃ f : FunctionField ⊥, δ f ≠ 0) ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧ IsDRegular ν δ ∧
        ∃ τ : FunctionField ⊥, 0 < ν τ ∧ ν τ ≠ ⊤

end QS
