module

public import QS.Defs.FillingExamples
public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

open FillingExample

/-- B2 witness, statements/InnerVariation.md, varying-pressure example of 41.
Leafwise pressure is compatible with a nowhere-zero pressure gradient off the core. -/
def InnerVariation_witness : Prop :=
  ∀ p₀ : ℝ,
    IsEquilibrium U varying (pressure p₀) ∧ IsMagneticAxis U Γ varying ∧
    IsFluxLabel U Γ varying s ∧
    (∀ t ∈ s '' (U \ Γ), ∀ x ∈ leaf (U \ Γ) s t, ∀ y ∈ leaf (U \ Γ) s t,
      pressure p₀ x = pressure p₀ y) ∧
    ∀ x ∈ U \ Γ, gradient (pressure p₀) x ≠ 0

end QS
