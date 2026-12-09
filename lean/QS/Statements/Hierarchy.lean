module

public import QS.Defs.Levels
public import QS.Data.JetRowsL34
public import QS.Data.JetRowsW5
public import QS.Data.JetRowsH04
public import QS.Data.JetRowsH13
public import QS.Data.JetRowsH22
public import QS.Data.JetRowsH31
public import QS.Data.JetRowsH40

@[expose] public section

namespace QS

/-- The rows of levels 3 to 5 from the equations: `swarm/M145/hierarchy.md`, Theorem (H), for `n = 3, 4, 5`
(= `swarm/M156/composition.tex` §1, (C3)(i); graph [64f35a61], [c0286807]); for `C^∞` curl-free and
divergence-free fields. `QS.GenuineRows` (English text `lean/statements/GenuineRows.md`) is the same statement
with the genuine rows only.
Along a vacuum arc with `K ≠ 0`, in a parallel frame, for functions `h`, `w` that satisfy the profile relation to
infinite order at `(1, 0)`: given level `n - 1`, level `n` holds if and only if the `ζ̄^(n-2)` coefficient of
`(W - w(F, G))_(n-2)` and every row of level `n` vanish along the arc. -/
def Hierarchy : Prop :=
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
                rowAt JetRows.H03 JetRows.H03_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H12 JetRows.H12_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H21 JetRows.H21_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H30 JetRows.H30_den B σ e₁ e₂ h w s = 0)) ∧
          (IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b) →
            (IsLevel 5 B σ e₁ e₂ h w (Set.Ioo a b) ↔
              ∀ s ∈ Set.Ioo a b,
                fibreCoeff (residualW B w) σ e₁ e₂ s 0 3 = 0 ∧
                rowAt JetRows.W12 JetRows.W12_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.W21 JetRows.W21_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H04 JetRows.H04_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H13 JetRows.H13_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H22 JetRows.H22_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H31 JetRows.H31_den B σ e₁ e₂ h w s = 0 ∧
                rowAt JetRows.H40 JetRows.H40_den B σ e₁ e₂ h w s = 0))

end QS
