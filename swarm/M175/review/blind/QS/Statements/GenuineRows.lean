module

public import QS.Defs.Levels
public import QS.Data.JetRowsL34
public import QS.Data.JetRowsW5
public import QS.Data.JetRowsH22

@[expose] public section

namespace QS

def GenuineRows : Prop :=
  ∀ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ), IsVacuumArc N B σ (Set.Ioo a b) →
    ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
      ∀ h w : ℝ × ℝ → ℝ, IsFormalProfile h w →
        (∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0) →
          (IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b) →
            (IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b) ↔
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0 ∧
                rowAt JetRows.C3 JetRows.C3_den B σ e₁ e₂ h w s = 0)) ∧
          (IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b) →
            (IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b) ↔
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 2 = 0 ∧
                rowAt JetRows.W11 JetRows.W11_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H03 JetRows.H03_den B σ e₁ e₂ h w s = 0)) ∧
          (IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b) →
            (IsLevel 5 B σ e₁ e₂ h w (Set.Ioo a b) ↔
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 3 = 0 ∧
                rowAt JetRows.W12 JetRows.W12_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.W21 JetRows.W21_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H22 JetRows.H22_den B σ e₁ e₂ h w s = 0))

end QS
