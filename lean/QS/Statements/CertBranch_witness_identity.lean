module

public import QS.Data.CertBranchExamples

@[expose] public section

namespace QS

open Cert.Branch

/-- M152, M148 Proposition 2. Accept the two-cofactor closing identity on T3 and T5 and
reject it after one packed cofactor coefficient changes. -/
def CertBranch_witness_identity : Prop :=
  check Examples.staticClosing = true ∧ check Examples.staticChanged = false

end QS
