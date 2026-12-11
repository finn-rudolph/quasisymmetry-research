module

public import QS.Proofs.NineRowsGenericFibreCoefficientInput
import Mathlib.Tactic.FinCases

/-! M165 C6–C8. Exact coefficients comparisons for the g123 calculation. -/
public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_0 : rowCoefficientCheck .g123 0=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_1 : rowCoefficientCheck .g123 1=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_2 : rowCoefficientCheck .g123 2=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_3 : rowCoefficientCheck .g123 3=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_4 : rowCoefficientCheck .g123 4=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_6 : rowCoefficientCheck .g123 6=true := by decide +kernel

-- Compare the retained terms of one complete radial C1 numerator.
set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
theorem coefficients_g123_7 : rowCoefficientCheck .g123 7=true := by decide +kernel

end
end QS.NineRowsGenericFibreProof
