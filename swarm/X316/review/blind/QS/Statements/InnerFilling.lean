module

public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

def InnerFilling : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ),
    IsQuasisymmetricFilling U Γ B p s →
      ∀ t₁ ∈ s '' (U \ Γ),
        (∀ t ∈ s '' (U \ Γ), t < t₁ → ¬ HasConstantStrength (leaf (U \ Γ) s t) B) →
          IsAngularFilling (Γ ∪ {x ∈ U \ Γ | s x < t₁}) Γ B p s (s '' (U \ Γ) ∩ Set.Iio t₁)

end QS
