module

public import QS.Defs.PressureArc
public import Mathlib.Analysis.Analytic.Basic
public import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
public import Mathlib.RingTheory.Algebraic.Defs
public import Mathlib.RingTheory.LaurentSeries

@[expose] public section

namespace QS

noncomputable section

namespace Pressure

def IsTrigOn (f : ℝ → ℝ) (J : Set ℝ) : Prop :=
  ∃ (ω : ℝ) (M : ℕ) (c : ℝ) (A B : ℕ → ℝ), ω ≠ 0 ∧
    ∀ l ∈ J, f l = c + ∑ m ∈ Finset.Icc 1 M,
      (A m * Real.cos ((m : ℝ) * ω * l) + B m * Real.sin ((m : ℝ) * ω * l))

def taylorAt (f : ℝ → ℝ) (s : ℝ) : LaurentSeries ℂ :=
  (PowerSeries.mk fun j => ((iteratedDeriv j f s / j.factorial : ℝ) : ℂ) : PowerSeries ℂ)

end Pressure

namespace PressureData

def AnalyticOn (d : PressureData) (J : Set ℝ) : Prop :=
  AnalyticOnNhd ℝ d.k J ∧ AnalyticOnNhd ℝ d.τ J ∧ AnalyticOnNhd ℝ d.σ J

def lowerGerm (d : PressureData) (s : ℝ) (i : Fin 8) : LaurentSeries ℂ :=
  Pressure.taylorAt
    (![d.k, d.σ, d.pD, d.Yc, deriv d.pD, deriv d.Yc, deriv (deriv d.pD), deriv (deriv d.Yc)] i) s

def LowerAlgebraicAt (d : PressureData) (s : ℝ) : Prop :=
  ∀ i : Fin 8,
    IsAlgebraic (IntermediateField.adjoin ℂ {Pressure.taylorAt d.k s}) (d.lowerGerm s i)

end PressureData

end

end QS
