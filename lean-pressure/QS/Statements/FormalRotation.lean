module

public import QS.Defs.ActionAverage
public import QS.Defs.CoreAction
public import QS.Defs.CoreRotation

@[expose] public section

namespace QS

/-- [809fb40f], X154/circle (80)–(83), REVIEW §1 and X164/audit §4.
At a circle with nonzero phase speed dense nearby, K agrees to all orders
with one oriented rotation and the scalar current defect is flat. -/
def FormalRotation : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
        HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
          ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → DenseNonzeroSpeedNearCore I a →
            (∃ n : E3, (n = e ∨ n = -e) ∧ MatchesRotationToAllOrders Γ K o n) ∧
            ∀ x ∈ Γ, ∀ m : ℕ, iteratedFDeriv ℝ m (currentDefect B Φ) x = 0

end QS
