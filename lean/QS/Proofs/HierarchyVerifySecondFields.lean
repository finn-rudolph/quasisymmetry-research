module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked SecondFields coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem tangent02_check : confirm 3 afterH10 tangent02Step tangent02 = true := by
  decide +kernel

private theorem tangent11_check : confirm 3 aftertangent02 tangent11Step tangent11 = true := by
  decide +kernel

private theorem tangent20_check : confirm 3 aftertangent11 tangent20Step tangent20 = true := by
  decide +kernel

private theorem potential12_check : confirm 3 aftertangent20 potential12Step potential12 = true := by
  decide +kernel

private theorem potential21_check : confirm 3 afterpotential12 potential21Step potential21 = true := by
  decide +kernel

private theorem F02_check : confirm 3 afterpotential21 F02Step F02 = true := by
  decide +kernel

private theorem F11_check : confirm 3 afterF02 F11Step F11 = true := by
  decide +kernel

private theorem F20_check : confirm 3 afterF11 F20Step F20 = true := by
  decide +kernel

private theorem G11_check : confirm 3 afterF20 G11Step G11 = true := by
  decide +kernel

theorem correctSecondFields {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterH10 A x I) : Correct afterG11 A x I := by
  have htangent02 := insert_correct d hm tangent02_check
  have htangent11 := insert_correct d htangent02 tangent11_check
  have htangent20 := insert_correct d htangent11 tangent20_check
  have hpotential12 := insert_correct d htangent20 potential12_check
  have hpotential21 := insert_correct d hpotential12 potential21_check
  have hF02 := insert_correct d hpotential21 F02_check
  have hF11 := insert_correct d hF02 F11_check
  have hF20 := insert_correct d hF11 F20_check
  have hG11 := insert_correct d hF20 G11_check
  exact hG11

end QS.Hierarchy.Stored
