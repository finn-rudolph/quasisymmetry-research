module

public import QS.Defs.Curves
public import Mathlib.Analysis.Complex.Basic

@[expose] public section

namespace QS

noncomputable section

def IsUnitSpeedOn (σ : ℝ → E3) (I : Set ℝ) : Prop := ∀ s ∈ I, ‖deriv σ s‖ = 1

structure IsBishopFrameOn (σ e₁ e₂ : ℝ → E3) (I : Set ℝ) : Prop where
  unitSpeed : IsUnitSpeedOn σ I
  differentiableAt_T : ∀ s ∈ I, DifferentiableAt ℝ (deriv σ) s
  norm_e₁ : ∀ s ∈ I, ‖e₁ s‖ = 1
  inner_T_e₁ : ∀ s ∈ I, inner ℝ (deriv σ s) (e₁ s) = 0
  e₂_eq : ∀ s ∈ I, e₂ s = cross (deriv σ s) (e₁ s)
  hasDerivAt_e₁ : ∀ s ∈ I, HasDerivAt e₁ (-(inner ℝ (deriv (deriv σ) s) (e₁ s)) • deriv σ s) s
  hasDerivAt_e₂ : ∀ s ∈ I, HasDerivAt e₂ (-(inner ℝ (deriv (deriv σ) s) (e₂ s)) • deriv σ s) s

def complexCurvature (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  ⟨inner ℝ (deriv (deriv σ) s) (e₁ s), inner ℝ (deriv (deriv σ) s) (e₂ s)⟩

def curvature (σ : ℝ → E3) (s : ℝ) : ℝ := ‖deriv (deriv σ) s‖

def frenetNormal (σ : ℝ → E3) (s : ℝ) : E3 := (curvature σ s)⁻¹ • deriv (deriv σ) s

def frenetBinormal (σ : ℝ → E3) (s : ℝ) : E3 := cross (deriv σ s) (frenetNormal σ s)

def torsion (σ : ℝ → E3) (s : ℝ) : ℝ := inner ℝ (deriv (frenetNormal σ) s) (frenetBinormal σ s)

end

end QS
