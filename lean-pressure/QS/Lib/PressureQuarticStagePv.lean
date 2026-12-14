module

public import QS.Lib.PressureQuarticTables

/-! M213. One heavy kernel check of degree 4 per module (`pv_check`), used by `c43_identified`
(`PressureQuarticChecks`). **Open on the workstation** (named `sorry`): the `decide +kernel` evaluation needs more
than the workstation's 4 GB (the import alone takes 3.2 GB). The cluster replay `lean-pressure/cert/M213/StagePv.lean`
proves exactly this statement by `decide +kernel` (`maxRecDepth` raised); `swarm/M213/cluster/proofs.patch` puts
that proof here (for a full project check on the cluster). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

/-- **Stage `pv13`.** `[u v³] Pv d F` computed from `F` modulo `u³` agrees with the literal `pv13L`. Replay: `lean-pressure/cert/M213/StagePv.lean`. -/
theorem pv_check : eqvO (pvStage a4L b4L) pv13L = true := sorry

end

end QS.PressureQuartic
