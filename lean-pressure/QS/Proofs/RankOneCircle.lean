module

public import QS.Statements.RankOneCircle
import QS.Proofs.OneCircleMain
import QS.Proofs.RankOneDisk
import QS.Proofs.TransverseKernelRigidity
import QS.Proofs.BinormalMixedRigidity
import QS.Proofs.BinormalSliceRigidity

/-! Lane M226. Companion 16: rank one gives a circle in physical units, in both orientations.
The argument is `QS.OneCircle.rankOneCircle_of` (12 → 13/14/15 → 08 on the physical curve);
here the antecedents are their frozen proofs. -/

public theorem QS.RankOneCircle.proof : QS.RankOneCircle :=
  QS.OneCircle.rankOneCircle_of QS.RankOneDisk.proof QS.TransverseKernelRigidity.proof
    QS.BinormalMixedRigidity.proof QS.BinormalSliceRigidity.proof
