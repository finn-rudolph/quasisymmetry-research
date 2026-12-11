module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsL34

/-! Kernel comparison with the frozen H03 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyH03 : confirm 3 afterH30 (residualStep false 0 3) ⟨JetRows.H03,JetRows.H03_den⟩ = true := by
  decide +kernel

end QS.Hierarchy.Stored
