module

public import QS.Proofs.HierarchyFibreOperators
import Mathlib.Analysis.Calculus.ContDiff.Basic

/-! The Taylor coefficients of the affine tube scale and of fields constant in the
two transverse coordinates. -/

public section

namespace QS.BishopTube

open ProfileJet.Fibre
open scoped ComplexConjugate

private theorem affine_high {f : ℝ × ℝ → ℝ} {L : (ℝ × ℝ) →L[ℝ] ℝ} (h : ∀ y, fderiv ℝ f y = L)
    (i j : ℕ) (hij : 2 ≤ i+j) : taylorCoeff f i j = 0 := by
  have vanish (a b : ℕ) (hab : 2 ≤ a+b) : partialFG f a b 0 = 0 := by
    have he (n : ℕ) (hn : 2 ≤ n) (v : Fin n → ℝ × ℝ) : iteratedFDeriv ℝ n f 0 v = 0 := by
      obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
      rw [iteratedFDeriv_succ_apply_right]
      simp only [h]
      rw [iteratedFDeriv_const_of_ne (show m ≠ 0 by omega)]
      rfl
    exact he (a+b) hab _
  unfold taylorCoeff
  apply div_eq_zero_iff.mpr (Or.inl ?_)
  apply Finset.sum_eq_zero
  intro p hp
  apply Finset.sum_eq_zero
  intro q hq
  have ep := Finset.mem_antidiagonal.mp hp
  have eq := Finset.mem_antidiagonal.mp hq
  rw [vanish _ _ (by omega)]
  simp

theorem cf_const_fibre (r : ℝ → ℝ) (s : ℝ) (a b : ℕ) :
    cf (fun p => r p.1) s a b = if a+b=0 then (r s : ℂ) else 0 := by
  by_cases h : 2 ≤ a+b
  · rw [if_neg (by omega)]
    exact affine_high (L := 0) (fun y => (hasFDerivAt_const (𝕜 := ℝ) (r s) y).fderiv) a b h
  have e : a=0 ∧ b=0 ∨ a=0 ∧ b=1 ∨ a=1 ∧ b=0 := by omega
  rcases e with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · simp [cf,taylorCoeff,partialFG_zero_zero]
  · rw [cf,taylor01,partialFG_one_zero,partialFG_zero_one]
    simp
  · rw [cf,taylor10,partialFG_one_zero,partialFG_zero_one]
    simp

theorem cf_scale (σ e₁ e₂ : ℝ → E3) (s : ℝ) (i j : ℕ) :
    let K := complexCurvature σ e₁ e₂ s
    cf (scale σ e₁ e₂) s i j = if i+j=0 then 1 else if i=0 ∧ j=1 then -K/2 else
      if i=1 ∧ j=0 then -conj K/2 else 0 := by
  let K := complexCurvature σ e₁ e₂ s
  let L : (ℝ × ℝ) →L[ℝ] ℝ := 0 - K.re • ContinuousLinearMap.fst ℝ ℝ ℝ - K.im • ContinuousLinearMap.snd ℝ ℝ ℝ
  have hL (y : ℝ × ℝ) : fderiv ℝ (fun v => scale σ e₁ e₂ (s,v)) y = L := by
    apply HasFDerivAt.fderiv
    exact ((hasFDerivAt_const 1 y).sub ((hasFDerivAt_fst (𝕜 := ℝ) (p := y)).mul_const K.re)).sub
      ((hasFDerivAt_snd (𝕜 := ℝ) (p := y)).mul_const K.im)
  by_cases h : 2 ≤ i+j
  · dsimp only
    rw [if_neg (by omega),if_neg (by omega),if_neg (by omega)]
    exact affine_high hL i j h
  have e : i=0 ∧ j=0 ∨ i=0 ∧ j=1 ∨ i=1 ∧ j=0 := by omega
  rcases e with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · simp [cf,taylorCoeff,partialFG_zero_zero,scale,stretch]
  all_goals
    simp only [cf,taylor01,taylor10,partialFG_one_zero,partialFG_zero_one,hL]
    apply Complex.ext <;> norm_num [L,K,Complex.mul_re,Complex.mul_im,Complex.div_ofNat_re,Complex.div_ofNat_im] <;> ring

end QS.BishopTube
