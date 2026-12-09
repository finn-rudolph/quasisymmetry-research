module

public import QS.Defs.Space
public import Mathlib.Algebra.Ring.Periodic
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Mathlib.Analysis.InnerProductSpace.Orthogonal

/-! Closed embedded C¹ curves in `E3`, given by a periodic parametrization, with the tangent line and the normal
plane at a point. Source: `lean/statements/N.md`, Closed curves; `lean/README.md`, Conventions (Curves). -/

@[expose] public section

namespace QS

/-- `γ` parametrizes a closed embedded C¹ curve, the set `Set.range γ`, with period `L`: `γ` is C¹, has the
period `L > 0`, is injective on `[0, L)`, and its derivative vanishes nowhere. -/
structure IsClosedCurve (γ : ℝ → E3) (L : ℝ) : Prop where
  period_pos : 0 < L
  periodic : Function.Periodic γ L
  contDiff : ContDiff ℝ 1 γ
  injOn : Set.InjOn γ (Set.Ico 0 L)
  deriv_ne_zero : ∀ t, deriv γ t ≠ 0

/-- The tangent line of the curve at its point `γ t`: the line spanned by the velocity `γ'(t)`. -/
noncomputable def tangentLine (γ : ℝ → E3) (t : ℝ) : Submodule ℝ E3 := Submodule.span ℝ {deriv γ t}

/-- The normal plane of the curve at its point `γ t`: the orthogonal complement of the tangent line. -/
noncomputable def normalPlane (γ : ℝ → E3) (t : ℝ) : Submodule ℝ E3 := (tangentLine γ t)ᗮ

end QS
