module

public import QS.Proofs.HierarchyCoefficientCheck
public import QS.Data.JetRowsL34

/-! The concrete level-four H03 comparison of M145 (13). -/

public section
namespace QS.Hierarchy.Coefficients

set_option maxRecDepth 100000 in
theorem checkH03 : checkRow 3 (stages 3) false 0 3 JetRows.H03 JetRows.H03_den = true := by
  decide +kernel

end QS.Hierarchy.Coefficients
