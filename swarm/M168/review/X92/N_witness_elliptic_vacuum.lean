module

public import QS.X92.Pairs

@[expose] public section

namespace QS.X92

open scoped ContDiff

/-- X92 brief, elliptic vacuum witness for (N) [2f15dd88]. With commutation dropped,
a smooth vacuum field satisfies the other pair conditions and is elliptic at a point. -/
def N_witness_elliptic_vacuum : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), PairConditions ∞ Γ U B u ∧
    (∀ x ∈ U, E3.curl B x = 0) ∧
    (∃ x ∈ U, VectorField.lieBracket ℝ u B x ≠ 0) ∧ ∃ t : ℝ, EllipticAt Γ B u t

end QS.X92
