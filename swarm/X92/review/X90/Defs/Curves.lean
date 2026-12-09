module

public import QS.X90.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Mathlib.Analysis.InnerProductSpace.Orthogonal
public import Mathlib.Algebra.Ring.Periodic

@[expose] public section

namespace QS.X90

/-- An embedded closed C¹ curve, presented by one regular periodic parametrization.
Source: `swarm/M156/composition.tex` §0 and the curve convention in `lean/README.md`. -/
structure ClosedCurve where
  γ : ℝ → E3
  period : ℝ
  period_pos : 0 < period
  periodic : Function.Periodic γ period
  contDiff : ContDiff ℝ 1 γ
  injOn : Set.InjOn γ (Set.Ico 0 period)
  regular : ∀ t, deriv γ t ≠ 0

/-- The tangent line at the point with parameter `t`. -/
noncomputable def ClosedCurve.tangentLine (Γ : ClosedCurve) (t : ℝ) : Submodule ℝ E3 :=
  Submodule.span ℝ {deriv Γ.γ t}

/-- The Euclidean normal plane at the point with parameter `t`. -/
noncomputable def ClosedCurve.normalPlane (Γ : ClosedCurve) (t : ℝ) : Submodule ℝ E3 :=
  (Γ.tangentLine t)ᗮ

end QS.X90
