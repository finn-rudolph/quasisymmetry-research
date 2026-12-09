module

public import QS.Data.CertBranchControls

@[expose] public section

namespace QS

open Cert.Branch Controls

/-- Small accepted branches for M152/1, Steps. Exercise both split forms, an exact division,
substitutions, a pivot with a changed inverse and normalization of a homogeneous target. -/
def CertBranch_witness_steps : Prop :=
  check division = true ∧ check factors = true ∧ check zeroSplit = true ∧
  check substitutionSteps = true ∧ check pivot = true ∧ check normalized = true

end QS
