module

public import QS.Statements.CertCoprime_witness_control

namespace QS

public theorem CertCoprime_witness_control.proof : CertCoprime_witness_control := by
  unfold CertCoprime_witness_control
  decide +kernel

end QS
