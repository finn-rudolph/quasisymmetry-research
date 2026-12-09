module

public import QS.Statements.CertSum_witness_ctl_carry

namespace QS

open Cert

public theorem CertSum_witness_ctl_carry.proof : CertSum_witness_ctl_carry := by
  unfold CertSum_witness_ctl_carry
  decide +kernel

end QS
