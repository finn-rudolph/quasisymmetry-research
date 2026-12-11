module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsH13

/-! Kernel comparison with the frozen H13 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyH13 : lastCheck 4 afterpotential05 false 1 3 JetRows.H13 JetRows.H13_den = true := by
  decide +kernel

end QS.Hierarchy.Stored
