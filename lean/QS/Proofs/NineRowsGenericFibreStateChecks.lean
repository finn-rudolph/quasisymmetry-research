module

public import QS.Proofs.NineRowsGenericFibrePackedState
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof

set_option maxRecDepth 16000
-- The arrays contain up to 1062 depth-zero terms before collecting at a direction.
set_option maxHeartbeats 1400000

private theorem packed135 (i : Fin 9) : stateArrayCheck .d135 i = true := by fin_cases i <;> decide +kernel
private theorem packed123 (i : Fin 9) : stateArrayCheck .d123 i = true := by fin_cases i <;> decide +kernel

theorem state_array_checks (d : Direction) (i : Fin 9) : stateArrayCheck d i = true := by
  cases d
  · exact packed135 i
  · exact packed123 i

end QS.NineRowsGenericFibreProof
