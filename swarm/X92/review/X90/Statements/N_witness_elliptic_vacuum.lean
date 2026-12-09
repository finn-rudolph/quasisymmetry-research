module

public import QS.X90.Defs.Pairs

@[expose] public section

open scoped ContDiff

namespace QS.X90

/-- Second ellipticity witness for `swarm/M156/composition.tex` §0, Corollary 2
(graph 2f15dd88), requested in `swarm/X90/RESUME_1.md`. A smooth vacuum field can have an
elliptic point when only the equation [u,B] = 0 fails somewhere in the neighbourhood. -/
def N_witness_elliptic_vacuum : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3) (t : ℝ),
    PairAlongExceptBracket ∞ Γ U B u ∧
    (∃ p ∈ U, VectorField.lieBracket ℝ u B p ≠ 0) ∧ EllipticAt Γ B u t

end QS.X90
