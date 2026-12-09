module

public import QS.Statements.CertDeriv_witness_control

namespace QS

open Cert

public theorem CertDeriv_witness_control.proof : CertDeriv_witness_control := by
  show checkDeriv Witness.d30_B 1 Witness.d30_comps Witness.d30_P Witness.d30_Qc = false
  decide +kernel

end QS
