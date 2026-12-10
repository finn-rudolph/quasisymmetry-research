module

public import QS.Data.CertElimC8

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertResultantSound`: the same with one coefficient of the eliminant changed by 1 fails. -/
def CertResultant_witness_control : Prop :=
  ¬ (resHead Data.C8.res135_control = true ∧
    ∀ w ∈ resPoints Data.C8.res135_control, resAt Data.C8.res135_control w = true)

end QS
