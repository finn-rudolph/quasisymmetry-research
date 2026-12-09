module

public import QS.Statements.CertDeriv_witness_carry

namespace QS

open Cert

public theorem CertDeriv_witness_carry.proof : CertDeriv_witness_carry := by
  unfold CertDeriv_witness_carry
  decide +kernel

end QS
