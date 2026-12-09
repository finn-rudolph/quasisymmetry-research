module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound`: the derivation check accepts a real step, the derivative of the first
thirty terms of R1 under 512 D, from depth 1 to depth 2. -/
def CertDeriv_witness_accept : Prop :=
  checkDeriv Witness.d30_B 1 Witness.d30_comps Witness.d30_P Witness.d30_Q = true

end QS
