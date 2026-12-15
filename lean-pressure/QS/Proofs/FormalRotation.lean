module

public import QS.Statements.FormalRotation
import QS.Proofs.CoreFormalStart
import QS.Proofs.CoreFormalOrders

/-! Companion 36 (lane M257). The geometric first steps (`QS/Proofs/CoreFormalStart.lean`) give
the abstract input of X154/circle (80)–(83) for one normal `n = ±e`; the all-orders argument
(`QS/Proofs/CoreFormalOrders.lean`) gives both conclusions from it. The density hypothesis is
not used, since 03 gives `ℒ_K B♭ = −h dΨ` on the whole solid. -/

public theorem QS.FormalRotation.proof : QS.FormalRotation := by
  intro U Γ B p s I fill Φ K Ψ A a F₀ A₀ Ψ₀ core o e r circle _dense
  obtain ⟨n, sign, hin⟩ := QS.CoreFormal.input_of_core fill core circle
  have hall := QS.CoreFormal.all_orders hin
  exact ⟨⟨n, sign, fun x hx m => (hall x hx m).1⟩, fun x hx m => (hall x hx m).2⟩
