module

public import QS.Statements.CertSum_witness_accept

namespace QS

open Cert

public theorem CertSum_witness_accept.proof : CertSum_witness_accept := by
  show checkSum Witness.a1l2 = true
  decide +kernel

end QS
