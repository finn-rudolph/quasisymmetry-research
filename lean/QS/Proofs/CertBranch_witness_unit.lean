module

public import QS.Statements.CertBranch_witness_unit

public theorem QS.CertBranch_witness_unit.proof : QS.CertBranch_witness_unit := by
  unfold QS.CertBranch_witness_unit
  decide +kernel
