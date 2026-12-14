module

public import QS.Lib.PressureQuarticTables

/-! M213. One kernel check per module (pvT_check): the term `W.T · ∂F.T` of `[u v³] Pv d F`, recomputed from the
frozen operations and compared with a literal table (`QS/Data/PressureQuarticDataSv.lean`). Used by
`c43_identified_keys` (`PressureQuarticKeyChecks`; M213's `c43_identified` is now the replay
`cert/M220/RouteM213.lean`). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- The term `W.T · ∂F.T` of `[u v³] Pv d F` agrees with the literal table. -/
theorem pvT_check : eqvO (pvPiece a4L b4L 2) pvTL = true := by decide +kernel

end

end QS.PressureQuartic
