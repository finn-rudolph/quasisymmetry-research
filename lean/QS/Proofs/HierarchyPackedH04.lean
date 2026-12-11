module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsH04

/-! Kernel comparison with the frozen H04 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyH04 : lastCheck 4 afterpotential05 false 0 4 JetRows.H04 JetRows.H04_den = true := by
  decide +kernel

end QS.Hierarchy.Stored
