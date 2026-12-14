module

public import QS.Statements.AxialStrength_witness
import QS.Proofs.RotationExampleFillings

/-! Lane M206. The two fillings of 41 with the actions of 03 restricted to the punctured solid
(`statements/AxialStrength.md`, Witnesses). The axial data are computed directly from rotation
equivariance (`RotationExampleFillings.axial_of_equivariant`), not from the theorem 04. -/

public theorem QS.AxialStrength_witness.proof : QS.AxialStrength_witness := fun p₀ =>
  ⟨QS.FillingExample.isAngularFilling_resonant p₀, QS.RotationExample.regular_resonant,
    QS.RotationExample.hasAxialStrength_resonant p₀,
    QS.FillingExample.isAngularFilling_varying p₀, QS.RotationExample.regular_varying,
    QS.RotationExample.hasAxialStrength_varying p₀,
    fun _ hx => QS.RotationExample.gradient_ne_zero_of_fderiv
      (QS.FillingExample.gradient_pressure_ne_zero p₀ hx),
    fun _ hx => ⟨QS.RotationExample.fieldCurvature_resonant hx,
      QS.RotationExample.fieldCurvature_varying hx⟩⟩
