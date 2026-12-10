module

public import QS.Data.CertBranchRankU
public import QS.Data.CertBranchRankV

@[expose] public section

namespace QS

open Cert.BranchRank Cert.BranchRank.Examples

/-- M165 C5 (graph fa81b4a3), M160 branch9.py, at δ = 1, with t, c, d and the thirteen profiles in X88's order
as the 16 parameters. All eight exact four-jet rank certificates pass.
Changing a residual while preserving its selected minor, a singular evaluation point,
a zero diagonal and an omitted free column are rejected. -/
def CertBranchRank_witness : Prop :=
  check U.cert0 = true ∧ check U.cert1 = true ∧ check U.cert2 = true ∧ check U.cert3 = true ∧
  check V.cert0 = true ∧ check V.cert1 = true ∧ check V.cert2 = true ∧ check V.cert3 = true ∧
  head V.changedSource = true ∧ minor V.changedSource = true ∧ check V.changedSource = false ∧
  head V.singularPoint = true ∧ check V.singularPoint = false ∧
  check V.zeroDiagonal = false ∧ check V.missingColumn = false

end QS
