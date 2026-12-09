module

public import QS.X90.Defs.Curves
public import Mathlib.Analysis.Calculus.VectorField

@[expose] public section

open scoped ContDiff

namespace QS.X90

/-- The common hypotheses of the curl and bracket witnesses for M156 §0, (eq:pair).
Both fields have zero divergence on the open neighbourhood. The bound `1 ≤ k` ensures
that their first derivatives exist there. -/
structure SolenoidalAxisPair (k : WithTop ℕ∞) (Γ : ClosedCurve) (U : Set E3)
    (B u : E3 → E3) : Prop where
  one_le_k : 1 ≤ k
  isOpen : IsOpen U
  contains : Set.range Γ.γ ⊆ U
  contDiffB : ContDiffOn ℝ k B U
  contDiffU : ContDiffOn ℝ 1 u U
  divB : ∀ p ∈ U, div B p = 0
  divU : ∀ p ∈ U, div u p = 0
  normalized : ∀ p ∈ U, inner ℝ (u p) (B p) = 1
  nonzero : ∀ t, B (Γ.γ t) ≠ 0
  tangent : ∀ t, B (Γ.γ t) ∈ Γ.tangentLine t
  parallel : ∀ t, ∃ a : ℝ, u (Γ.γ t) = a • B (Γ.γ t)

/-- M156 §0, (eq:pair), omitting the curl equation, with `B` of class Cᵏ for `1 ≤ k`
and `u` of class C¹. -/
structure PairAlongExceptCurl (k : WithTop ℕ∞) (Γ : ClosedCurve) (U : Set E3)
    (B u : E3 → E3) : Prop extends SolenoidalAxisPair k Γ U B u where
  commute : ∀ p ∈ U, VectorField.lieBracket ℝ u B p = 0

/-- M156 §0, (eq:pair), omitting the bracket equation, with `B` of class Cᵏ for `1 ≤ k`
and `u` of class C¹. -/
structure PairAlongExceptBracket (k : WithTop ℕ∞) (Γ : ClosedCurve) (U : Set E3)
    (B u : E3 → E3) : Prop extends SolenoidalAxisPair k Γ U B u where
  curlB : ∀ p ∈ U, curl B p = 0

/-- A pair along a closed curve, as in `swarm/M156/composition.tex` §0, (eq:pair),
with `B` of class Cᵏ for `1 ≤ k` and `u` of class C¹ on the open neighbourhood. -/
structure PairAlong (k : WithTop ℕ∞) (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3) : Prop
    extends PairAlongExceptCurl k Γ U B u, PairAlongExceptBracket k Γ U B u

/-- The bilinear form β at `p` from “Ellipticity without ψ” in M156, §0. -/
noncomputable def beta (B u : E3 → E3) (p v w : E3) : ℝ :=
  inner ℝ (fderiv ℝ (fun x => cross (B x) (u x)) p v) w

/-- The transverse form at `Γ.γ t` is positive definite or negative definite
(`swarm/M156/composition.tex` §0). -/
def EllipticAt (Γ : ClosedCurve) (B u : E3 → E3) (t : ℝ) : Prop :=
  (∀ v ∈ Γ.normalPlane t, v ≠ 0 → 0 < beta B u (Γ.γ t) v v) ∨
  (∀ v ∈ Γ.normalPlane t, v ≠ 0 → beta B u (Γ.γ t) v v < 0)

end QS.X90
