module

public import QS.Defs.FillingExamples
public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

open FillingExample

/-- B3 witness, statements/InnerFilling.md, varying-pressure example of 41.
Every label in (0,1/4) is attained and all levels vary, so every cutoff works. -/
def InnerFilling_witness : Prop :=
  ∀ p₀ : ℝ, IsQuasisymmetricFilling U Γ varying (pressure p₀) s ∧
    s '' (U \ Γ) = I ∧
    ∀ t ∈ s '' (U \ Γ), ¬ HasConstantStrength (leaf (U \ Γ) s t) varying

end QS
