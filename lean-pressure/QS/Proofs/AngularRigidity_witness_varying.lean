module

public import QS.Statements.AngularRigidity_witness_varying
import QS.Proofs.FillingExampleFillings

/-! Proof of the varying-pressure witness (lane M192). The filling and the chart `varChart √t`
on the level `s = t` are in the `QS.Proofs.FillingExample*` files. -/

namespace QS

open FillingExample

public theorem AngularRigidity_witness_varying.proof : AngularRigidity_witness_varying :=
  fun p₀ => ⟨isAngularFilling_varying p₀, fun _ hx => curl_varying hx,
    fun _ hx => gradient_pressure_ne_zero p₀ hx⟩

end QS
