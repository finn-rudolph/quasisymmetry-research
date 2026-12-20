module

public import QS.Defs.FillingExamples
public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

open FillingExample

/-- B1 witness, statements/FillingBand.md, varying-pressure example of 41.
The strength has a smooth profile on each surface and pressure is regular off the axis. -/
def FillingBand_witness : Prop :=
  ∀ p₀ : ℝ, IsQuasisymmetricFilling U Γ varying (pressure p₀) s ∧
    ∀ x ∈ U \ Γ, gradient (pressure p₀) x ≠ 0

end QS
