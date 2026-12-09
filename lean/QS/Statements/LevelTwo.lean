module

public import QS.Defs.Levels

@[expose] public section

namespace QS

open scoped ComplexConjugate

/-- Level 2 in the tube: `swarm/M145/hierarchy.md` §3, Level 2 and (11) (= `swarm/M126/lane/result.md` §4.2,
Theorem 3(a); Theorem (H) at `n = 2`); for `C^∞` curl-free and divergence-free fields.
Along a vacuum arc, in a parallel frame, for functions `h`, `w` that satisfy the profile relation to infinite order
at `(1, 0)`: level 2 holds if and only if, along the arc, `K' = g - 2 K̄ Q`, `g' = h_F K - 2 ḡ Q`,
`4 Im(K̄ g) = w(1, 0)` and `h(1, 0) = 0`. -/
def LevelTwo : Prop :=
  ∀ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ), IsVacuumArc N B σ (Set.Ioo a b) →
    ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
      ∀ h w : ℝ × ℝ → ℝ, IsFormalProfile h w →
        (IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b) ↔
          ∀ s ∈ Set.Ioo a b,
            HasDerivAt (complexCurvature σ e₁ e₂)
              (axisG B σ e₁ e₂ s - 2 * conj (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s ∧
            HasDerivAt (axisG B σ e₁ e₂)
              ((profileConstants h w).hF * complexCurvature σ e₁ e₂ s
                - 2 * conj (axisG B σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s ∧
            4 * (conj (complexCurvature σ e₁ e₂ s) * axisG B σ e₁ e₂ s).im = w ((1 : ℝ), (0 : ℝ)) ∧
            h ((1 : ℝ), (0 : ℝ)) = 0)

end QS
