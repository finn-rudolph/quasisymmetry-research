module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceLemma_witness_transversal : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧
        ∃ s : ℤ, IsTransversal ν δ s

end QS
