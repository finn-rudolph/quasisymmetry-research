module

public import QS.Proofs.HierarchyCoefficientCheck
public import QS.Data.JetRowsL34

/-! The concrete level-four W11 comparison of M145 (13). -/

public section
namespace QS.Hierarchy.Coefficients

set_option maxRecDepth 100000 in
theorem checkW11 : checkRow 3 w11Steps true 1 1 JetRows.W11 JetRows.W11_den = true := by
  decide +kernel

end QS.Hierarchy.Coefficients
