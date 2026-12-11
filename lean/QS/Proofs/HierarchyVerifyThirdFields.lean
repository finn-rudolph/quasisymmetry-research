module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked ThirdFields coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem tangent03_check : confirm 3 afterH20 tangent03Step tangent03 = true := by
  decide +kernel

private theorem tangent12_check : confirm 3 aftertangent03 tangent12Step tangent12 = true := by
  decide +kernel

private theorem tangent21_check : confirm 3 aftertangent12 tangent21Step tangent21 = true := by
  decide +kernel

private theorem tangent30_check : confirm 3 aftertangent21 tangent30Step tangent30 = true := by
  decide +kernel

private theorem potential13_check : confirm 3 aftertangent30 potential13Step potential13 = true := by
  decide +kernel

private theorem potential22_check : confirm 3 afterpotential13 potential22Step potential22 = true := by
  decide +kernel

private theorem potential31_check : confirm 3 afterpotential22 potential31Step potential31 = true := by
  decide +kernel

private theorem F03_check : confirm 3 afterpotential31 F03Step F03 = true := by
  decide +kernel

private theorem F12_check : confirm 3 afterF03 F12Step F12 = true := by
  decide +kernel

private theorem F21_check : confirm 3 afterF12 F21Step F21 = true := by
  decide +kernel

private theorem F30_check : confirm 3 afterF21 F30Step F30 = true := by
  decide +kernel

private theorem G12_check : confirm 3 afterF30 G12Step G12 = true := by
  decide +kernel

private theorem G21_check : confirm 3 afterG12 G21Step G21 = true := by
  decide +kernel

theorem correctThirdFields {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterH20 A x I) : Correct afterG21 A x I := by
  have htangent03 := insert_correct d hm tangent03_check
  have htangent12 := insert_correct d htangent03 tangent12_check
  have htangent21 := insert_correct d htangent12 tangent21_check
  have htangent30 := insert_correct d htangent21 tangent30_check
  have hpotential13 := insert_correct d htangent30 potential13_check
  have hpotential22 := insert_correct d hpotential13 potential22_check
  have hpotential31 := insert_correct d hpotential22 potential31_check
  have hF03 := insert_correct d hpotential31 F03_check
  have hF12 := insert_correct d hF03 F12_check
  have hF21 := insert_correct d hF12 F21_check
  have hF30 := insert_correct d hF21 F30_check
  have hG12 := insert_correct d hF30 G12_check
  have hG21 := insert_correct d hG12 G21_check
  exact hG21

end QS.Hierarchy.Stored
