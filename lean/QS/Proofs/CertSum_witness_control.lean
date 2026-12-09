module

public import QS.Statements.CertSum_witness_control

namespace QS

open Cert

public theorem CertSum_witness_control.proof : CertSum_witness_control := by
  show checkSum Witness.a1l2_control = false
  decide +kernel

end QS
