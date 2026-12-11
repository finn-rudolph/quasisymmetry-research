module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked Initial coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem h01_check : confirm 3 ([] : State) h01Step h01 = true := by
  decide +kernel

private theorem h02_check : confirm 3 afterh01 h02Step h02 = true := by
  decide +kernel

private theorem h11_check : confirm 3 afterh02 h11Step h11 = true := by
  decide +kernel

private theorem h03_check : confirm 3 afterh11 h03Step h03 = true := by
  decide +kernel

private theorem h12_check : confirm 3 afterh03 h12Step h12 = true := by
  decide +kernel

private theorem h21_check : confirm 3 afterh12 h21Step h21 = true := by
  decide +kernel

private theorem h04_check : confirm 3 afterh21 h04Step h04 = true := by
  decide +kernel

private theorem h13_check : confirm 3 afterh04 h13Step h13 = true := by
  decide +kernel

private theorem h22_check : confirm 3 afterh13 h22Step h22 = true := by
  decide +kernel

private theorem h31_check : confirm 3 afterh22 h31Step h31 = true := by
  decide +kernel

private theorem tangent01_check : confirm 3 afterh31 tangent01Step tangent01 = true := by
  decide +kernel

private theorem tangent10_check : confirm 3 aftertangent01 tangent10Step tangent10 = true := by
  decide +kernel

private theorem W00_check : confirm 3 aftertangent10 W00Step W00 = true := by
  decide +kernel

private theorem H00_check : confirm 3 afterW00 H00Step H00 = true := by
  decide +kernel

private theorem H01_check : confirm 3 afterH00 H01Step H01 = true := by
  decide +kernel

private theorem H10_check : confirm 3 afterH01 H10Step H10 = true := by
  decide +kernel

theorem correctInitial {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct ([] : State) A x I) : Correct afterH10 A x I := by
  have hh01 := insert_correct d hm h01_check
  have hh02 := insert_correct d hh01 h02_check
  have hh11 := insert_correct d hh02 h11_check
  have hh03 := insert_correct d hh11 h03_check
  have hh12 := insert_correct d hh03 h12_check
  have hh21 := insert_correct d hh12 h21_check
  have hh04 := insert_correct d hh21 h04_check
  have hh13 := insert_correct d hh04 h13_check
  have hh22 := insert_correct d hh13 h22_check
  have hh31 := insert_correct d hh22 h31_check
  have htangent01 := insert_correct d hh31 tangent01_check
  have htangent10 := insert_correct d htangent01 tangent10_check
  have hW00 := insert_correct d htangent10 W00_check
  have hH00 := insert_correct d hW00 H00_check
  have hH01 := insert_correct d hH00 H01_check
  have hH10 := insert_correct d hH01 H10_check
  exact hH10

end QS.Hierarchy.Stored
