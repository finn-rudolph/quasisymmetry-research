module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceLemma_witness : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧ Moving k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      (∃ f : FunctionField ⊥, δ f ≠ 0) ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧
        0 < ν (toFF ⊥ (coord .t)) ∧ ∃ s : ℤ, HasShift ν δ s

end QS
