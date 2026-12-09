module

public import QS.Statements.CertDeriv_witness_repeat

namespace QS

open Cert

public theorem CertDeriv_witness_repeat.proof : CertDeriv_witness_repeat := by
  unfold CertDeriv_witness_repeat
  decide +kernel

end QS
