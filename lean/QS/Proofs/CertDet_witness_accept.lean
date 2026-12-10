module

public import QS.Statements.CertDet_witness_accept

namespace QS

public theorem CertDet_witness_accept.proof : CertDet_witness_accept := by
  unfold CertDet_witness_accept
  decide +kernel

end QS
