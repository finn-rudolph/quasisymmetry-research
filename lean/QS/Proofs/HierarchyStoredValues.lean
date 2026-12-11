module

public import QS.Proofs.HierarchyStoredOrder
import QS.Proofs.HierarchyVerifyInitial
import QS.Proofs.HierarchyVerifySecondFields
import QS.Proofs.HierarchyVerifySecondMultipoles
import QS.Proofs.HierarchyVerifySecondRows
import QS.Proofs.HierarchyVerifyThirdFields
import QS.Proofs.HierarchyVerifyThirdMultipoles
import QS.Proofs.HierarchyVerifyThirdRows
import QS.Proofs.HierarchyVerifyFourthFields
import QS.Proofs.HierarchyVerifyFourthMultipoles

/-! Realization of the checked coefficient tables on the two hierarchy intervals. -/

public section
namespace QS.Hierarchy.Stored
open Packed

theorem correct3 {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) : Correct afterH30 A x I := by
  have h := empty_correct A x I
  have h := correctInitial d h
  have h := correctSecondFields d h
  have h := correctSecondMultipoles d h
  have h := correctSecondRows d h
  have h := correctThirdFields d h
  have h := correctThirdMultipoles d h
  have h := correctThirdRows d h
  exact h

theorem correct4 {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) : Correct afterpotential05 A x I := by
  have h := correct3 (lower_three d)
  have h := correctFourthFields d h
  have h := correctFourthMultipoles d h
  exact h

end QS.Hierarchy.Stored
