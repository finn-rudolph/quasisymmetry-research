module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsW5

/-! Kernel comparison with the frozen W12 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyW12 : lastCheck 4 afterpotential05 true 1 2 JetRows.W12 JetRows.W12_den = true := by
  decide +kernel

end QS.Hierarchy.Stored
