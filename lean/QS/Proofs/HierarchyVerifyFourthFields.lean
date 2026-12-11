module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked FourthFields coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem tangent04_check : confirm 4 afterH30 tangent04Step tangent04 = true := by
  decide +kernel

private theorem tangent13_check : confirm 4 aftertangent04 tangent13Step tangent13 = true := by
  decide +kernel

private theorem tangent22_check : confirm 4 aftertangent13 tangent22Step tangent22 = true := by
  decide +kernel

private theorem tangent31_check : confirm 4 aftertangent22 tangent31Step tangent31 = true := by
  decide +kernel

private theorem tangent40_check : confirm 4 aftertangent31 tangent40Step tangent40 = true := by
  decide +kernel

private theorem potential14_check : confirm 4 aftertangent40 potential14Step potential14 = true := by
  decide +kernel

private theorem potential23_check : confirm 4 afterpotential14 potential23Step potential23 = true := by
  decide +kernel

private theorem potential32_check : confirm 4 afterpotential23 potential32Step potential32 = true := by
  decide +kernel

private theorem potential41_check : confirm 4 afterpotential32 potential41Step potential41 = true := by
  decide +kernel

private theorem F04_check : confirm 4 afterpotential41 F04Step F04 = true := by
  decide +kernel

private theorem F13_check : confirm 4 afterF04 F13Step F13 = true := by
  decide +kernel

private theorem F22_check : confirm 4 afterF13 F22Step F22 = true := by
  decide +kernel

private theorem F31_check : confirm 4 afterF22 F31Step F31 = true := by
  decide +kernel

private theorem F40_check : confirm 4 afterF31 F40Step F40 = true := by
  decide +kernel

private theorem G13_check : confirm 4 afterF40 G13Step G13 = true := by
  decide +kernel

private theorem G22_check : confirm 4 afterG13 G22Step G22 = true := by
  decide +kernel

private theorem G31_check : confirm 4 afterG22 G31Step G31 = true := by
  decide +kernel

theorem correctFourthFields {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) (hm : Correct afterH30 A x I) : Correct afterG31 A x I := by
  have htangent04 := insert_correct d hm tangent04_check
  have htangent13 := insert_correct d htangent04 tangent13_check
  have htangent22 := insert_correct d htangent13 tangent22_check
  have htangent31 := insert_correct d htangent22 tangent31_check
  have htangent40 := insert_correct d htangent31 tangent40_check
  have hpotential14 := insert_correct d htangent40 potential14_check
  have hpotential23 := insert_correct d hpotential14 potential23_check
  have hpotential32 := insert_correct d hpotential23 potential32_check
  have hpotential41 := insert_correct d hpotential32 potential41_check
  have hF04 := insert_correct d hpotential41 F04_check
  have hF13 := insert_correct d hF04 F13_check
  have hF22 := insert_correct d hF13 F22_check
  have hF31 := insert_correct d hF22 F31_check
  have hF40 := insert_correct d hF31 F40_check
  have hG13 := insert_correct d hF40 G13_check
  have hG22 := insert_correct d hG13 G22_check
  have hG31 := insert_correct d hG22 G31_check
  exact hG31

end QS.Hierarchy.Stored
