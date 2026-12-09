module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N_witness_pair : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), IsPair ∞ Γ U B u

end QS
