module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked SecondMultipoles coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem W01_check : confirm 3 afterG11 W01Step W01 = true := by
  decide +kernel

private theorem W10_check : confirm 3 afterW01 W10Step W10 = true := by
  decide +kernel

private theorem G02_check : confirm 3 afterW10 G02Step G02 = true := by
  decide +kernel

private theorem G20_check : confirm 3 afterG02 G20Step G20 = true := by
  decide +kernel

private theorem potential03_check : confirm 3 afterG20 potential03Step potential03 = true := by
  decide +kernel

private theorem potential30_check : confirm 3 afterpotential03 potential30Step potential30 = true := by
  decide +kernel

theorem correctSecondMultipoles {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterG11 A x I) : Correct afterpotential30 A x I := by
  have hW01 := insert_correct d hm W01_check
  have hW10 := insert_correct d hW01 W10_check
  have hG02 := insert_correct d hW10 G02_check
  have hG20 := insert_correct d hG02 G20_check
  have hpotential03 := insert_correct d hG20 potential03_check
  have hpotential30 := insert_correct d hpotential03 potential30_check
  exact hpotential30

end QS.Hierarchy.Stored
