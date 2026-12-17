module

public import QS.Proofs.TransverseCenterSolver

/-! Direct comparison on the six even slots at the right site.
No intermediate tables or assumptions about the solver's pivots. -/

namespace QS.RankTransverse.V.Fast.Angle.Right.Compute

-- Check the six velocity equations and both full pressure inputs through index twelve.
set_option maxHeartbeats 200000000 in
public theorem direct : check = true := by decide +kernel

end QS.RankTransverse.V.Fast.Angle.Right.Compute
