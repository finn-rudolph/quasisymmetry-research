module

public import QS.Defs.Space
public import Mathlib.Algebra.Ring.Periodic
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Mathlib.Analysis.InnerProductSpace.Orthogonal

@[expose] public section

namespace QS

structure IsClosedCurve (γ : ℝ → E3) (L : ℝ) : Prop where
  period_pos : 0 < L
  periodic : Function.Periodic γ L
  contDiff : ContDiff ℝ 1 γ
  injOn : Set.InjOn γ (Set.Ico 0 L)
  deriv_ne_zero : ∀ t, deriv γ t ≠ 0

noncomputable def tangentLine (γ : ℝ → E3) (t : ℝ) : Submodule ℝ E3 := Submodule.span ℝ {deriv γ t}

noncomputable def normalPlane (γ : ℝ → E3) (t : ℝ) : Submodule ℝ E3 := (tangentLine γ t)ᗮ

end QS
