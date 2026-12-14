module

public import QS.Defs.Space
public import Mathlib.Algebra.Ring.Periodic
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Gradient.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! Joint angles on one regular leaf and a primitive phase of the strength.
See `statements/AngularRigidity.md` and X162/geometry §1, graph [5a3f3149]. -/

@[expose] public section

namespace QS

/-- Two lifts of the same angle, in radians. -/
def SameAngle (u v : ℝ) : Prop :=
  ∃ k : ℤ, u - v = (k : ℝ) * (2 * Real.pi)

/-- Constant coefficients of the two forms in the specified direction of angle space.
The label is regular on the image. The second form contracts the leaf density with `B`. -/
def HasBoozerCoefficients (B : E3 → E3) (s : E3 → ℝ) (X : ℝ × ℝ → E3)
    (v : ℝ × ℝ) (b c : ℝ) : Prop :=
  ∀ u : ℝ × ℝ,
    let x := X u
    let w := fderiv ℝ X u v
    inner ℝ (B x) w = b ∧
      inner ℝ (gradient s x) (cross (B x) w) / ‖gradient s x‖ ^ 2 = c

/-- A lifted angular diffeomorphism of a regular level with both Boozer rows constant. -/
structure IsJointChart (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) (X : ℝ × ℝ → E3) : Prop where
  contDiff : ContDiff ℝ 1 X
  range_eq : Set.range X = S
  fibers : ∀ u v : ℝ × ℝ, X u = X v ↔ SameAngle u.1 v.1 ∧ SameAngle u.2 v.2
  immersion : ∀ u : ℝ × ℝ, Function.Injective (fderiv ℝ X u)
  coefficients : ∃ bθ bφ cθ cφ : ℝ,
    HasBoozerCoefficients B s X (1, 0) bθ cθ ∧ HasBoozerCoefficients B s X (0, 1) bφ cφ

/-- Nonconstant strength in the primitive phase `M θ - N φ` in the specified chart. -/
def HasPrimitivePhase (B : E3 → E3) (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ) : Prop :=
  Nat.Coprime M.natAbs N.natAbs ∧ Function.Periodic b (2 * Real.pi) ∧
    (∃ u v : ℝ, b u ≠ b v) ∧
    ∀ u : ℝ × ℝ, ‖B (X u)‖ = b ((M : ℝ) * u.1 - (N : ℝ) * u.2)

/-- One representation on one level. The same chart must meet both conditions. -/
def IsPrimitiveRepresentation (S : Set E3) (B : E3 → E3) (s : E3 → ℝ)
    (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ) : Prop :=
  IsJointChart S B s X ∧ HasPrimitivePhase B X M N b

end QS
