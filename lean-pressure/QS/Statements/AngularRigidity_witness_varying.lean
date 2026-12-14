module

public import QS.Defs.Filling
public import QS.Defs.FillingExamples

@[expose] public section

namespace QS

open FillingExample

/-- Second test in rounds/R24/formalization/README.md, Scope and test cases.
See `statements/AngularRigidity.md`, Witnesses. The pressure gradient is
nonzero everywhere on the punctured solid with `p = p₀ - 10s`. -/
def AngularRigidity_witness_varying : Prop :=
  ∀ p₀ : ℝ,
    IsAngularFilling U Γ varying (pressure p₀) s I ∧
    (∀ x ∈ U, curl varying x = !₂[10 * x 1, -10 * x 0, 0]) ∧
    ∀ x ∈ U \ Γ, gradient (pressure p₀) x ≠ 0

end QS
