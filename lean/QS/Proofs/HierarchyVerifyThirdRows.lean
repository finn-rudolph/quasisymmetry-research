module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked ThirdRows coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem W11_check : confirm 3 afterpotential40 W11Step W11 = true := by
  decide +kernel

private theorem H03_check : confirm 3 afterW11 H03Step H03 = true := by
  decide +kernel

private theorem H12_check : confirm 3 afterH03 H12Step H12 = true := by
  decide +kernel

private theorem H21_check : confirm 3 afterH12 H21Step H21 = true := by
  decide +kernel

private theorem H30_check : confirm 3 afterH21 H30Step H30 = true := by
  decide +kernel

theorem correctThirdRows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterpotential40 A x I) : Correct afterH30 A x I := by
  have hW11 := insert_correct d hm W11_check
  have hH03 := insert_correct d hW11 H03_check
  have hH12 := insert_correct d hH03 H12_check
  have hH21 := insert_correct d hH12 H21_check
  have hH30 := insert_correct d hH21 H30_check
  exact hH30

end QS.Hierarchy.Stored
