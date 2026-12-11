module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsH22

/-! Kernel comparison with the frozen H22 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyH22 : lastCheck 4 afterpotential05 false 2 2 JetRows.H22 JetRows.H22_den = true := by
  decide +kernel

end QS.Hierarchy.Stored
