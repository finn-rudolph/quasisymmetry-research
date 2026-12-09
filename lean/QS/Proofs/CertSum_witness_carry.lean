module

public import QS.Statements.CertSum_witness_carry

namespace QS

open Cert

public theorem CertSum_witness_carry.proof : CertSum_witness_carry := by
  show checkSum Witness.carry = false
  decide +kernel

end QS
