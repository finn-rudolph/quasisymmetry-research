module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound`: the derivation check rejects the same step with one coefficient of the
result changed. -/
def CertDeriv_witness_control : Prop :=
  checkDeriv Witness.d30_B 1 Witness.d30_comps Witness.d30_P Witness.d30_Qc = false

end QS
