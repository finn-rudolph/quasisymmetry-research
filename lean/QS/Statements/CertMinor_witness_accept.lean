module

public import QS.Data.CertMinorC3

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertMinorSound` (`lean/statements/CertElimDet.md`): N = 0 C3's minor of order 161, direction
(1,3,5) (M173's export of M160's minor), passes the head check and both segments (checkpoint after 80 steps). -/
def CertMinor_witness_accept : Prop :=
  minorHead Data.C3.minor161 = true ∧
    ∀ k, k ≤ Data.C3.minor161.cps.length → minorSeg Data.C3.minor161 k = true

end QS
