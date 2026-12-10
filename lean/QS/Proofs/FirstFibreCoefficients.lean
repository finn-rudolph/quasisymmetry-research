module

public import QS.Defs.Levels
public import QS.Proofs.ProfilePartials
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The constant and linear fibre coefficients in a transverse frame. -/

@[expose] public section

namespace QS

open scoped ComplexConjugate

/-- The complex coefficient of the real covector represented by `v` in the two directions `a,b`. -/
noncomputable def normalCoeff (v a b : E3) : ℂ := ⟨inner ℝ v a / 2, inner ℝ v b / 2⟩

theorem fibreCoeff_zero_zero (f : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (s : ℝ) :
    fibreCoeff f σ e₁ e₂ s 0 0 = (f (σ s) : ℂ) := by
  simp [fibreCoeff, taylorCoeff, partialFG_zero_zero, tube]

private theorem tube_fderiv (σ e₁ e₂ : ℝ → E3) (s : ℝ) :
    HasFDerivAt (tube σ e₁ e₂ s)
      (((ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight (e₁ s)) + ((ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight (e₂ s))) 0 := by
  unfold tube
  exact (((hasFDerivAt_fst (𝕜 := ℝ) (p := (0 : ℝ × ℝ))).smul_const (e₁ s)).const_add
    (σ s)).add ((hasFDerivAt_snd (𝕜 := ℝ) (p := (0 : ℝ × ℝ))).smul_const (e₂ s))

private theorem tube_partials {f : E3 → ℝ} {σ e₁ e₂ : ℝ → E3} {s : ℝ}
    (hd : DifferentiableAt ℝ f (σ s)) :
    partialFG (fun y => f (tube σ e₁ e₂ s y)) 1 0 0 = fderiv ℝ f (σ s) (e₁ s) ∧
    partialFG (fun y => f (tube σ e₁ e₂ s y)) 0 1 0 = fderiv ℝ f (σ s) (e₂ s) := by
  have h0 : tube σ e₁ e₂ s 0 = σ s := by simp [tube]
  have h' := hd.hasFDerivAt
  rw [← h0] at h'
  have he := (h'.comp 0 (tube_fderiv σ e₁ e₂ s)).fderiv
  rw [h0] at he
  rw [partialFG_one_zero, partialFG_zero_one]
  change (fderiv ℝ (f ∘ tube σ e₁ e₂ s) 0) _ = _ ∧ (fderiv ℝ (f ∘ tube σ e₁ e₂ s) 0) _ = _
  simp [he]

theorem fibreCoeff_linear {f : E3 → ℝ} {σ e₁ e₂ : ℝ → E3} {s : ℝ}
    (hd : DifferentiableAt ℝ f (σ s)) :
    fibreCoeff f σ e₁ e₂ s 0 1 = normalCoeff (gradient f (σ s)) (e₁ s) (e₂ s) ∧
    fibreCoeff f σ e₁ e₂ s 1 0 = conj (normalCoeff (gradient f (σ s)) (e₁ s) (e₂ s)) := by
  obtain ⟨h₁, h₂⟩ := tube_partials (e₁ := e₁) (e₂ := e₂) hd
  have hdiag : Finset.antidiagonal 1 = {(0, 1), (1, 0)} := by decide
  constructor <;> apply Complex.ext <;>
    simp [fibreCoeff, taylorCoeff, hdiag, normalCoeff, h₁, h₂, Complex.mul_re, Complex.mul_im]
  ring

/-- Level two consists of the two axis values and the transverse differential of the H defect. -/
theorem isLevel_two_iff_normalCoeff {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ} {h w : ℝ × ℝ → ℝ}
    (hd : ∀ s ∈ I, DifferentiableAt ℝ (residualH B h) (σ s)) :
    IsLevel 2 B σ e₁ e₂ h w I ↔ ∀ s ∈ I,
      residualH B h (σ s) = 0 ∧ normalCoeff (gradient (residualH B h) (σ s)) (e₁ s) (e₂ s) = 0 ∧
        residualW B w (σ s) = 0 := by
  constructor
  · intro hl s hs
    obtain ⟨hR, hS⟩ := hl s hs
    have h₀ := hR 0 0 (by decide)
    have h₁ := hR 0 1 (by decide)
    have hw := hS 0 0 (by decide)
    rw [(fibreCoeff_linear (hd s hs)).1] at h₁
    exact ⟨by simpa [fibreCoeff_zero_zero] using h₀, h₁, by simpa [fibreCoeff_zero_zero] using hw⟩
  · intro hl s hs
    obtain ⟨hr, hn, hw⟩ := hl s hs
    obtain ⟨h₁, h₂⟩ := fibreCoeff_linear (e₁ := e₁) (e₂ := e₂) (hd s hs)
    constructor
    · intro a b hab
      rcases (show (a = 0 ∧ b = 0) ∨ (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0) by omega) with
        ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> simp [fibreCoeff_zero_zero, h₁, h₂, hn, hr]
    · intro a b hab
      obtain ⟨rfl, rfl⟩ : a = 0 ∧ b = 0 := by omega
      simp [fibreCoeff_zero_zero, hw]

end QS
