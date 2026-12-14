module

public import QS.Statements.TransverseKernelRigidity
import QS.Proofs.RankTransverseMain

/-! Lane M231. 13 from the smooth periodic finish (`RankTransverseLaw`), the zero
arcs (`RankTransverseData`) and the two open local steps (`RankTransverseOpen`). -/

public theorem QS.TransverseKernelRigidity.proof : QS.TransverseKernelRigidity :=
  QS.RankTransverse.rigidity_of QS.RankTransverse.movingLaw QS.RankTransverse.constantState
