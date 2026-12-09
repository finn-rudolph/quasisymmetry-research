module

public import QS.Statements.CertTable_witness_control

namespace QS

open Cert

public theorem CertTable_witness_control.proof : CertTable_witness_control := by
  show checkTable x91Alph Witness.d30_B 1 TStar.Data.R0_Xi Witness.r0_control = false
  decide +kernel

end QS
