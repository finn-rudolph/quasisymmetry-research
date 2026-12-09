module

public import QS.Statements.CertDeriv_witness_accept

namespace QS

open Cert

public theorem CertDeriv_witness_accept.proof : CertDeriv_witness_accept := by
  show checkDeriv Witness.d30_B 1 Witness.d30_comps Witness.d30_P Witness.d30_Q = true
  decide +kernel

end QS
