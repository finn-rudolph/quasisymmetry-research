module

public import QS.Statements.AxialStrength
import QS.Proofs.AxialStrengthCore

/-! Companion 04, `QS.AxialStrength` (lane M203). The helper modules are
`AxialStrengthLeaves` (opposite rays and small leaves near the core), `AxialStrengthAxis`
(pointwise identities on the axis) and `AxialStrengthCore` (the undivided identity, the case
analysis on the speed, and the two open lemmas). -/

public theorem QS.AxialStrength.proof : QS.AxialStrength := by
  intro U Γ B p s I h Φ K Ψ A a hK
  have hG := QS.Axial.field_strength_eq_zero_on_axis h hK
  obtain ⟨F₀, hS⟩ := QS.Axial.hasAxialStrength_of_field_strength_eq_zero h hG
  exact ⟨⟨F₀, hS⟩, QS.Axial.pairing_eventually_ne_zero h hK hS hG⟩
