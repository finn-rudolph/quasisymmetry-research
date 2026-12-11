module

public import QS.Proofs.NineRowsGenericFibreBranchProgram
import Mathlib.Tactic.FinCases

/-! Exact C1-to-C5 comparisons at the two slope centres. Each check uses the
stored input numerator, the proposed implicit pivot and the frozen C5 jet. -/

public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u0_jet_check : branchSourceCheck .u 0 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u1_jet_check : branchSourceCheck .u 1 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u2_jet_check : branchSourceCheck .u 2 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u3_jet_check : branchSourceCheck .u 3 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u4_jet_check : branchSourceCheck .u 4 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u5_jet_check : branchSourceCheck .u 5 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u6_jet_check : branchSourceCheck .u 6 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u7_jet_check : branchSourceCheck .u 7 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem u8_jet_check : branchSourceCheck .u 8 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v0_jet_check : branchSourceCheck .v 0 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v1_jet_check : branchSourceCheck .v 1 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v2_jet_check : branchSourceCheck .v 2 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v3_jet_check : branchSourceCheck .v 3 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v4_jet_check : branchSourceCheck .v 4 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v5_jet_check : branchSourceCheck .v 5 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v6_jet_check : branchSourceCheck .v 6 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v7_jet_check : branchSourceCheck .v 7 = true := by decide +kernel

set_option maxRecDepth 20000 in
-- Kernel reduction expands the truncated C1 numerator and compares all coefficients with the C5 jet.
set_option maxHeartbeats 2200000 in
private theorem v8_jet_check : branchSourceCheck .v 8 = true := by decide +kernel

theorem branch_jet_check (b : SlopeCentre) (i : Fin 9) : branchSourceCheck b i = true := by
  cases b <;> fin_cases i
  exacts [u0_jet_check, u1_jet_check, u2_jet_check, u3_jet_check, u4_jet_check, u5_jet_check, u6_jet_check, u7_jet_check, u8_jet_check, v0_jet_check, v1_jet_check, v2_jet_check, v3_jet_check, v4_jet_check, v5_jet_check, v6_jet_check, v7_jet_check, v8_jet_check]

end
end QS.NineRowsGenericFibreProof
