module

public import QS.Defs.Space
public import Mathlib.Algebra.Ring.Periodic
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Deriv.Basic

/-! Closed magnetic axes. `IsClosedCurve` is from `lean/QS/Defs/Curves.lean` at
20b5c1e. See `statements/AngularRigidity.md`, Axis and regular levels. -/

@[expose] public section

namespace QS

/-- A regular C¹ curve of positive period `L` that is injective on `[0, L)`. -/
structure IsClosedCurve (γ : ℝ → E3) (L : ℝ) : Prop where
  period_pos : 0 < L
  periodic : Function.Periodic γ L
  contDiff : ContDiff ℝ 1 γ
  injOn : Set.InjOn γ (Set.Ico 0 L)
  deriv_ne_zero : ∀ t, deriv γ t ≠ 0

/-- The axis is a single embedded closed orbit, parametrized in magnetic time. -/
def IsMagneticAxis (U Γ : Set E3) (B : E3 → E3) : Prop :=
  Γ ⊆ U ∧ ∃ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L ∧ Set.range γ = Γ ∧
    ∀ t : ℝ, deriv γ t = B (γ t)

end QS
