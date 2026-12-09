module

public import QS.Statements.CertBranch_witness_point

public theorem QS.CertBranch_witness_point.proof : QS.CertBranch_witness_point := by
  simp only [QS.CertBranch_witness_point, QS.Cert.Branch.Controls.pointed,
    List.mem_singleton, forall_eq]
  decide +kernel
