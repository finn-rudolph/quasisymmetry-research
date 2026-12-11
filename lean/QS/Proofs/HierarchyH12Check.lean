module

public import QS.Proofs.HierarchyCoefficientCheck
public import QS.Data.JetRowsL34

/-! The concrete level-four H12 comparison of M145 (13). -/

public section
namespace QS.Hierarchy.Coefficients

set_option maxRecDepth 100000 in
theorem checkH12 : checkRow 3 (stages 3) false 1 2 JetRows.H12 JetRows.H12_den = true := by
  decide +kernel

end QS.Hierarchy.Coefficients
