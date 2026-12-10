module

public import QS.Statements.CertDet_witness_control

namespace QS

public theorem CertDet_witness_control.proof : CertDet_witness_control := by
  unfold CertDet_witness_control
  decide +kernel

end QS
