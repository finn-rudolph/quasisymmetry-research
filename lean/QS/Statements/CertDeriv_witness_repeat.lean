module

public import QS.Defs.CertCheck

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound` (`lean/statements/CertSound.md`, Witnesses): the derivation check
rejects an index given twice (it would count the component twice: δx₀ = 1, P = x₀, Q = 2). -/
def CertDeriv_witness_repeat : Prop :=
  checkDeriv 0 0 [(0, [(1, 0)]), (0, [(1, 0)])] [(1, 1)] [(2, 0)] = false

end QS
