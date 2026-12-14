module

public import QS.Lib.PressureQuarticTables

/-! M213. One heavy kernel check of degree 4 per module (`a4_check`), used by `c43_identified`
(`PressureQuarticChecks`). **Open on the workstation** (named `sorry`): the `decide +kernel` evaluation needs more
than the workstation's 4 GB (the import alone takes 3.2 GB). The cluster replay `lean-pressure/cert/M213/StageA.lean`
proves exactly this statement by `decide +kernel` (`maxRecDepth` raised); `swarm/M213/cluster/proofs.patch` puts
that proof here (for a full project check on the cluster). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

/-- **Stage `a4`.** The longitudinal correction of `beforeFree d 4 (shape d 3)` recomputed from the frozen operations
agrees with the literal `a4L`. Replay: `lean-pressure/cert/M213/StageA.lean`. -/
theorem a4_check : eqvO aStage a4L = true := sorry

end

end QS.PressureQuartic
