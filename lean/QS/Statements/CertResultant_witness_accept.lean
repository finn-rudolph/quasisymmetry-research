module

public import QS.Data.CertElimC8

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertResultantSound` (`lean/statements/CertElimDet.md`): N = 0 C8, the resultant in Y of X89's P and Q at
position (1,3,5) (`swarm/X89/collision_certificate.txt`), passes the head check and the check at all 25 points. -/
def CertResultant_witness_accept : Prop :=
  resHead Data.C8.res135 = true ∧ ∀ w ∈ resPoints Data.C8.res135, resAt Data.C8.res135 w = true

end QS
