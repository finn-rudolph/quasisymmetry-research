module

public import QS.Proofs.HierarchyStoredOrder
public import QS.Data.JetRowsL34

/-! Kernel comparison with the frozen W11 row. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000 in
theorem verifyW11 : confirm 3 afterH30 (residualStep true 1 1) ⟨JetRows.W11,JetRows.W11_den⟩ = true := by
  decide +kernel

end QS.Hierarchy.Stored
