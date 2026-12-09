module

public import QS.X90.Defs.Pairs

@[expose] public section

open scoped ContDiff

namespace QS.X90

/-- Witness for ellipticity in `swarm/M156/composition.tex` §0, Corollary 2 (graph 2f15dd88).
Keeping all pair hypotheses except curl-free `B`, the form on the normal plane can be definite. -/
def N_witness_elliptic : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3) (t : ℝ),
    PairAlongExceptCurl ∞ Γ U B u ∧ curl B (Γ.γ t) ≠ 0 ∧ EllipticAt Γ B u t

end QS.X90
