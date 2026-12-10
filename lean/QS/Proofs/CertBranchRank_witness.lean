module

public import QS.Statements.CertBranchRank_witness

namespace QS

open Cert.BranchRank Cert.BranchRank.Examples

private theorem u0 : check U.cert0 = true := by decide +kernel
private theorem u1 : check U.cert1 = true := by decide +kernel
private theorem u2 : check U.cert2 = true := by decide +kernel
private theorem u3 : check U.cert3 = true := by decide +kernel

private theorem v0 : check V.cert0 = true := by decide +kernel
private theorem v1 : check V.cert1 = true := by decide +kernel
private theorem v2 : check V.cert2 = true := by decide +kernel
private theorem v3 : check V.cert3 = true := by decide +kernel

public theorem CertBranchRank_witness.proof : CertBranchRank_witness := by
  refine ⟨u0, u1, u2, u3, v0, v1, v2, v3, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel

end QS
