module

public import QS.Defs.Curves
public import Mathlib.Analysis.Calculus.VectorField

/-! The pairs `(B, u)` of (N) along a closed curve, and the ellipticity of the curve at one of its points.
Source: `swarm/M156/composition.tex` §0, (eq:pair) and "Ellipticity without ψ"; `lean/statements/N.md`, Pairs
and Ellipticity. -/

@[expose] public section

namespace QS

open scoped ContDiff

/-- A C^k pair along the curve `γ`: an open set `N` containing the curve and vector fields `B`, `u` with `B` of
class C^k (`1 ≤ k`) and `u` of class C¹ on `N`, such that on `N`
`curl B = 0`, `div B = 0`, `div u = 0`, `[u, B] = 0` and `u · B = 1`,
and at every point of the curve `B ≠ 0`, `B` is tangent to the curve and `u` is a multiple of `B`.
Only the values of `B` and `u` on `N` enter. -/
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

/-- The bilinear form `β_p(v, w) = ⟨D(B × u)(p) v, w⟩` of the fields `B`, `u` at the point `p`. -/
noncomputable def beta (B u : E3 → E3) (p v w : E3) : ℝ :=
  inner ℝ (fderiv ℝ (fun x => cross (B x) (u x)) p v) w

/-- The curve `γ` is elliptic at its point `γ t`, for the fields `B`, `u`: the form `β` at `γ t` is definite on
the normal plane, that is, positive on all its nonzero vectors or negative on all of them. -/
def IsEllipticAt (γ : ℝ → E3) (B u : E3 → E3) (t : ℝ) : Prop :=
  (∀ v ∈ normalPlane γ t, v ≠ 0 → 0 < beta B u (γ t) v v) ∨
    (∀ v ∈ normalPlane γ t, v ≠ 0 → beta B u (γ t) v v < 0)

end QS
