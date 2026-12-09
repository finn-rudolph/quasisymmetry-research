module

public import QS.Defs.CertCheck

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound` (`lean/statements/CertSound.md`, Witnesses): the derivation check
rejects a carry between a component and `P` (x₀^250 · ∂₀ x₀^11 = 11 x₀^260, and the code 260 is x₀⁴x₁). -/
def CertDeriv_witness_carry : Prop :=
  checkDeriv 0 0 [(0, [(1, 250)])] [(1, 11)] [(11, 260)] = false

end QS
