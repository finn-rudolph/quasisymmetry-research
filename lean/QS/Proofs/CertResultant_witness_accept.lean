module

public import QS.Statements.CertResultant_witness_accept

namespace QS

public theorem CertResultant_witness_accept.proof : CertResultant_witness_accept := by
  unfold CertResultant_witness_accept
  decide +kernel

end QS
