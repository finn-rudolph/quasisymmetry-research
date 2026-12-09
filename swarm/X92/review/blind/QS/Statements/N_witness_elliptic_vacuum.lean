module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N_witness_elliptic_vacuum : Prop :=
  ∃ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), PairConditions ∞ Γ U B u ∧
    (∀ x ∈ U, E3.curl B x = 0) ∧
    (∃ x ∈ U, VectorField.lieBracket ℝ u B x ≠ 0) ∧ ∃ t : ℝ, EllipticAt Γ B u t

end QS
