module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Gradient.Basic

/-! Smooth scalar-pressure MHD and the conditional profile conclusion.
See `statements/AngularRigidity.md` and `statements/ForceFreeProfile.md`. -/

@[expose] public section

namespace QS

open scoped ContDiff

/-- A nowhere-zero solenoidal magnetic field with scalar pressure in force balance. -/
structure IsEquilibrium (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) : Prop where
  isOpen : IsOpen U
  field_smooth : ContDiffOn ℝ ∞ B U
  pressure_smooth : ContDiffOn ℝ ∞ p U
  nonzero : ∀ x ∈ U, B x ≠ 0
  solenoidal : ∀ x ∈ U, divergence B x = 0
  balance : ∀ x ∈ U, cross (curl B x) (B x) = gradient p x

/-- Any force-free multiplier on `U` is a smooth function of the given label off `Γ`. -/
def ForceFreeProfileOn (U Γ : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ) : Prop :=
  ∀ μ : E3 → ℝ, (∀ x ∈ U, curl B x = μ x • B x) →
    ∃ L : ℝ → ℝ, ContDiffOn ℝ ∞ L I ∧ ∀ x ∈ U \ Γ, μ x = L (s x)

end QS
