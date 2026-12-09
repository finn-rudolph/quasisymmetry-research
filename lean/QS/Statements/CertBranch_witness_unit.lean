module

public import QS.Data.CertBranchExamples

@[expose] public section

namespace QS

open Cert.Branch

/-- M155 alternative 3, finite chart, W0=0. The two-factor split on R2_W21[-3] closes in both
children using the two stored unit identities and the nonzero conditions on dl and X0. -/
def CertBranch_witness_unit : Prop := check Examples.altSplit = true

end QS
