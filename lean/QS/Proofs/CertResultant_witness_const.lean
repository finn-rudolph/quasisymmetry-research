module

public import QS.Statements.CertResultant_witness_const

namespace QS

public theorem CertResultant_witness_const.proof : CertResultant_witness_const := by
  unfold CertResultant_witness_const
  decide +kernel

end QS
