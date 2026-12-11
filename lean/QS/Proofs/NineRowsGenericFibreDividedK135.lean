module

public import QS.Proofs.NineRowsGenericFibreQuadraticCheck
import Mathlib.Tactic.FinCases

/-! M165 C6–C8. Exact divided comparisons for the k135 calculation. -/
public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem divided_k135_0 : quadraticCheck .k135 0=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem divided_k135_1 : quadraticCheck .k135 1=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem divided_k135_2 : quadraticCheck .k135 2=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem divided_k135_3 : quadraticCheck .k135 3=true := by decide +kernel

set_option maxRecDepth 30000 in
-- Compare the retained terms of one complete radial C1 numerator.
set_option maxHeartbeats 4000000 in
theorem divided_k135_6 : quadraticCheck .k135 6=true := by decide +kernel

end
end QS.NineRowsGenericFibreProof
