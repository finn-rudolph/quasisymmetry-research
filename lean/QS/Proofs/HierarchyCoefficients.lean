module

public import QS.Statements.Hierarchy
public import QS.Proofs.LevelCoefficients

/-! The residual coefficient identities of M145 (13), after the pure W coefficient vanishes
on the open interval. The quadratic identity for the pure H coefficient is M145 (15).
The whole-interval hypothesis allows arclength derivatives of the eliminated multipole. -/

public section

namespace QS.Hierarchy

open scoped ComplexConjugate

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {a b : ℝ}
    (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (hK : ∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0)

include hv hf hp hK

theorem quadratic_residual (l : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs1 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let K := complexCurvature σ e₁ e₂ s
    let C := rowAt JetRows.C3 JetRows.C3_den B σ e₁ e₂ h w s
    K * conj K * fibreCoeff (residualH B h) σ e₁ e₂ s 1 1 = C ∧
      2 * conj K ^ 2 * fibreCoeff (residualH B h) σ e₁ e₂ s 0 2 = C := sorry

theorem cubic_residual (l : IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs2 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 2 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let atRow := fun p d => rowAt p d B σ e₁ e₂ h w s
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 1 = atRow JetRows.W11 JetRows.W11_den ∧
    ∀ i : Fin 4, fibreCoeff (residualH B h) σ e₁ e₂ s i (3 - i.val) =
      atRow (![JetRows.H03, JetRows.H12, JetRows.H21, JetRows.H30] i)
        (![JetRows.H03_den, JetRows.H12_den, JetRows.H21_den, JetRows.H30_den] i) := sorry

theorem quartic_residual (l : IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs3 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 3 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let atRow := fun p d => rowAt p d B σ e₁ e₂ h w s
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 2 = atRow JetRows.W12 JetRows.W12_den ∧
    fibreCoeff (residualW B w) σ e₁ e₂ s 2 1 = atRow JetRows.W21 JetRows.W21_den ∧
    ∀ i : Fin 5, fibreCoeff (residualH B h) σ e₁ e₂ s i (4 - i.val) =
      atRow (![JetRows.H04, JetRows.H13, JetRows.H22, JetRows.H31, JetRows.H40] i)
        (![JetRows.H04_den, JetRows.H13_den, JetRows.H22_den, JetRows.H31_den, JetRows.H40_den] i) := sorry

end QS.Hierarchy
