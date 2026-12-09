module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N_witness_elliptic_vacuum : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3),
    IsClosedCurve γ L ∧
    IsOpen N ∧ Set.range γ ⊆ N ∧
    ContDiffOn ℝ ∞ B N ∧ ContDiffOn ℝ 1 u N ∧
    (∀ x ∈ N, curl B x = 0) ∧
    (∀ x ∈ N, divergence B x = 0) ∧
    (∀ x ∈ N, divergence u x = 0) ∧
    (∀ x ∈ N, inner ℝ (u x) (B x) = 1) ∧
    (∀ t, B (γ t) ≠ 0) ∧
    (∀ t, B (γ t) ∈ tangentLine γ t) ∧
    (∀ t, u (γ t) ∈ Submodule.span ℝ {B (γ t)}) ∧
    (∃ x ∈ N, VectorField.lieBracket ℝ u B x ≠ 0) ∧
    ∃ t, IsEllipticAt γ B u t

end QS
