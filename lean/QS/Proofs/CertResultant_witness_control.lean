module

public import QS.Statements.CertResultant_witness_control

namespace QS

public theorem CertResultant_witness_control.proof : CertResultant_witness_control := by
  unfold CertResultant_witness_control
  decide +kernel

end QS
