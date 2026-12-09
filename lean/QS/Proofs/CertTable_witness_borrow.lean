module

public import QS.Statements.CertTable_witness_borrow

namespace QS

open Cert

public theorem CertTable_witness_borrow.proof : CertTable_witness_borrow := by
  unfold CertTable_witness_borrow
  decide +kernel

end QS
