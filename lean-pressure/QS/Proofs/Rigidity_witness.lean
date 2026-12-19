module

public import QS.Statements.Rigidity_witness
import QS.Proofs.RigidityScope
import QS.Proofs.FillingExampleFillings
import QS.Proofs.ForceFreeExampleFilling

/-! Proof of the witness of `QS.Rigidity` (lane M274) from the angular fillings of lanes M192
(`QS.Proofs.FillingExample*`) and M199 (`QS.Proofs.ForceFreeExample*`). Every level of these
fillings has a primitive representation, so none has constant strength. -/

namespace QS

open FillingExample ForceFreeExample

public theorem Rigidity_witness.proof : Rigidity_witness := by
  refine ⟨fun p₀ => ⟨(isAngularFilling_resonant p₀).isQuasisymmetricFilling,
      fun _ hx => curl_resonant hx⟩, isAxisCircle_Γ, isRotationSymmetry_resonant,
    fun t ht => ⟨(isAngularFilling_resonant 0).not_hasConstantStrength ht, ?_⟩,
    fun p₀ => ⟨(isAngularFilling_varying p₀).isQuasisymmetricFilling,
      fun _ hx => gradient_pressure_ne_zero p₀ hx⟩,
    fun _ ht => (isAngularFilling_varying 0).not_hasConstantStrength ht,
    dom, Γ, field, lab, I, mult, isAngularFilling_ff.isQuasisymmetricFilling, force_free_ff,
    mult_varies⟩
  obtain ⟨X, b, hrep, hmark, -⟩ := resonant_leaf ht
  exact hrep.hasPreferredPhase hmark

end QS
