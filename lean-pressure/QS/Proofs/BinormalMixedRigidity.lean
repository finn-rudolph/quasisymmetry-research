module

public import QS.Statements.BinormalMixedRigidity
import QS.Proofs.RankMixedMain
import QS.Proofs.RankMixedRows
import QS.Proofs.RankOneDisk

/-! Lane M232. Companion 14: `QS.RankMixed.rigidity_of` (`RankMixedMain`) applied to the free identities of
12 (`QS.RankOneDisk.proof`, another lane) and the two open steps of `RankMixedRows`:
`row32_identity` (the evaluation of `R₃₂`) and `no_moving_arc` (X157's projection, surface and curve). -/

public theorem QS.BinormalMixedRigidity.proof : QS.BinormalMixedRigidity :=
  QS.RankMixed.rigidity_of QS.RankOneDisk.proof QS.RankMixed.row32_identity QS.RankMixed.no_moving_arc
