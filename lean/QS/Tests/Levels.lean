module

import QS.Defs.Levels
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Tests of `QS/Defs/Tube.lean` and `QS/Defs/Levels.lean` (M175): the layout of `QS.jetVal`, and `QS.taylorCoeff`
in degrees 0 and 1 (`f₁₀ = ∂_ζ f(0)`, `f₀₁ = ∂_ζ̄ f(0)` with `ζ = y₁ + i y₂`; the coefficient of `ζ̄` in
`y₂ = (ζ - ζ̄) / (2i)` is `i/2`). -/

namespace QS

open TStar

example (K Kb g gb : ℂ) (Q Qb : ℕ → ℂ) (k : Constants ℂ) :
    jetVal K Kb g gb Q Qb k 0 = Complex.I ∧ jetVal K Kb g gb Q Qb k 1 = K ∧ jetVal K Kb g gb Q Qb k 2 = Kb ∧
    jetVal K Kb g gb Q Qb k 3 = K⁻¹ ∧ jetVal K Kb g gb Q Qb k 4 = Kb⁻¹ ∧ jetVal K Kb g gb Q Qb k 5 = g ∧
    jetVal K Kb g gb Q Qb k 6 = gb ∧ jetVal K Kb g gb Q Qb k 7 = k.hF ∧ jetVal K Kb g gb Q Qb k 8 = k.hFF ∧
    jetVal K Kb g gb Q Qb k 9 = k.hFFF ∧ jetVal K Kb g gb Q Qb k 10 = k.hFFFF ∧
    jetVal K Kb g gb Q Qb k 11 = k.omF ∧ jetVal K Kb g gb Q Qb k 12 = k.omG ∧ jetVal K Kb g gb Q Qb k 13 = k.lFF ∧
    jetVal K Kb g gb Q Qb k 14 = k.lFG ∧ jetVal K Kb g gb Q Qb k 15 = k.lGG ∧ jetVal K Kb g gb Q Qb k 16 = k.mFFF ∧
    jetVal K Kb g gb Q Qb k 17 = k.mFFG ∧ jetVal K Kb g gb Q Qb k 18 = k.mFGG ∧
    jetVal K Kb g gb Q Qb k 19 = k.mGGG ∧
    jetVal K Kb g gb Q Qb k 20 = Q 0 ∧ jetVal K Kb g gb Q Qb k 21 = Qb 0 ∧
    jetVal K Kb g gb Q Qb k 22 = Q 1 ∧ jetVal K Kb g gb Q Qb k 23 = Qb 1 ∧
    jetVal K Kb g gb Q Qb k 32 = Q 6 ∧ jetVal K Kb g gb Q Qb k 33 = Qb 6 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl,
    rfl, rfl, rfl, rfl⟩

private theorem partialFG_one_zero (g : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : partialFG g 1 0 p = fderiv ℝ g p (1, 0) := by
  unfold partialFG
  rw [iteratedFDeriv_one_apply]
  rfl

private theorem partialFG_zero_one (g : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : partialFG g 0 1 p = fderiv ℝ g p (0, 1) := by
  unfold partialFG
  rw [iteratedFDeriv_one_apply]
  rfl

example (g : ℝ × ℝ → ℝ) : taylorCoeff g 0 0 = g 0 := by
  simp [taylorCoeff, partialFG]

private theorem taylorCoeff_one_zero (g : ℝ × ℝ → ℝ) :
    taylorCoeff g 1 0 = ((fderiv ℝ g 0 (1, 0) : ℝ) - Complex.I * (fderiv ℝ g 0 (0, 1) : ℝ)) / 2 := by
  simp [taylorCoeff, Finset.antidiagonal, partialFG_one_zero, partialFG_zero_one]
  ring

private theorem taylorCoeff_zero_one (g : ℝ × ℝ → ℝ) :
    taylorCoeff g 0 1 = ((fderiv ℝ g 0 (1, 0) : ℝ) + Complex.I * (fderiv ℝ g 0 (0, 1) : ℝ)) / 2 := by
  simp [taylorCoeff, Finset.antidiagonal, partialFG_one_zero, partialFG_zero_one]
  ring

example : taylorCoeff (fun y : ℝ × ℝ => y.1) 0 1 = 1 / 2 ∧ taylorCoeff (fun y : ℝ × ℝ => y.1) 1 0 = 1 / 2 ∧
    taylorCoeff (fun y : ℝ × ℝ => y.2) 0 1 = Complex.I / 2 ∧
    taylorCoeff (fun y : ℝ × ℝ => y.2) 1 0 = -Complex.I / 2 := by
  have h1 : fderiv ℝ (fun y : ℝ × ℝ => y.1) 0 = ContinuousLinearMap.fst ℝ ℝ ℝ := fderiv_fst
  have h2 : fderiv ℝ (fun y : ℝ × ℝ => y.2) 0 = ContinuousLinearMap.snd ℝ ℝ ℝ := fderiv_snd
  refine ⟨?_, ?_, ?_, ?_⟩ <;> simp [taylorCoeff_one_zero, taylorCoeff_zero_one, h1, h2]

/-- The multipole `c₁` is `2 f₀₁`: for `χ` with `χ(σ + y₁ e₁ + y₂ e₂) = y₁` it is `1`. -/
example (σ e₁ e₂ : ℝ → E3) (χ : E3 → ℝ) (s : ℝ) (h : ∀ y : ℝ × ℝ, χ (tube σ e₁ e₂ s y) = y.1) :
    multipole χ σ e₁ e₂ 1 s = 1 := by
  have h1 : fderiv ℝ (fun y : ℝ × ℝ => y.1) 0 = ContinuousLinearMap.fst ℝ ℝ ℝ := fderiv_fst
  have hf : (fun y => χ (tube σ e₁ e₂ s y)) = fun y : ℝ × ℝ => y.1 := funext h
  simp [multipole, fibreCoeff, hf, taylorCoeff_zero_one, h1]

end QS
