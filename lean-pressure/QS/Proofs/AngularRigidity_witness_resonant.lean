module

public import QS.Statements.AngularRigidity_witness_resonant
import QS.Proofs.FillingExampleFillings

/-! Proof of the resonant witness (lane M192). The filling and the chart `resChart √t` on the
level `s = t` are in the `QS.Proofs.FillingExample*` files. -/

namespace QS

open FillingExample

public theorem AngularRigidity_witness_resonant.proof : AngularRigidity_witness_resonant :=
  fun p₀ => ⟨isAngularFilling_resonant p₀, fun _ hx => curl_resonant hx, isAxisCircle_Γ,
    isRotationSymmetry_resonant, fun _ ht => resonant_leaf ht⟩

end QS
