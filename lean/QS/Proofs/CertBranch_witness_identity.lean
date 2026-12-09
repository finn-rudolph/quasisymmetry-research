module

public import QS.Statements.CertBranch_witness_identity

public theorem QS.CertBranch_witness_identity.proof : QS.CertBranch_witness_identity := by
  unfold QS.CertBranch_witness_identity
  decide +kernel
