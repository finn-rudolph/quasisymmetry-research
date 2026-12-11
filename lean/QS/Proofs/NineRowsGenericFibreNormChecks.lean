module

public import QS.Proofs.NineRowsGenericFibreNormMinor
import Mathlib.Tactic.FinCases

/-! Exact products in the two weight filtrations. -/
public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading
noncomputable section

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem norm_k135_check : matchesPoly (scalarProgram .k135 true) (CollisionCase.norm .k135)=true := by decide +kernel

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem minor_k135_check : matchesPoly (scalarProgram .k135 false) (CollisionCase.minor .k135)=true := by decide +kernel

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem norm_g135_check : matchesPoly (scalarProgram .g135 true) (CollisionCase.norm .g135)=true := by decide +kernel

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem minor_g135_check : matchesPoly (scalarProgram .g135 false) (CollisionCase.minor .g135)=true := by decide +kernel

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem norm_g123_check : matchesPoly (scalarProgram .g123 true) (CollisionCase.norm .g123)=true := by decide +kernel

set_option maxRecDepth 12000 in
-- Kernel reduction of the generated numerator lists after weight pruning.
set_option maxHeartbeats 1600000 in
private theorem minor_g123_check : matchesPoly (scalarProgram .g123 false) (CollisionCase.minor .g123)=true := by decide +kernel

theorem scalar_checked (c : CollisionCase) (n : Bool) :
    matchesPoly (scalarProgram c n) (facePoly c n false)=true := by
  cases c <;> cases n
  exacts [minor_k135_check,norm_k135_check,minor_g135_check,norm_g135_check,minor_g123_check,norm_g123_check]

end
end QS.NineRowsGenericFibreProof
