module

public import QS.Defs.CertTable

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertTableSound` (`lean/statements/CertSound.md`, Witnesses): the bridge rejects an inverse
letter on a zero digit (x₁ · x₀⁻¹ read as the code 256 - 1 = 255, i.e. x₀^255, would be a borrow). -/
def CertTable_witness_borrow : Prop :=
  checkTable [(0, true)] 256 1 { scale := 1, chunks := [[(1, 1)]] } [(1, 255)] = false

end QS
