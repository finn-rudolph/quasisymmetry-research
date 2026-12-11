module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked FourthMultipoles coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem W03_check : confirm 4 afterG31 W03Step W03 = true := by
  decide +kernel

private theorem G04_check : confirm 4 afterW03 G04Step G04 = true := by
  decide +kernel

private theorem potential05_check : confirm 4 afterG04 potential05Step potential05 = true := by
  decide +kernel

theorem correctFourthMultipoles {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) (hm : Correct afterG31 A x I) : Correct afterpotential05 A x I := by
  have hW03 := insert_correct d hm W03_check
  have hG04 := insert_correct d hW03 G04_check
  have hpotential05 := insert_correct d hG04 potential05_check
  exact hpotential05

end QS.Hierarchy.Stored
