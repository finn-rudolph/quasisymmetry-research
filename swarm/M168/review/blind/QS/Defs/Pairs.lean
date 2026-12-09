module

public import QS.Defs.Curves
public import Mathlib.Analysis.Calculus.VectorField

@[expose] public section

namespace QS

open scoped ContDiff

structure IsPair (k : WithTop ℕ∞) (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3) : Prop where
  one_le : 1 ≤ k
  isOpen : IsOpen N
  curve_subset : Set.range γ ⊆ N
  contDiffOn_B : ContDiffOn ℝ k B N
  contDiffOn_u : ContDiffOn ℝ 1 u N
  curl_B : ∀ x ∈ N, curl B x = 0
  div_B : ∀ x ∈ N, divergence B x = 0
  div_u : ∀ x ∈ N, divergence u x = 0
  bracket : ∀ x ∈ N, VectorField.lieBracket ℝ u B x = 0
  inner_eq_one : ∀ x ∈ N, inner ℝ (u x) (B x) = 1
  B_ne_zero : ∀ t, B (γ t) ≠ 0
  B_tangent : ∀ t, B (γ t) ∈ tangentLine γ t
  u_parallel : ∀ t, u (γ t) ∈ Submodule.span ℝ {B (γ t)}

noncomputable def beta (B u : E3 → E3) (p v w : E3) : ℝ :=
  inner ℝ (fderiv ℝ (fun x => cross (B x) (u x)) p v) w

def IsEllipticAt (γ : ℝ → E3) (B u : E3 → E3) (t : ℝ) : Prop :=
  (∀ v ∈ normalPlane γ t, v ≠ 0 → 0 < beta B u (γ t) v v) ∨
    (∀ v ∈ normalPlane γ t, v ≠ 0 → beta B u (γ t) v v < 0)

end QS
