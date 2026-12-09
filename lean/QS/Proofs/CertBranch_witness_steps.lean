module

public import QS.Statements.CertBranch_witness_steps

public theorem QS.CertBranch_witness_steps.proof : QS.CertBranch_witness_steps := by
  unfold QS.CertBranch_witness_steps
  decide +kernel
