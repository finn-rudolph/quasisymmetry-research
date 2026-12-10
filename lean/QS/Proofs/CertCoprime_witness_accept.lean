module

public import QS.Statements.CertCoprime_witness_accept

namespace QS

public theorem CertCoprime_witness_accept.proof : CertCoprime_witness_accept := by
  unfold CertCoprime_witness_accept
  decide +kernel

end QS
