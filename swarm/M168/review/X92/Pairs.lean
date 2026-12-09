module

public import QS.X92.Curves

@[expose] public section

namespace QS.X92

open scoped ContDiff

/-- The common hypotheses of the three witnesses in X92's brief, from M156 §0, (eq:pair).
The curl and commutation equations are supplied separately in `IsPair`. -/
structure PairConditions (k : ℕ∞ω) (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3) : Prop where
  one_le : 1 ≤ k
  isOpen : IsOpen U
  contains : Set.range Γ.point ⊆ U
  fieldRegular : ContDiffOn ℝ k B U
  witnessRegular : ContDiffOn ℝ 1 u U
  divB : ∀ x ∈ U, E3.div B x = 0
  divU : ∀ x ∈ U, E3.div u x = 0
  normalized : ∀ x ∈ U, inner ℝ (u x) (B x) = 1
  nonzero : ∀ t, B (Γ.point t) ≠ 0
  tangent : ∀ t, B (Γ.point t) ∈ Γ.tangentLine t
  parallel : ∀ t, ∃ c : ℝ, u (Γ.point t) = c • B (Γ.point t)

/-- A Cᵏ pair along Γ, as in M156 §0, (eq:pair), with k ≥ 1. -/
structure IsPair (k : ℕ∞ω) (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3) : Prop
    extends PairConditions k Γ U B u where
  curlB : ∀ x ∈ U, E3.curl B x = 0
  commute : ∀ x ∈ U, VectorField.lieBracket ℝ u B x = 0

/-- M156 §0, “Ellipticity without ψ”. Pair the derivative of B × u in v with w. -/
noncomputable def axisBeta (B u : E3 → E3) (p v w : E3) : ℝ :=
  inner ℝ (fderiv ℝ (fun x ↦ E3.cross (B x) (u x)) p v) w

/-- The restriction of β to the normal plane at Γ(t) is positive or negative definite. -/
def EllipticAt (Γ : ClosedCurve) (B u : E3 → E3) (t : ℝ) : Prop :=
  (∀ v ∈ Γ.normalPlane t, v ≠ 0 → 0 < axisBeta B u (Γ.point t) v v) ∨
  (∀ v ∈ Γ.normalPlane t, v ≠ 0 → axisBeta B u (Γ.point t) v v < 0)

end QS.X92
