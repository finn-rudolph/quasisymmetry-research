module

public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

/-- B2, [df0ad718], X186 proof §1 and review/check §1, statements/InnerVariation.md.
With leafwise pressure, strength varies on all sufficiently small enclosing levels,
without an angular hypothesis. -/
def InnerVariation : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ),
    IsEquilibrium U B p → IsMagneticAxis U Γ B → IsFluxLabel U Γ B s →
      (∀ t ∈ s '' (U \ Γ), ∀ x ∈ leaf (U \ Γ) s t, ∀ y ∈ leaf (U \ Γ) s t, p x = p y) →
        ∃ t₀ ∈ s '' (U \ Γ), ∀ t ∈ s '' (U \ Γ), t ≤ t₀ →
          ¬ HasConstantStrength (leaf (U \ Γ) s t) B

end QS
