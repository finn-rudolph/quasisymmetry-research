module

public import QS.Lib.PressureQuarticTables

/-! M213. **The final comparison of `C₄₃`.** The literal entries `[v⁴] Pu d F` (`pu04L`) and `[u v³] Pv d F`
(`pv13L`), `F = beforeFree d 4 (shape d 3)`, give `jet_C43_0 = 72 ([u v³] Pv d F - 4 [v⁴] Pu d F)` after M193's
Laurent substitution of the guards (`finalCheck`). The two entries are accepted by `pu_check`, `pv_check`
(`PressureQuarticChecks`). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

/-- `jet_C43_0 = 72 · (pv13 - 4 pu04)` modulo the guards. -/
theorem c43_final : finalCheck 64 64 QS.RowLift.jet_C43_0 72 0 0 0 (c43O pu04L pv13L) = true := by
  decide +kernel

end

end QS.PressureQuartic
