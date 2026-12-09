module

public import QS.Data.CertBranchControls

@[expose] public section

namespace QS

open Cert.Branch Controls

/-- M152/1, Negative controls, and the guards in CertBranchSound.md. Reject inexact
division, missing split cases or hypotheses, invalid dilation, scope, carry and scale data. -/
def CertBranch_witness_controls : Prop :=
  check inexact = false ∧ check missingChild = false ∧ check missingFactor = false ∧
  check absentHyp = false ∧ check wrongInverseWeight = false ∧ check inhomogeneousTarget = false ∧
  check circularDefinition = false ∧ check escapingInverse = false ∧
  check carry = false ∧ check zeroScale = false

end QS
