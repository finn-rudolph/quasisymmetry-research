module

public import QS.Lib.PressureQuarticTables

/-! M213. One kernel check per module (pvD_check): the density term of `[u v³] Pv d F`, recomputed from the
frozen operations and compared with a literal table (`QS/Data/PressureQuarticDataSv.lean`). Used by
`c43_identified_keys` (`PressureQuarticKeyChecks`; M213's `c43_identified` is now the replay
`cert/M220/RouteM213.lean`). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- The density term of `[u v³] Pv d F` agrees with the literal table. -/
theorem pvD_check : eqvO pvDen pvDL = true := by decide +kernel

end

end QS.PressureQuartic
