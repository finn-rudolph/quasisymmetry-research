module

public import QS.X92.Pairs

@[expose] public section

namespace QS.X92

open scoped ContDiff

/-- X92 brief, pair witness for (N) [2f15dd88]. A smooth-B pair exists along a closed curve. -/
def N_witness_pair : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), IsPair ∞ Γ U B u

end QS.X92
