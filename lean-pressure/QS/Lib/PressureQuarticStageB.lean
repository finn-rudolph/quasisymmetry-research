module

public import QS.Lib.PressureQuarticTables

/-! M213. One heavy kernel check of degree 4 per module (`b4_check`), used by `c43_identified`
(`PressureQuarticChecks`). **Open on the workstation** (named `sorry`): the `decide +kernel` evaluation needs more
than the workstation's 4 GB (the import alone takes 3.2 GB). The cluster replay `lean-pressure/cert/M213/StageB.lean`
proves exactly this statement by `decide +kernel` (`maxRecDepth` raised); `swarm/M213/cluster/proofs.patch` puts
that proof here (for a full project check on the cluster). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

/-- **Stage `b4`.** The Jacobian correction of `beforeFree d 4 (shape d 3)`, given `a4L`, agrees with the literal
`b4L`. Replay: `lean-pressure/cert/M213/StageB.lean`. -/
theorem b4_check : eqvO (bStage a4L) b4L = true := sorry

end

end QS.PressureQuartic
