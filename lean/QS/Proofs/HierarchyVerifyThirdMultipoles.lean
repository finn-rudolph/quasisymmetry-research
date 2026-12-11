module

public import QS.Proofs.HierarchyStoredOrder

/-! Checked ThirdMultipoles coefficient candidates, in triangular order. -/

public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

set_option maxRecDepth 100000

private theorem W02_check : confirm 3 afterG21 W02Step W02 = true := by
  decide +kernel

private theorem W20_check : confirm 3 afterW02 W20Step W20 = true := by
  decide +kernel

private theorem G03_check : confirm 3 afterW20 G03Step G03 = true := by
  decide +kernel

private theorem G30_check : confirm 3 afterG03 G30Step G30 = true := by
  decide +kernel

private theorem potential04_check : confirm 3 afterG30 potential04Step potential04 = true := by
  decide +kernel

private theorem potential40_check : confirm 3 afterpotential04 potential40Step potential40 = true := by
  decide +kernel

theorem correctThirdMultipoles {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) (hm : Correct afterG21 A x I) : Correct afterpotential40 A x I := by
  have hW02 := insert_correct d hm W02_check
  have hW20 := insert_correct d hW02 W20_check
  have hG03 := insert_correct d hW20 G03_check
  have hG30 := insert_correct d hG03 G30_check
  have hpotential04 := insert_correct d hG30 potential04_check
  have hpotential40 := insert_correct d hpotential04 potential40_check
  exact hpotential40

end QS.Hierarchy.Stored
