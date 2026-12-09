module

public import QS.Defs.Space
public import Mathlib.Analysis.InnerProductSpace.Orthogonal
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Mathlib.Algebra.Ring.Periodic

@[expose] public section

namespace QS

structure ClosedCurve where
  point : ℝ → E3
  period : ℝ
  period_pos : 0 < period
  periodic : Function.Periodic point period
  embedded : Set.InjOn point (Set.Ico 0 period)
  contDiff : ContDiff ℝ 1 point
  regular : ∀ t, deriv point t ≠ 0

noncomputable def ClosedCurve.tangentLine (Γ : ClosedCurve) (t : ℝ) : Submodule ℝ E3 :=
  Submodule.span ℝ {deriv Γ.point t}

noncomputable def ClosedCurve.normalPlane (Γ : ClosedCurve) (t : ℝ) : Submodule ℝ E3 :=
  (Γ.tangentLine t).orthogonal

end QS
