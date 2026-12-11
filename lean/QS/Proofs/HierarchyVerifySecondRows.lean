module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked SecondRows coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem H02_check : confirm 3 afterpotential30 H02Step H02 = true := by
  decide +kernel

private theorem H11_check : confirm 3 afterH02 H11Step H11 = true := by
  decide +kernel

private theorem H20_check : confirm 3 afterH11 H20Step H20 = true := by
  decide +kernel

theorem correctSecondRows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterpotential30 A x I) : Correct afterH20 A x I := by
  have hH02 := insert_correct d hm H02_check
  have hH11 := insert_correct d hH02 H11_check
  have hH20 := insert_correct d hH11 H20_check
  exact hH20

end QS.Hierarchy.Stored
