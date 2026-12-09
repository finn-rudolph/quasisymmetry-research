module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N_witness_pair : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3), IsClosedCurve γ L ∧ IsPair ∞ γ N B u

end QS
