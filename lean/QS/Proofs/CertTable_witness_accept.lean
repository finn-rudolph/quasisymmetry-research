module

public import QS.Statements.CertTable_witness_accept

namespace QS

open Cert

public theorem CertTable_witness_accept.proof : CertTable_witness_accept := by
  show checkTable x91Alph Witness.d30_B 1 TStar.Data.R0_Xi Witness.r0 = true
  decide +kernel

end QS
