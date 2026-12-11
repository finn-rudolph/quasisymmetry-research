module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsL34

/-! Kernel comparison with the frozen H12 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyH12 : confirm 3 afterH30 (residualStep false 1 2) ⟨JetRows.H12,JetRows.H12_den⟩ = true := by
  decide +kernel

end QS.Hierarchy.Stored
