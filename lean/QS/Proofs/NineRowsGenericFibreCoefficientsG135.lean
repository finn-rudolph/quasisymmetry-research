module

public import QS.Proofs.NineRowsGenericFibreCoefficientInput
import Mathlib.Tactic.FinCases

/-! M165 C6–C8. Exact coefficients comparisons for the g135 calculation. -/
public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_0 : rowCoefficientCheck .g135 0=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_1 : rowCoefficientCheck .g135 1=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_2 : rowCoefficientCheck .g135 2=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_3 : rowCoefficientCheck .g135 3=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_4 : rowCoefficientCheck .g135 4=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_6 : rowCoefficientCheck .g135 6=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem coefficients_g135_7 : rowCoefficientCheck .g135 7=true := by decide +kernel

end
end QS.NineRowsGenericFibreProof
