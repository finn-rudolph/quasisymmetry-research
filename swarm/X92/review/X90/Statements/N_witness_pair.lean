module

public import QS.X90.Defs.Pairs

@[expose] public section

open scoped ContDiff

namespace QS.X90

/-- Witness for (eq:pair) in `swarm/M156/composition.tex` §0, Corollary 2 (graph 2f15dd88).
There exist fields satisfying all pair hypotheses along a closed embedded C¹ curve. -/
def N_witness_pair : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), PairAlong ∞ Γ U B u

end QS.X90
