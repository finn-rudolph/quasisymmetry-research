module

public import QS.Defs.Moments

@[expose] public section

namespace QS

/-- [68049543], X156/rigidity §1, X156/REVIEW verdict 5, companion 10.
Periodicity including m forces x and y to vanish for all real coefficients. -/
def PeriodicMomentRigidity : Prop :=
  ∀ (L E g lam C α β p₀ p₁ p₂ p₃ : ℝ) (w x y m : ℝ → ℝ),
    IsPeriodicMomentSolution L E g lam C α β p₀ p₁ p₂ p₃ w x y m →
      ∀ s : ℝ, x s = 0 ∧ y s = 0

end QS
