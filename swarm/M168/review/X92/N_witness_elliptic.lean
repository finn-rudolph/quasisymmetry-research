module

public import QS.X92.Pairs

@[expose] public section

namespace QS.X92

open scoped ContDiff

/-- X92 brief, ellipticity witness for (N) [2f15dd88]. With the curl equation dropped,
commuting fields satisfying the other pair conditions can be elliptic at a point. -/
def N_witness_elliptic : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), PairConditions ∞ Γ U B u ∧
    (∀ x ∈ U, VectorField.lieBracket ℝ u B x = 0) ∧
    (∃ x ∈ U, E3.curl B x ≠ 0) ∧ ∃ t : ℝ, EllipticAt Γ B u t

end QS.X92
